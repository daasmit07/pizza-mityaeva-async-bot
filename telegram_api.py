import os
import aiohttp

class TelegramAPIError(RuntimeError):
    pass

class TelegramAPI:

    def __init__(self, token, session: aiohttp.ClientSession):
        base_url = os.getenv(
            "TELEGRAM_BASE_URL",
            "https://api.telegram.org"
        ).rstrip("/")

        self.url = f"{base_url}/bot{token}/"
        self.session = session

    async def request(self, method, data=None):
        async with self.session.post(
            self.url + method,
            json=data or {}
        ) as response:

            result = await response.json(content_type=None)

            if response.status >= 400 or not result.get("ok", True):
                raise TelegramAPIError(
                    f"{method}: {result.get('description', response.status)}"
                )

            return result["result"]

    async def get_updates(self, offset=0):
        return await self.request("getUpdates", {
            "offset": offset,
            "timeout": 30,
            "limit": 100,
            "allowed_updates": ["message", "callback_query"]
        })

    async def send_message(self, chat_id, text, keyboard=None):
        data = {
            "chat_id": chat_id,
            "text": text
        }

        if keyboard is not None:
            data["reply_markup"] = keyboard

        return await self.request("sendMessage", data)

    async def delete_message(self, chat_id, message_id):
        return await self.request("deleteMessage", {
            "chat_id": chat_id,
            "message_id": message_id
        })

    async def answer_callback(self, callback_id):
        try:
            return await self.request("answerCallbackQuery", {
                "callback_query_id": callback_id
            })

        except TelegramAPIError as error:
            if "query is too old" in str(error).lower():
                return None

            raise