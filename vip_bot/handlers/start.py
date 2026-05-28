"""
/start va asosiy menyu handlerlari
"""

import logging
from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

from database.db import AsyncSessionLocal
from database.crud import get_or_create_user, get_user_by_id, update_user_language
from keyboards.keyboards import main_menu_keyboard, language_keyboard, plans_keyboard
from locales import get_text

router = Router()
logger = logging.getLogger(__name__)


@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    """Start komandasi"""
    await state.clear()
    args = message.text.split()
    referred_by = None

    # Referral linkni tekshirish
    if len(args) > 1:
        ref_code = args[1]
        async with AsyncSessionLocal() as db:
            from database.crud import get_user_by_referral_code
            ref_user = await get_user_by_referral_code(db, ref_code)
            if ref_user and ref_user.telegram_id != message.from_user.id:
                referred_by = ref_user.telegram_id

    # Foydalanuvchini yaratish/topish
    async with AsyncSessionLocal() as db:
        user = await get_or_create_user(
            db,
            telegram_id=message.from_user.id,
            username=message.from_user.username,
            full_name=message.from_user.full_name,
            referred_by=referred_by
        )
        lang = user.language

    await message.answer(
        get_text("welcome", lang),
        reply_markup=main_menu_keyboard(lang)
    )


@router.callback_query(F.data == "main_menu")
async def cb_main_menu(callback: CallbackQuery, state: FSMContext):
    """Bosh menyuga qaytish"""
    await state.clear()
    async with AsyncSessionLocal() as db:
        user = await get_user_by_id(db, callback.from_user.id)
        lang = user.language if user else "uz"

    await callback.message.edit_text(
        get_text("welcome", lang),
        reply_markup=main_menu_keyboard(lang)
    )
    await callback.answer()


@router.callback_query(F.data == "change_language")
async def cb_change_language(callback: CallbackQuery):
    """Til o'zgartirish"""
    await callback.message.edit_text(
        get_text("choose_language", "uz"),
        reply_markup=language_keyboard()
    )
    await callback.answer()


@router.callback_query(F.data.startswith("lang_"))
async def cb_set_language(callback: CallbackQuery):
    """Tilni o'rnatish"""
    lang = callback.data.split("_")[1]
    async with AsyncSessionLocal() as db:
        await update_user_language(db, callback.from_user.id, lang)

    await callback.message.edit_text(
        get_text("language_set", lang),
        reply_markup=main_menu_keyboard(lang)
    )
    await callback.answer()


@router.callback_query(F.data == "my_status")
async def cb_my_status(callback: CallbackQuery):
    """Foydalanuvchi holati"""
    async with AsyncSessionLocal() as db:
        user = await get_user_by_id(db, callback.from_user.id)

    if not user:
        await callback.answer("Xatolik!", show_alert=True)
        return

    lang = user.language
    if user.is_subscription_active:
        expires = user.vip_expires_at.strftime("%d.%m.%Y")
        text = get_text("vip_status_active", lang, expires=expires)
    else:
        text = get_text("vip_status_expired", lang)

    from keyboards.keyboards import back_keyboard
    await callback.message.edit_text(text, reply_markup=back_keyboard("main_menu", lang))
    await callback.answer()


@router.callback_query(F.data == "support")
async def cb_support(callback: CallbackQuery):
    async with AsyncSessionLocal() as db:
        user = await get_user_by_id(db, callback.from_user.id)
    lang = user.language if user else "uz"
    from keyboards.keyboards import back_keyboard
    await callback.message.edit_text(
        "📞 <b>Yordam</b>\n\nSavollar uchun: @admin_username",
        reply_markup=back_keyboard("main_menu", lang)
    )
    await callback.answer()
