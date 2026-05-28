"""
Ma'lumotlar bazasi bilan ishlash funksiyalari (CRUD)
"""

import uuid
import random
import string
from datetime import datetime, timedelta
from typing import Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, func, and_, or_
from sqlalchemy.orm import selectinload

from database.db import User, Payment, PromoCode, BroadcastHistory


def generate_referral_code(length: int = 8) -> str:
    """Noyob referral kod yaratish"""
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))


def generate_order_id() -> str:
    """Noyob order ID yaratish"""
    return f"VIP-{uuid.uuid4().hex[:12].upper()}"


# ─── USER CRUD ──────────────────────────────────────────────────────────────

async def get_or_create_user(db: AsyncSession, telegram_id: int, username: str = None,
                              full_name: str = None, referred_by: int = None) -> User:
    """Foydalanuvchini topish yoki yaratish"""
    result = await db.execute(select(User).where(User.telegram_id == telegram_id))
    user = result.scalar_one_or_none()

    if not user:
        referral_code = generate_referral_code()
        # Noyobligini tekshirish
        while True:
            existing = await db.execute(select(User).where(User.referral_code == referral_code))
            if not existing.scalar_one_or_none():
                break
            referral_code = generate_referral_code()

        user = User(
            telegram_id=telegram_id,
            username=username,
            full_name=full_name,
            referral_code=referral_code,
            referred_by=referred_by
        )
        db.add(user)

        # Referal bonus
        if referred_by:
            await add_referral_bonus(db, referred_by)

        await db.commit()
        await db.refresh(user)

    return user


async def get_user_by_id(db: AsyncSession, telegram_id: int) -> Optional[User]:
    """ID bo'yicha foydalanuvchi topish"""
    result = await db.execute(select(User).where(User.telegram_id == telegram_id))
    return result.scalar_one_or_none()


async def get_user_by_referral_code(db: AsyncSession, code: str) -> Optional[User]:
    """Referral kod bo'yicha foydalanuvchi topish"""
    result = await db.execute(select(User).where(User.referral_code == code))
    return result.scalar_one_or_none()


async def update_user_vip(db: AsyncSession, telegram_id: int, months: int) -> User:
    """Foydalanuvchi VIP obunasini yangilash"""
    user = await get_user_by_id(db, telegram_id)
    if not user:
        return None

    now = datetime.utcnow()
    if user.vip_expires_at and user.vip_expires_at > now:
        # Mavjud obunaga qo'shish
        new_expires = user.vip_expires_at + timedelta(days=30 * months)
    else:
        new_expires = now + timedelta(days=30 * months)

    # Referral bonus kunlarini qo'shish
    if user.referral_bonus_days > 0:
        new_expires += timedelta(days=user.referral_bonus_days)
        user.referral_bonus_days = 0

    user.is_vip = True
    user.vip_expires_at = new_expires
    await db.commit()
    await db.refresh(user)
    return user


async def revoke_user_vip(db: AsyncSession, telegram_id: int):
    """Foydalanuvchi VIPini bekor qilish"""
    await db.execute(
        update(User)
        .where(User.telegram_id == telegram_id)
        .values(is_vip=False)
    )
    await db.commit()


async def update_user_language(db: AsyncSession, telegram_id: int, lang: str):
    """Til sozlamasini yangilash"""
    await db.execute(
        update(User)
        .where(User.telegram_id == telegram_id)
        .values(language=lang)
    )
    await db.commit()


async def get_expired_vip_users(db: AsyncSession) -> List[User]:
    """Muddati o'tgan VIP foydalanuvchilarni olish"""
    result = await db.execute(
        select(User).where(
            and_(User.is_vip == True, User.vip_expires_at < datetime.utcnow())
        )
    )
    return result.scalars().all()


async def get_all_vip_users(db: AsyncSession) -> List[User]:
    """Barcha faol VIP foydalanuvchilarni olish"""
    result = await db.execute(
        select(User).where(
            and_(User.is_vip == True, User.vip_expires_at > datetime.utcnow())
        )
    )
    return result.scalars().all()


async def get_all_users(db: AsyncSession) -> List[User]:
    """Barcha foydalanuvchilarni olish"""
    result = await db.execute(select(User))
    return result.scalars().all()


