from handlers.handler import Handler, HandlerStatus

class UpdateLoggerHandler(Handler):
    def can_handle(self, update, state) -> bool:
        return True

    async def handle(self, update, state, messenger, storage):
        print(f"Получено обновление: {update['update_id']}")
        return HandlerStatus.CONTINUE