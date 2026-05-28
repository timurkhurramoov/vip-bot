"""
Spam himoya middleware
"""

import asyncio
from typing import Callable, Dict, Any, Awaitable
from aiogram import BaseMiddleware
from aiogram.types import Message


class ThrottlingMiddleware(BaseMiddleware):
    def __init__(self, rate_limit: float = 0.5):
        self.rate_limit = rate_limit
        self._user_timestamps: Dict[int, float] = {}

    async def __call__(self, handler: Callable[[Message, Dict[str, Any]], Awaitable[Any]],
                       event: Message, data: Dict[str, Any]) -> Any:
        if not hasattr(event, 'from_user') or not event.from_user:
            return await handler(event, data)

        user_id = event.from_user.id
        now = asyncio.get_event_loop().time()
        last_time = self._user_timestamps.get(user_id, 0)

        if now - last_time < self.rate_limit:
            return  # Spam - javob berma

        self._user_timestamps[user_id] = now
        return await handler(event, data)
