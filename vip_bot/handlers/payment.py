"""
To'lov handlerlari - Click, Payme, Uzum, Crypto
"""

import logging
from aiogram import Router, F, Bot
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from config import settings
from database.db import AsyncSessionLocal
from database.crud import (get_user_by_id, create_payment, get_payment_by_order,
                            get_promo_code, use_promo_code)
from keyboards.keyboards import (plans_keyboard, payment_methods_keyboard,
                                  payment_confirmation_keyboard, admin_payment_keyboard,
                                  back_keyboard, main_menu_keyboard)
from locales import get_text

router = Router()
logger = logging.getLogger(__name__)

PLAN_PRICES = {
    1: settings.PRICE_1_MONTH,
    3: settings.PRICE_3_MONTH,
    12: settings.PRICE_12_MONTH
}


class PaymentStates(StatesGroup):
    waiting_transaction_id = State()
    waiting_promo_code = State()


@router.callback_query(F.data == "show_plans")
async def cb_show_plans(callback: CallbackQuery):
    async with AsyncSessionLocal() as db:
        user = await get_user_by_id(db, callback.from_user.id)
    lang = user.language if user else "uz"
    await callback.message.edit_text(
        get_text("plans_title", lang),
        reply_markup=plans_keyboard(lang)
    )
    await callback.answer()


@router.callback_query(F.data.startswith("plan_"))
async def cb_choose_plan(callback: CallbackQuery, state: FSMContext):
    months = int(callback.data.split("_")[1])
    async with AsyncSessionLocal() as db:
        user = await get_user_by_id(db, callback.from_user.id)
    lang = user.language if user else "uz"

    await state.update_data(months=months, promo_code=None, discount=0)
    await callback.message.edit_text(
        get_text("choose_payment", lang),
        reply_markup=payment_methods_keyboard(months, lang)
    )
    await callback.answer()


@router.callback_query(F.data.startswith("pay_"))
async def cb_choose_payment_method(callback: CallbackQuery, state: FSMContext):
    """To'lov usulini tanlash va ko'rsatmalar berish"""
    parts = callback.data.split("_")
    method = parts[1]
    months = int(parts[2])

    async with AsyncSessionLocal() as db:
        user = await get_user_by_id(db, callback.from_user.id)
    lang = user.language if user else "uz"

    data = await state.get_data()
    discount = data.get("discount", 0)
    promo_code = data.get("promo_code")
    amount = PLAN_PRICES[months] - discount

    # To'lovni yaratish
    async with AsyncSessionLocal() as db:
        payment = await create_payment(
            db,
            user_id=callback.from_user.id,
            amount=amount,
            payment_method=method,
            months=months,
            promo_code=promo_code,
            discount=discount
        )
        if promo_code:
            await use_promo_code(db, promo_code)

    await state.update_data(order_id=payment.order_id, method=method)

    # To'lov ko'rsatmalari
    payment_details = _get_payment_details(method, lang)
    text = get_text("payment_instructions", lang,
                    order_id=payment.order_id,
                    amount=int(amount),
                    months=months,
                    payment_details=payment_details)

    await callback.message.edit_text(
        text,
        reply_markup=payment_confirmation_keyboard(payment.order_id, lang)
    )
    await callback.answer()


def _get_payment_details(method: str, lang: str) -> str:
    """To'lov usuli ma'lumotlari"""
    if method == "click":
        return get_text("click_details", lang,
                        card="8600 1234 5678 9012",
                        name="VIP Bot Admin")
    elif method == "payme":
        return get_text("payme_details", lang,
                        card="8600 9876 5432 1098",
                        name="VIP Bot Admin")
    elif method == "uzum":
        return get_text("uzum_details", lang,
                        card="8600 1111 2222 3333",
                        name="VIP Bot Admin")
    elif method == "crypto":
        return get_text("crypto_details", lang,
                        usdt=settings.CRYPTO_WALLET_USDT or "TXxxxxxx...",
                        btc=settings.CRYPTO_WALLET_BTC or "1Axxxxx...",
                        eth=settings.CRYPTO_WALLET_ETH or "0x1234...")
    return ""


