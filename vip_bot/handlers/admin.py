"""
Admin panel handlerlari
"""

import logging
from datetime import datetime
from aiogram import Router, F, Bot
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from config import settings
from database.db import AsyncSessionLocal
from database.crud import (get_user_by_id, get_all_users, get_all_vip_users,
                            get_recent_payments, get_stats, confirm_payment,
                            update_user_vip, create_promo_code)
from keyboards.keyboards import admin_panel_keyboard, back_keyboard

router = Router()
logger = logging.getLogger(__name__)


def is_admin(user_id: int) -> bool:
    return user_id in settings.admin_ids_list


class AdminStates(StatesGroup):
    waiting_broadcast_message = State()
    waiting_promo_details = State()


# ─── ADMIN PANEL ────────────────────────────────────────────────────────────

@router.message(Command("admin"))
async def cmd_admin(message: Message):
    if not is_admin(message.from_user.id):
        await message.answer("⛔ Ruxsat yo'q!")
        return
    await message.answer("🛡 <b>Admin Panel</b>", reply_markup=admin_panel_keyboard())


@router.message(Command("users"))
async def cmd_users(message: Message):
    if not is_admin(message.from_user.id):
        return
    async with AsyncSessionLocal() as db:
        stats = await get_stats(db)
    await message.answer(
        f"👥 <b>Foydalanuvchilar:</b>\n\n"
        f"Jami: <b>{stats['total_users']}</b>\n"
        f"VIP: <b>{stats['vip_users']}</b>\n"
        f"Daromad: <b>{stats['total_revenue']:,.0f} so'm</b>"
    )


@router.message(Command("payments"))
async def cmd_payments(message: Message):
    if not is_admin(message.from_user.id):
        return
    async with AsyncSessionLocal() as db:
        payments = await get_recent_payments(db, limit=15)

    if not payments:
        await message.answer("💰 To'lovlar yo'q.")
        return

    text = "💰 <b>Oxirgi to'lovlar:</b>\n\n"
    for p in payments:
        status_emoji = "✅" if p.status == "confirmed" else "⏳" if p.status == "pending" else "❌"
        username = f"@{p.user.username}" if p.user and p.user.username else "—"
        text += (
            f"{status_emoji} <code>{p.order_id}</code>\n"
            f"   👤 {username} | 💵 {int(p.amount):,} | {p.subscription_months}oy\n"
            f"   📅 {p.created_at.strftime('%d.%m.%Y %H:%M')}\n\n"
        )
    await message.answer(text)


@router.message(Command("viplist"))
async def cmd_viplist(message: Message):
    if not is_admin(message.from_user.id):
        return
    async with AsyncSessionLocal() as db:
        vip_users = await get_all_vip_users(db)

    if not vip_users:
        await message.answer("👑 VIP a'zolar yo'q.")
        return

    text = f"👑 <b>Faol VIP a'zolar ({len(vip_users)}):</b>\n\n"
    for u in vip_users:
        username = f"@{u.username}" if u.username else u.full_name or "Noma'lum"
        expires = u.vip_expires_at.strftime("%d.%m.%Y") if u.vip_expires_at else "—"
        text += f"• {username} | <code>{u.telegram_id}</code> | {expires}\n"

    await message.answer(text)


@router.message(Command("broadcast"))
async def cmd_broadcast(message: Message, state: FSMContext):
    if not is_admin(message.from_user.id):
        return
    await state.set_state(AdminStates.waiting_broadcast_message)
    await message.answer(
        "📢 <b>Broadcast</b>\n\nBarcha foydalanuvchilarga yuboriladigan xabarni yozing:\n\n"
        "<i>Bekor qilish: /cancel</i>"
    )


@router.message(AdminStates.waiting_broadcast_message)
async def handle_broadcast_message(message: Message, state: FSMContext, bot: Bot):
    if not is_admin(message.from_user.id):
        return
    await state.clear()

    async with AsyncSessionLocal() as db:
        users = await get_all_users(db)

    sent = 0
    failed = 0
    status_msg = await message.answer(f"📤 Yuborilmoqda... 0/{len(users)}")

    for i, user in enumerate(users):
        try:
            await bot.send_message(user.telegram_id, message.text)
            sent += 1
        except Exception:
            failed += 1

        if (i + 1) % 20 == 0:
            try:
                await status_msg.edit_text(f"📤 Yuborilmoqda... {i+1}/{len(users)}")
            except Exception:
                pass

    await status_msg.edit_text(
        f"✅ <b>Broadcast yakunlandi!</b>\n\n"
        f"✅ Muvaffaqiyatli: {sent}\n"
        f"❌ Xato: {failed}"
    )


# ─── ADMIN TASDIQLASH ───────────────────────────────────────────────────────

