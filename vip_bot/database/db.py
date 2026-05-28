"""
Ma'lumotlar bazasi modellari va boshlash
SQLAlchemy async ORM
"""

from datetime import datetime
from typing import Optional
from sqlalchemy import (
    Column, Integer, String, Boolean, DateTime,
    BigInteger, Text, Float, ForeignKey, Index
)
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase, relationship

from config import settings

# Engine yaratish
engine = create_async_engine(
    settings.DATABASE_URL,
    echo=False,
    pool_pre_ping=True
)

AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False
)


class Base(DeclarativeBase):
    pass


class User(Base):
    """Foydalanuvchilar jadvali"""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    telegram_id = Column(BigInteger, unique=True, nullable=False, index=True)
    username = Column(String(100), nullable=True)
    full_name = Column(String(200), nullable=True)
    phone = Column(String(20), nullable=True)
    language = Column(String(5), default="uz")

    # VIP ma'lumotlari
    is_vip = Column(Boolean, default=False)
    vip_expires_at = Column(DateTime, nullable=True)

    # Referral tizimi
    referral_code = Column(String(20), unique=True, nullable=True)
    referred_by = Column(BigInteger, nullable=True)
    referral_count = Column(Integer, default=0)
    referral_bonus_days = Column(Integer, default=0)

    # Status
    is_banned = Column(Boolean, default=False)
    is_admin = Column(Boolean, default=False)

    # Vaqtlar
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Munosabatlar
    payments = relationship("Payment", back_populates="user", lazy="select")

    def __repr__(self):
        return f"<User {self.telegram_id} ({self.username})>"

    @property
    def is_subscription_active(self) -> bool:
        """Obuna faolligini tekshirish"""
        if not self.is_vip or not self.vip_expires_at:
            return False
        return self.vip_expires_at > datetime.utcnow()


class Payment(Base):
    """To'lovlar jadvali"""
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # To'lov ma'lumotlari
    order_id = Column(String(100), unique=True, nullable=False, index=True)
    amount = Column(Float, nullable=False)
    currency = Column(String(10), default="UZS")
    payment_method = Column(String(50), nullable=False)  # click, payme, uzum, crypto_btc, etc.
    subscription_months = Column(Integer, nullable=False)

    # Status
    status = Column(String(20), default="pending")  # pending, confirmed, failed, refunded
    transaction_id = Column(String(200), nullable=True)

    # Promo kod
    promo_code = Column(String(50), nullable=True)
    discount_amount = Column(Float, default=0)

    # Vaqtlar
    created_at = Column(DateTime, default=datetime.utcnow)
    confirmed_at = Column(DateTime, nullable=True)

    # Munosabat
    user = relationship("User", back_populates="payments")

    def __repr__(self):
        return f"<Payment {self.order_id} - {self.status}>"


class PromoCode(Base):
    """Promo kodlar jadvali"""
    __tablename__ = "promo_codes"

    id = Column(Integer, primary_key=True, autoincrement=True)
    code = Column(String(50), unique=True, nullable=False, index=True)
    discount_percent = Column(Integer, default=0)
    discount_amount = Column(Float, default=0)
    bonus_days = Column(Integer, default=0)

    max_uses = Column(Integer, nullable=True)  # None = cheksiz
    current_uses = Column(Integer, default=0)
    is_active = Column(Boolean, default=True)

    expires_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    created_by = Column(BigInteger, nullable=True)

    def __repr__(self):
        return f"<PromoCode {self.code}>"


class BroadcastHistory(Base):
    """Broadcast tarixiy jadvali"""
    __tablename__ = "broadcast_history"

    id = Column(Integer, primary_key=True, autoincrement=True)
    admin_id = Column(BigInteger, nullable=False)
    message_text = Column(Text, nullable=False)
    target_type = Column(String(20), default="all")  # all, vip, non_vip
    sent_count = Column(Integer, default=0)
    failed_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)


# Index'lar
Index("idx_user_vip", User.is_vip, User.vip_expires_at)
Index("idx_payment_status", Payment.status)


async def init_db():
    """Ma'lumotlar bazasini ishga tushirish"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def get_db():
    """DB session generator"""
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()