@router.callback_query(F.data.startswith("confirm_payment_"))
async def cb_confirm_payment(callback: CallbackQuery, state: FSMContext, bot: Bot):
    """Foydalanuvchi to'lovni tasdiqladi - tranzaksiya ID so'rash"""
    order_id = callback.data.replace("confirm_payment_", "")
    async with AsyncSessionLocal() as db:
        user = await get_user_by_id(db, callback.from_user.id)
    lang = user.language if user else "uz"

    await state.update_data(order_id=order_id)
    await state.set_state(PaymentStates.waiting_transaction_id)

    await callback.message.edit_text(
        get_text("enter_transaction_id", lang),
        reply_markup=back_keyboard("main_menu", lang)
    )
    await callback.answer()


@router.message(PaymentStates.waiting_transaction_id)
async def handle_transaction_id(message: Message, state: FSMContext, bot: Bot):
    """Tranzaksiya ID qabul qilish va adminга yuborish"""
    transaction_id = message.text.strip()
    data = await state.get_data()
    order_id = data.get("order_id")

    async with AsyncSessionLocal() as db:
        user = await get_user_by_id(db, message.from_user.id)
        payment = await get_payment_by_order(db, order_id)

    lang = user.language if user else "uz"

    if not payment:
        await message.answer(get_text("error_occurred", lang))
        await state.clear()
        return

    # Tranzaksiya ID ni saqlash
    async with AsyncSessionLocal() as db:
        from sqlalchemy import update
        from database.db import Payment
        await db.execute(
            update(Payment)
            .where(Payment.order_id == order_id)
            .values(transaction_id=transaction_id)
        )
        await db.commit()

    await state.clear()
    await message.answer(get_text("payment_pending", lang))

    # Adminga xabar yuborish
    admin_text = get_text("admin_new_payment", "uz",
                          name=user.full_name or "Noma'lum",
                          username=user.username or "—",
                          telegram_id=user.telegram_id,
                          order_id=order_id,
                          method=payment.payment_method,
                          amount=int(payment.amount),
                          months=payment.subscription_months,
                          transaction_id=transaction_id)

    for admin_id in settings.admin_ids_list:
        try:
            await bot.send_message(
                admin_id,
                admin_text,
                reply_markup=admin_payment_keyboard(order_id, message.from_user.id)
            )
        except Exception as e:
            logger.error(f"Admin {admin_id} ga xabar yuborishda xato: {e}")


# ─── PROMO KOD ──────────────────────────────────────────────────────────────

@router.callback_query(F.data == "promo_code")
async def cb_promo_code(callback: CallbackQuery, state: FSMContext):
    async with AsyncSessionLocal() as db:
        user = await get_user_by_id(db, callback.from_user.id)
    lang = user.language if user else "uz"
    await state.set_state(PaymentStates.waiting_promo_code)
    await callback.message.edit_text(
        get_text("enter_promo", lang),
        reply_markup=back_keyboard("main_menu", lang)
    )
    await callback.answer()


@router.message(PaymentStates.waiting_promo_code)
async def handle_promo_code(message: Message, state: FSMContext):
    code = message.text.strip().upper()
    async with AsyncSessionLocal() as db:
        user = await get_user_by_id(db, message.from_user.id)
        promo = await get_promo_code(db, code)

    lang = user.language if user else "uz"

    if not promo:
        await message.answer(get_text("promo_invalid", lang))
        await state.clear()
        return

    discount_text = ""
    if promo.discount_percent:
        discount_text = f"{promo.discount_percent}%"
    elif promo.discount_amount:
        discount_text = f"{int(promo.discount_amount):,} so'm"
    if promo.bonus_days:
        discount_text += f" + {promo.bonus_days} kun bonus"

    await state.update_data(promo_code=code, discount=promo.discount_amount)
    await message.answer(
        get_text("promo_valid", lang, discount=discount_text),
        reply_markup=main_menu_keyboard(lang)
    )
    await state.clear()


# ─── REFERRAL ──────────────────────────────────────────────────────────────

@router.callback_query(F.data == "referral")
async def cb_referral(callback: CallbackQuery):
    async with AsyncSessionLocal() as db:
        user = await get_user_by_id(db, callback.from_user.id)
    lang = user.language if user else "uz"

    bot_info = await callback.bot.get_me()
    ref_link = f"https://t.me/{bot_info.username}?start={user.referral_code}"

    await callback.message.edit_text(
        get_text("referral_info", lang,
                 link=ref_link,
                 count=user.referral_count,
                 bonus_days=user.referral_bonus_days),
        reply_markup=back_keyboard("main_menu", lang)
    )
    await callback.answer()
