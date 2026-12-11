from handlers.handler import HandlerStatus

def get_user_id(update):
    event = update.get("message")

    if event is None:
        event = update.get("callback_query", {})

    return event.get("from", {}).get("id")

class Dispatcher:

    def __init__(self, handlers, messenger, storage):
        self._handlers = handlers
        self._messenger = messenger
        self._storage = storage

    async def dispatch(self, update):
        user_id = get_user_id(update)

        if user_id is None:
            return

        state = self._storage.get_order(user_id)

        if state is None:
            state = {}

        for handler in self._handlers:
            if not handler.can_handle(update, state):
                continue

            status = await handler.handle(
                update,
                state,
                self._messenger,
                self._storage
            )

            if status == HandlerStatus.STOP:
                break