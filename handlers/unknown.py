from handlers.handler import Handler, HandlerStatus

class UnknownHandler(Handler):
    def can_handle(self, update, state) -> bool:
        return True

    async def handle(self, update, state, messenger, storage):
        callback = update.get("callback_query")

        if callback is not None:
            await messenger.answer_callback(callback["id"])

        return HandlerStatus.STOP