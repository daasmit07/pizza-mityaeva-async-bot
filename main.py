import os
import asyncio
import aiohttp
from bot import PizzaBot
from dispatcher import Dispatcher
from messenger import Messenger
from telegram_api import TelegramAPI
from sqlite_storage import SQLiteStorage
from handlers import get_handlers

async def main():
    token = os.getenv("TELEGRAM_TOKEN")

    if not token:
        raise RuntimeError("Не задан TELEGRAM_TOKEN")

    storage = SQLiteStorage()
    timeout = aiohttp.ClientTimeout(total=75)
    connector = aiohttp.TCPConnector(limit=0)

    try:
        async with aiohttp.ClientSession(
            timeout=timeout,
            connector=connector
        ) as session:
            api = TelegramAPI(token, session)
            messenger = Messenger(api)
            dispatcher = Dispatcher(
                get_handlers(),
                messenger,
                storage
            )
            bot = PizzaBot(api, dispatcher)

            print("Асинхронный бот заказа пиццы запущен")
            await bot.run()

    finally:
        storage.close()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот остановлен")