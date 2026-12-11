import os
import json
import asyncio
from urllib.request import Request, urlopen
from urllib.error import HTTPError

class TelegramAPIError(RuntimeError):
    pass

class TelegramAPI:
    def __init__(self, token):
        base_url = os.getenv(
            "TELEGRAM_BASE_URL",
            "https://api.telegram.org"
        ).rstrip("/")
        self.url = f"{base_url}/bot{token}/"

    def _request(self, method, data):
        body = json.dumps(data).encode("utf-8")
        request = Request(
            self.url + method,
            data=body,
            headers={"Content-Type": "application/json"}
        )

        try:
            with urlopen(request, timeout=60) as response:
                result = json.loads(response.read())
        except HTTPError as error:
            try:
                details = json.loads(error.read())
                description = details.get("description", error.reason)
            except ValueError:
                description = error.reason

            raise TelegramAPIError(
                f"{method}: {error.code} - {description}"
            ) from None

        if not result.get("ok", True):
            raise TelegramAPIError(
                f"{method}: {result.get('description', 'Ошибка API')}"
            )

        return result["result"]

    async def request(self, method, data=None):
        return await asyncio.to_thread(
            self._request,
            method,
            data or {}
        )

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