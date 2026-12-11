from handlers.handler import Handler, HandlerStatus
from catalog import PIZZAS, SIZES, DRINKS

class PizzaDrinkHandler(Handler):
    def can_handle(self, update, state) -> bool:
        callback = update.get("callback_query", {})
        return (
            state.get("step") == "drink"
            and callback.get("data") in DRINKS
            and isinstance(callback.get("message"), dict)
        )

    async def handle(self, update, state, messenger, storage):
        callback = update["callback_query"]
        user_id = callback["from"]["id"]

        state["drink"] = callback["data"]

        text = (
            "Ваш заказ оформлен!\n\n"
            f"Пицца: {PIZZAS[state['pizza']]}\n"
            f"Размер: {SIZES[state['size']]}\n"
            f"Напиток: {DRINKS[state['drink']]}"
        )

        await messenger.next_step(callback, text)
        storage.delete_order(user_id)

        return HandlerStatus.STOP