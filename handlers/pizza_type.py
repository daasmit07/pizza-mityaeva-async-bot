from handlers.handler import Handler, HandlerStatus
from catalog import PIZZAS, SIZES, make_keyboard

class PizzaTypeHandler(Handler):
    def can_handle(self, update, state) -> bool:
        callback = update.get("callback_query", {})
        return (
            state.get("step") == "pizza"
            and callback.get("data") in PIZZAS
            and isinstance(callback.get("message"), dict)
        )

    async def handle(self, update, state, messenger, storage):
        callback = update["callback_query"]
        user_id = callback["from"]["id"]

        state["pizza"] = callback["data"]
        state["step"] = "size"
        storage.save_order(user_id, state)

        await messenger.next_step(
            callback,
            "Выберите размер пиццы:",
            make_keyboard(SIZES)
        )

        return HandlerStatus.STOP