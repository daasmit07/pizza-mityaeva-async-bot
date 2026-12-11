from handlers.handler import Handler, HandlerStatus

class EnsureUserHandler(Handler):
    def can_handle(self, update, state) -> bool:
        return not state

    async def handle(self, update, state, messenger, storage):
        event = update.get("message") or update.get("callback_query")
        user_id = event["from"]["id"]
        storage.save_order(user_id, state)
        return HandlerStatus.CONTINUE