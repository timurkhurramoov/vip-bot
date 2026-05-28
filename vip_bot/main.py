"""
VIP Telegram Bot - Main Entry Point
Author: VIP Bot System
"""

import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.fsm.storage.memory import MemoryStorage

from config import settings
from database.db import init_db
from handlers import start, payment, admin, subscription
from middlewares.throttling import ThrottlingMiddleware
from middlewares.language import LanguageMiddleware
from utils.scheduler import start_scheduler

# Logging sozlash
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("bot.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


async def main():
    """Bot asosiy funksiyasi"""
    logger.info("Bot ishga tushmoqda...")

    # Ma'lumotlar bazasini ishga tushirish
    await init_db()
    logger.info("Database initialized")

    # Bot va Dispatcher yaratish
    bot = Bot(
        token=settings.BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    dp = Dispatcher(storage=MemoryStorage())

    # Middleware'larni ulash
    dp.message.middleware(ThrottlingMiddleware(rate_limit=0.5))
    dp.message.middleware(LanguageMiddleware())

    # Handlerlarni ro'yxatdan o'tkazish
    dp.include_router(start.router)
    dp.include_router(payment.router)
    dp.include_router(admin.router)
    dp.include_router(subscription.router)

    # Scheduler (obuna muddati tekshirish)
    scheduler = await start_scheduler(bot)

    try:
        logger.info("Bot polling boshlandi")
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    except Exception as e:
        logger.error(f"Bot xatolik bilan to'xtadi: {e}")
    finally:
        scheduler.shutdown()
        await bot.session.close()
        logger.info("Bot to'xtatildi")


if __name__ == "__main__":
    asyncio.run(main())
