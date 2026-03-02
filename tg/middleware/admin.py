from typing import Any, Awaitable, Callable, Dict

from aiogram import BaseMiddleware
from aiogram.types import TelegramObject, Message, CallbackQuery
from ..config.bot_config import TG_BOT_CONFIG


class AdminMiddleware(BaseMiddleware):
    def __init__(self, admin_id: int = None):
        self.admin_id = admin_id or TG_BOT_CONFIG.ADMIN_ID

    def is_admin(self, user_id: int) -> bool:
        return user_id == self.admin_id

    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any],
    ) -> Any:

        user_id = None

        if isinstance(event, Message):
            user_id = event.from_user.id
        elif isinstance(event, CallbackQuery):
            user_id = event.from_user
        else:
            user_id = 0

        if user_id and not self.is_admin(user_id):
            await event.answer(
                "🚫 Это не для тебя сделано и не для таких как ты", show_alert=True
            )
            return

        return await handler(event, data)