async def get_stats(db: AsyncSession) -> dict:
    """Statistika ma'lumotlarini olish"""
    total = await db.execute(select(func.count(User.id)))
    vip_count = await db.execute(
        select(func.count(User.id)).where(
            and_(User.is_vip == True, User.vip_expires_at > datetime.utcnow())
        )
    )
    total_payments = await db.execute(
        select(func.sum(Payment.amount)).where(Payment.status == "confirmed")
    )
    return {
        "total_users": total.scalar() or 0,
        "vip_users": vip_count.scalar() or 0,
        "total_revenue": total_payments.scalar() or 0
    }


async def add_referral_bonus(db: AsyncSession, referrer_telegram_id: int):
    """Referral bonus qo'shish"""
    from config import settings
    await db.execute(
        update(User)
        .where(User.telegram_id == referrer_telegram_id)
        .values(
            referral_count=User.referral_count + 1,
            referral_bonus_days=User.referral_bonus_days + settings.REFERRAL_BONUS_DAYS
        )
    )
    await db.commit()


# ─── PAYMENT CRUD ───────────────────────────────────────────────────────────

async def create_payment(db: AsyncSession, user_id: int, amount: float,
                          payment_method: str, months: int,
                          promo_code: str = None, discount: float = 0) -> Payment:
    """Yangi to'lov yaratish"""
    result = await db.execute(select(User).where(User.telegram_id == user_id))
    user = result.scalar_one_or_none()

    payment = Payment(
        user_id=user.id,
        order_id=generate_order_id(),
        amount=amount,
        payment_method=payment_method,
        subscription_months=months,
        promo_code=promo_code,
        discount_amount=discount
    )
    db.add(payment)
    await db.commit()
    await db.refresh(payment)
    return payment


async def confirm_payment(db: AsyncSession, order_id: str, transaction_id: str = None) -> Optional[Payment]:
    """To'lovni tasdiqlash"""
    result = await db.execute(
        select(Payment)
        .where(Payment.order_id == order_id)
        .options(selectinload(Payment.user))
    )
    payment = result.scalar_one_or_none()

    if payment and payment.status == "pending":
        payment.status = "confirmed"
        payment.transaction_id = transaction_id
        payment.confirmed_at = datetime.utcnow()
        await db.commit()
        await db.refresh(payment)
    return payment


async def get_payment_by_order(db: AsyncSession, order_id: str) -> Optional[Payment]:
    """Order ID bo'yicha to'lov topish"""
    result = await db.execute(
        select(Payment)
        .where(Payment.order_id == order_id)
        .options(selectinload(Payment.user))
    )
    return result.scalar_one_or_none()


async def get_recent_payments(db: AsyncSession, limit: int = 20) -> List[Payment]:
    """Oxirgi to'lovlarni olish"""
    result = await db.execute(
        select(Payment)
        .options(selectinload(Payment.user))
        .order_by(Payment.created_at.desc())
        .limit(limit)
    )
    return result.scalars().all()


# ─── PROMO CODE CRUD ────────────────────────────────────────────────────────

async def get_promo_code(db: AsyncSession, code: str) -> Optional[PromoCode]:
    """Promo kodni tekshirish"""
    result = await db.execute(
        select(PromoCode).where(
            and_(
                PromoCode.code == code.upper(),
                PromoCode.is_active == True
            )
        )
    )
    promo = result.scalar_one_or_none()

    if promo:
        # Amal qilish muddatini tekshirish
        if promo.expires_at and promo.expires_at < datetime.utcnow():
            return None
        # Ishlatish limitini tekshirish
        if promo.max_uses and promo.current_uses >= promo.max_uses:
            return None
    return promo


async def use_promo_code(db: AsyncSession, code: str):
    """Promo kod ishlatilish sonini oshirish"""
    await db.execute(
        update(PromoCode)
        .where(PromoCode.code == code.upper())
        .values(current_uses=PromoCode.current_uses + 1)
    )
    await db.commit()


async def create_promo_code(db: AsyncSession, code: str, discount_percent: int = 0,
                             discount_amount: float = 0, bonus_days: int = 0,
                             max_uses: int = None, admin_id: int = None) -> PromoCode:
    """Yangi promo kod yaratish"""
    promo = PromoCode(
        code=code.upper(),
        discount_percent=discount_percent,
        discount_amount=discount_amount,
        bonus_days=bonus_days,
        max_uses=max_uses,
        created_by=admin_id
    )
    db.add(promo)
    await db.commit()
    await db.refresh(promo)
    return promo
