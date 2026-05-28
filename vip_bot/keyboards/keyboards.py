"""
Inline va Reply klaviaturalar
"""

from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

from config import settings
from locales import get_text


def main_menu_keyboard(lang: str = "uz") -> InlineKeyboardMarkup:
    """Asosiy menyu"""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="💎 VIP Obuna", callback_data="show_plans"),
        InlineKeyboardButton(text="📊 Mening holatim", callback_data="my_status")
    )
    builder.row(
        InlineKeyboardButton(text="👥 Referral", callback_data="referral"),
        InlineKeyboardButton(text="🎟 Promo kod", callback_data="promo_code")
    )
    builder.row(
        InlineKeyboardButton(text="🌐 Til", callback_data="change_language"),
        InlineKeyboardButton(text="📞 Yordam", callback_data="support")
    )
    return builder.as_markup()


def plans_keyboard(lang: str = "uz") -> InlineKeyboardMarkup:
    """Obuna rejalari"""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(
            text=f"1️⃣ 1 Oy — {settings.PRICE_1_MONTH:,}",
            callback_data="plan_1"
        )
    )
    builder.row(
        InlineKeyboardButton(
            text=f"3️⃣ 3 Oy — {settings.PRICE_3_MONTH:,} 🔥",
            callback_data="plan_3"
        )
    )
    builder.row(
        InlineKeyboardButton(
            text=f"🏆 12 Oy — {settings.PRICE_12_MONTH:,} 👑",
            callback_data="plan_12"
        )
    )
    builder.row(
        InlineKeyboardButton(text=get_text("back", lang), callback_data="main_menu")
    )
    return builder.as_markup()


def payment_methods_keyboard(months: int, lang: str = "uz") -> InlineKeyboardMarkup:
    """To'lov usullari"""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="💳 Click", callback_data=f"pay_click_{months}"),
        InlineKeyboardButton(text="💳 Payme", callback_data=f"pay_payme_{months}")
    )
    builder.row(
        InlineKeyboardButton(text="🏦 Uzum Bank", callback_data=f"pay_uzum_{months}"),
        InlineKeyboardButton(text="🪙 Crypto", callback_data=f"pay_crypto_{months}")
    )
    builder.row(
        InlineKeyboardButton(text=get_text("back", lang), callback_data="show_plans")
    )
    return builder.as_markup()


def payment_confirmation_keyboard(order_id: str, lang: str = "uz") -> InlineKeyboardMarkup:
    """To'lovni tasdiqlash"""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(
            text="✅ To'lovni tasdiqlash",
            callback_data=f"confirm_payment_{order_id}"
        )
    )
    builder.row(
        InlineKeyboardButton(text=get_text("cancel", lang), callback_data="show_plans")
    )
    return builder.as_markup()


def admin_payment_keyboard(order_id: str, telegram_id: int) -> InlineKeyboardMarkup:
    """Admin uchun to'lovni tasdiqlash/rad etish"""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(
            text="✅ Tasdiqlash",
            callback_data=f"admin_confirm_{order_id}_{telegram_id}"
        ),
        InlineKeyboardButton(
            text="❌ Rad etish",
            callback_data=f"admin_reject_{order_id}_{telegram_id}"
        )
    )
    return builder.as_markup()


def language_keyboard() -> InlineKeyboardMarkup:
    """Til tanlash"""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="🇺🇿 O'zbekcha", callback_data="lang_uz"),
        InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang_ru"),
        InlineKeyboardButton(text="🇬🇧 English", callback_data="lang_en")
    )
    return builder.as_markup()


def join_channel_keyboard(invite_link: str, lang: str = "uz") -> InlineKeyboardMarkup:
    """Kanalga qo'shilish"""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="🚀 VIP Kanalga Kirish", url=invite_link)
    )
    builder.row(
        InlineKeyboardButton(text="🏠 Bosh menyu", callback_data="main_menu")
    )
    return builder.as_markup()


def back_keyboard(callback: str = "main_menu", lang: str = "uz") -> InlineKeyboardMarkup:
    """Orqaga tugmasi"""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text=get_text("back", lang), callback_data=callback)
    )
    return builder.as_markup()


def admin_panel_keyboard() -> InlineKeyboardMarkup:
    """Admin panel"""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="👥 Foydalanuvchilar", callback_data="admin_users"),
        InlineKeyboardButton(text="💰 To'lovlar", callback_data="admin_payments")
    )
    builder.row(
        InlineKeyboardButton(text="👑 VIP ro'yxati", callback_data="admin_viplist"),
        InlineKeyboardButton(text="📢 Broadcast", callback_data="admin_broadcast")
    )
    builder.row(
        InlineKeyboardButton(text="🎟 Promo kod", callback_data="admin_create_promo"),
        InlineKeyboardButton(text="📊 Statistika", callback_data="admin_stats")
    )
    return builder.as_markup()
