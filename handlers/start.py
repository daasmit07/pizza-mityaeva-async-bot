from handlers.handler import Handler, HandlerStatus
from catalog import PIZZAS, make_keyboard

class StartHandler(Handler):
    def can_handle(self, update, state) -> bool:
        message = update.get("message", {})
        return message.get("text") == "/start"

    async def handle(self, update, state, messenger, storage):
        message = update["message"]
        user_id = message["from"]["id"]
        chat_id = message["chat"]["id"]

        storage.save_order(user_id, {"step": "pizza"})

        await messenger.send(
            chat_id,
            "Выберите пиццу:",
            make_keyboard(PIZZAS)
        )

        return HandlerStatus.STOP