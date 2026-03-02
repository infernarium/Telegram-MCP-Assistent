from aiogram import Router, types
from aiogram.filters import Command

from tg.config.bot_config import TG_BOT_CONFIG
from tg.middleware.admin import AdminMiddleware


message_router = Router()
message_router.message.middleware(AdminMiddleware())


@message_router.message(Command("start"))
async def start(message: types.Message):
    await message.answer("Привет, админ!")
