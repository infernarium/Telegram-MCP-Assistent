import asyncio
import logging

from aiogram import Bot, Dispatcher

from tg.routers.message_router import message_router

from .config.bot_config import TG_BOT_CONFIG


logging.basicConfig(level=logging.INFO)


# Запуск процесса поллинга новых апдейтов
async def main():
    bot = Bot(token=TG_BOT_CONFIG.BOT_TOKEN)
    dp = Dispatcher()

    dp.include_router(message_router)

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
