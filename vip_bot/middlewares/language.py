"""
Til middleware - har bir so'rovda foydalanuvchi tilini aniqlash
"""

from typing import Callable, Dict, Any, Awaitable
from aiogram import BaseMiddleware
from aiogram.types import Message

from database.db import AsyncSessionLocal
from database.crud import get_user_by_id


class LanguageMiddleware(BaseMiddleware):
    async def __call__(self, handler: Callable[[Message, Dict[str, Any]], Awaitable[Any]],
                       event: Message, data: Dict[str, Any]) -> Any:
        if hasattr(event, 'from_user') and event.from_user:
            async with AsyncSessionLocal() as db:
                user = await get_user_by_id(db, event.from_user.id)
                data["user_lang"] = user.language if user else "uz"
        return await handler(event, data)
