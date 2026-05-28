"""
Scheduler - obuna muddati avtomatik tekshirish
Har 1 soatda bir marta ishlaydi
"""

import logging
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from aiogram import Bot

from config import settings
from database.db import AsyncSessionLocal
from database.crud import get_expired_vip_users, revoke_user_vip
from locales import get_text

logger = logging.getLogger(__name__)


async def check_expired_subscriptions(bot: Bot):
    """Muddati tugagan obunalarni tekshirish va foydalanuvchini chiqarish"""
    logger.info("Obuna muddatlari tekshirilmoqda...")

    async with AsyncSessionLocal() as db:
        expired_users = await get_expired_vip_users(db)

    for user in expired_users:
        try:
            # Kanaldan chiqarish
            await bot.ban_chat_member(
                chat_id=settings.VIP_CHANNEL_ID,
                user_id=user.telegram_id
            )
            # Darhol unban (kick qilish uchun)
            await bot.unban_chat_member(
                chat_id=settings.VIP_CHANNEL_ID,
                user_id=user.telegram_id,
                only_if_banned=True
            )

            # DB dan VIP olib tashlash
            async with AsyncSessionLocal() as db:
                await revoke_user_vip(db, user.telegram_id)

            # Foydalanuvchiga xabar
            lang = user.language or "uz"
            await bot.send_message(
                user.telegram_id,
                get_text("vip_expired_notification", lang)
            )
            logger.info(f"VIP bekor qilindi: {user.telegram_id}")

        except Exception as e:
            logger.error(f"VIP bekor qilishda xato {user.telegram_id}: {e}")
            # Hech bo'lmasa DB dan olib tashlash
            async with AsyncSessionLocal() as db:
                await revoke_user_vip(db, user.telegram_id)


async def start_scheduler(bot: Bot) -> AsyncIOScheduler:
    """Schedulerni ishga tushirish"""
    scheduler = AsyncIOScheduler(timezone="Asia/Tashkent")

    # Har 1 soatda obuna tekshirish
    scheduler.add_job(
        check_expired_subscriptions,
        "interval",
        hours=1,
        args=[bot],
        id="check_subscriptions"
    )

    scheduler.start()
    logger.info("Scheduler ishga tushdi")
    return scheduler
