import asyncio

class Messenger:

    def __init__(self, api):
        self.api = api

    async def send(self, chat_id, text, keyboard=None):
        return await self.api.send_message(
            chat_id,
            text,
            keyboard
        )

    async def answer_callback(self, callback_id):
        return await self.api.answer_callback(callback_id)

    # Параллельное выполнение запросов одного шага
    async def next_step(self, callback, text, keyboard=None):
        message = callback["message"]
        chat_id = message["chat"]["id"]
        message_id = message["message_id"]

        results = await asyncio.gather(
            self.api.delete_message(chat_id, message_id),
            self.api.send_message(chat_id, text, keyboard),
            self.api.answer_callback(callback["id"]),
            return_exceptions=True
        )

        for result in results:
            if isinstance(result, BaseException):
                raise result