@router.callback_query(F.data.startswith("admin_confirm_"))
async def cb_admin_confirm(callback: CallbackQuery, bot: Bot):
    if not is_admin(callback.from_user.id):
        await callback.answer("Ruxsat yo'q!", show_alert=True)
        return

    parts = callback.data.split("_")
    order_id = parts[2]
    telegram_id = int(parts[3])

    async with AsyncSessionLocal() as db:
        payment = await confirm_payment(db, order_id, transaction_id=None)
        if not payment:
            await callback.answer("To'lov topilmadi yoki allaqachon tasdiqlangan!", show_alert=True)
            return

        user = await update_user_vip(db, telegram_id, payment.subscription_months)

    # Foydalanuvchiga kanal linki yuborish
    try:
        invite_link = await bot.create_chat_invite_link(
            settings.VIP_CHANNEL_ID,
            member_limit=1,
            expire_date=int(user.vip_expires_at.timestamp())
        )
        link = invite_link.invite_link

        expires_str = user.vip_expires_at.strftime("%d.%m.%Y")
        from locales import get_text
        from keyboards.keyboards import join_channel_keyboard

        async with AsyncSessionLocal() as db:
            u = await get_user_by_id(db, telegram_id)
            lang = u.language if u else "uz"

        await bot.send_message(
            telegram_id,
            get_text("payment_confirmed", lang, expires=expires_str),
            reply_markup=join_channel_keyboard(link, lang)
        )
    except Exception as e:
        logger.error(f"Kanal linki yaratishda xato: {e}")
        await bot.send_message(telegram_id, "✅ To'lovingiz tasdiqlandi! Admin tez orada siz bilan bog'lanadi.")

    await callback.message.edit_text(
        callback.message.text + "\n\n✅ <b>TASDIQLANDI</b>",
        reply_markup=None
    )
    await callback.answer("✅ To'lov tasdiqlandi!")


@router.callback_query(F.data.startswith("admin_reject_"))
async def cb_admin_reject(callback: CallbackQuery, bot: Bot):
    if not is_admin(callback.from_user.id):
        await callback.answer("Ruxsat yo'q!", show_alert=True)
        return

    parts = callback.data.split("_")
    order_id = parts[2]
    telegram_id = int(parts[3])

    async with AsyncSessionLocal() as db:
        from sqlalchemy import update as sql_update
        from database.db import Payment
        await db.execute(
            sql_update(Payment)
            .where(Payment.order_id == order_id)
            .values(status="failed")
        )
        await db.commit()

    async with AsyncSessionLocal() as db:
        u = await get_user_by_id(db, telegram_id)
        lang = u.language if u else "uz"

    from locales import get_text
    try:
        await bot.send_message(telegram_id, get_text("payment_rejected", lang))
    except Exception as e:
        logger.error(f"Xabar yuborishda xato: {e}")

    await callback.message.edit_text(
        callback.message.text + "\n\n❌ <b>RAD ETILDI</b>",
        reply_markup=None
    )
    await callback.answer("❌ To'lov rad etildi.")


# ─── ADMIN STATS ────────────────────────────────────────────────────────────

@router.callback_query(F.data == "admin_stats")
async def cb_admin_stats(callback: CallbackQuery):
    if not is_admin(callback.from_user.id):
        return
    async with AsyncSessionLocal() as db:
        stats = await get_stats(db)

    await callback.message.edit_text(
        f"📊 <b>Statistika</b>\n\n"
        f"👥 Jami foydalanuvchilar: <b>{stats['total_users']}</b>\n"
        f"👑 Faol VIP: <b>{stats['vip_users']}</b>\n"
        f"💰 Jami daromad: <b>{stats['total_revenue']:,.0f} so'm</b>",
        reply_markup=back_keyboard("main_menu")
    )
    await callback.answer()


@router.message(Command("addpromo"))
async def cmd_addpromo(message: Message):
    """Promo kod qo'shish: /addpromo KOD FOIZ LIMIT"""
    if not is_admin(message.from_user.id):
        return
    args = message.text.split()
    if len(args) < 3:
        await message.answer("Foydalanish: /addpromo KOD CHEGIRMA_FOIZ [MAX_ISHLATISH]")
        return

    code = args[1]
    discount = int(args[2])
    max_uses = int(args[3]) if len(args) > 3 else None

    async with AsyncSessionLocal() as db:
        promo = await create_promo_code(
            db, code=code,
            discount_percent=discount,
            max_uses=max_uses,
            admin_id=message.from_user.id
        )
    await message.answer(
        f"✅ Promo kod yaratildi!\n\n"
        f"Kod: <code>{promo.code}</code>\n"
        f"Chegirma: {promo.discount_percent}%\n"
        f"Limit: {promo.max_uses or 'Cheksiz'}"
    )
