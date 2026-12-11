import asyncio

from dispatcher import get_user_id
from telegram_api import TelegramAPIError

class PizzaBot:

    def __init__(self, api, dispatcher):
        self.api = api
        self.dispatcher = dispatcher
        self.offset = 0
        self.user_tasks = {}
        self.tasks = set()

    async def process_update(self, update, previous_task):
        if previous_task is not None:
            await previous_task

        try:
            await self.dispatcher.dispatch(update)

        except TelegramAPIError as error:
            print("Ошибка Telegram:", error)

        except Exception as error:
            print("Ошибка обработки:", type(error).__name__)

    def task_finished(self, user_id, task):
        self.tasks.discard(task)

        if self.user_tasks.get(user_id) is task:
            del self.user_tasks[user_id]

    # Сохранение последовательности событий пользователя
    def schedule_update(self, update):
        user_id = get_user_id(update)

        if user_id is None:
            return

        previous_task = self.user_tasks.get(user_id)

        task = asyncio.create_task(
            self.process_update(update, previous_task)
        )

        self.user_tasks[user_id] = task
        self.tasks.add(task)

        task.add_done_callback(
            lambda finished: self.task_finished(user_id, finished)
        )

    async def run(self):
        try:
            while True:
                try:
                    updates = await self.api.get_updates(self.offset)

                except TelegramAPIError as error:
                    print("Ошибка опроса:", error)
                    await asyncio.sleep(2)
                    continue

                except Exception as error:
                    print("Ошибка соединения:", type(error).__name__)
                    await asyncio.sleep(2)
                    continue

                if updates:
                    self.offset = updates[-1]["update_id"] + 1

                    for update in updates:
                        self.schedule_update(update)

        finally:
            pending = list(self.tasks)

            for task in pending:
                task.cancel()

            await asyncio.gather(
                *pending,
                return_exceptions=True
            )