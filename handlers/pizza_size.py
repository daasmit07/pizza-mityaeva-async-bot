from handlers.handler import Handler, HandlerStatus
from catalog import SIZES, DRINKS, make_keyboard

class PizzaSizeHandler(Handler):
    def can_handle(self, update, state) -> bool:
        callback = update.get("callback_query", {})
        return (
            state.get("step") == "size"
            and callback.get("data") in SIZES
            and isinstance(callback.get("message"), dict)
        )

    async def handle(self, update, state, messenger, storage):
        callback = update["callback_query"]
        user_id = callback["from"]["id"]

        state["size"] = callback["data"]
        state["step"] = "drink"
        storage.save_order(user_id, state)

        await messenger.next_step(
            callback,
            "Выберите напиток:",
            make_keyboard(DRINKS)
        )

        return HandlerStatus.STOP