"""
Ko'p tilli qo'llab-quvvatlash
Uzbek (uz), Russian (ru), English (en)
"""

TEXTS = {
    # ── START ──────────────────────────────────────────────────────────────
    "welcome": {
        "uz": (
            "👑 <b>VIP Kanal Botga Xush Kelibsiz!</b>\n\n"
            "Bu bot orqali siz ekskluziv VIP kanalimizga a'zo bo'lishingiz mumkin.\n\n"
            "📌 <b>VIP A'zolik afzalliklari:</b>\n"
            "• Eksklyuziv signal va tahlillar\n"
            "• Premium kontent va darslar\n"
            "• 24/7 qo'llab-quvvatlash\n"
            "• Maxsus chegirmalar va bonuslar\n\n"
            "👇 Quyidan tanlang:"
        ),
        "ru": (
            "👑 <b>Добро пожаловать в VIP Canal Bot!</b>\n\n"
            "Через этот бот вы можете стать членом нашего эксклюзивного VIP канала.\n\n"
            "📌 <b>Преимущества VIP членства:</b>\n"
            "• Эксклюзивные сигналы и аналитика\n"
            "• Премиум контент и уроки\n"
            "• Поддержка 24/7\n"
            "• Специальные скидки и бонусы\n\n"
            "👇 Выберите ниже:"
        ),
        "en": (
            "👑 <b>Welcome to VIP Canal Bot!</b>\n\n"
            "Through this bot you can join our exclusive VIP channel.\n\n"
            "📌 <b>VIP Membership Benefits:</b>\n"
            "• Exclusive signals and analysis\n"
            "• Premium content and lessons\n"
            "• 24/7 support\n"
            "• Special discounts and bonuses\n\n"
            "👇 Choose below:"
        )
    },

    # ── PLANS ──────────────────────────────────────────────────────────────
    "plans_title": {
        "uz": "💎 <b>Obuna Rejalari</b>\n\nQuyidagi rejalardan birini tanlang:",
        "ru": "💎 <b>Тарифные планы</b>\n\nВыберите один из следующих планов:",
        "en": "💎 <b>Subscription Plans</b>\n\nChoose one of the following plans:"
    },
    "plan_1m": {
        "uz": "1️⃣ <b>1 Oylik</b> — {price:,} so'm",
        "ru": "1️⃣ <b>1 Месяц</b> — {price:,} сум",
        "en": "1️⃣ <b>1 Month</b> — {price:,} UZS"
    },
    "plan_3m": {
        "uz": "3️⃣ <b>3 Oylik</b> — {price:,} so'm <i>(tejamkor)</i>",
        "ru": "3️⃣ <b>3 Месяца</b> — {price:,} сум <i>(выгодно)</i>",
        "en": "3️⃣ <b>3 Months</b> — {price:,} UZS <i>(save more)</i>"
    },
    "plan_12m": {
        "uz": "🏆 <b>12 Oylik</b> — {price:,} so'm <i>(eng tejamkor)</i>",
        "ru": "🏆 <b>12 Месяцев</b> — {price:,} сум <i>(самый выгодный)</i>",
        "en": "🏆 <b>12 Months</b> — {price:,} UZS <i>(best value)</i>"
    },

    # ── PAYMENT ────────────────────────────────────────────────────────────
    "choose_payment": {
        "uz": "💳 <b>To'lov usulini tanlang:</b>",
        "ru": "💳 <b>Выберите способ оплаты:</b>",
        "en": "💳 <b>Choose payment method:</b>"
    },
    "payment_instructions": {
        "uz": (
            "📋 <b>To'lov ko'rsatmalari</b>\n\n"
            "🔖 Order ID: <code>{order_id}</code>\n"
            "💰 Summa: <b>{amount:,} so'm</b>\n"
            "📅 Reja: <b>{months} oylik</b>\n\n"
            "{payment_details}\n\n"
            "⚠️ <b>Muhim:</b> To'lov izohiga Order ID ni yozing!\n"
            "✅ To'lovdan so'ng <b>«To'lovni tasdiqlash»</b> ni bosing."
        ),
        "ru": (
            "📋 <b>Инструкция по оплате</b>\n\n"
            "🔖 Order ID: <code>{order_id}</code>\n"
            "💰 Сумма: <b>{amount:,} сум</b>\n"
            "📅 Тариф: <b>{months} месяцев</b>\n\n"
            "{payment_details}\n\n"
            "⚠️ <b>Важно:</b> Укажите Order ID в комментарии к платежу!\n"
            "✅ После оплаты нажмите <b>«Подтвердить оплату»</b>."
        ),
        "en": (
            "📋 <b>Payment Instructions</b>\n\n"
            "🔖 Order ID: <code>{order_id}</code>\n"
            "💰 Amount: <b>{amount:,} UZS</b>\n"
            "📅 Plan: <b>{months} months</b>\n\n"
            "{payment_details}\n\n"
            "⚠️ <b>Important:</b> Include Order ID in payment note!\n"
            "✅ After payment click <b>«Confirm Payment»</b>."
        )
    },
    "click_details": {
        "uz": "📱 <b>Click orqali to'lash:</b>\nKarta: <code>{card}</code>\nIsm: {name}",
        "ru": "📱 <b>Оплата через Click:</b>\nКарта: <code>{card}</code>\nИмя: {name}",
        "en": "📱 <b>Pay via Click:</b>\nCard: <code>{card}</code>\nName: {name}"
    },
    "payme_details": {
        "uz": "📱 <b>Payme orqali to'lash:</b>\nKarta: <code>{card}</code>\nIsm: {name}",
        "ru": "📱 <b>Оплата через Payme:</b>\nКарта: <code>{card}</code>\nИмя: {name}",
        "en": "📱 <b>Pay via Payme:</b>\nCard: <code>{card}</code>\nName: {name}"
    },
    "uzum_details": {
        "uz": "📱 <b>Uzum Bank orqali to'lash:</b>\nKarta: <code>{card}</code>\nIsm: {name}",
        "ru": "📱 <b>Оплата через Uzum Bank:</b>\nКарта: <code>{card}</code>\nИмя: {name}",
        "en": "📱 <b>Pay via Uzum Bank:</b>\nCard: <code>{card}</code>\nName: {name}"
    },
    "crypto_details": {
        "uz": (
            "🪙 <b>Crypto orqali to'lash:</b>\n\n"
            "USDT (TRC20): <code>{usdt}</code>\n"
            "BTC: <code>{btc}</code>\n"
            "ETH: <code>{eth}</code>\n\n"
            "⚠️ To'lov izohiga Order ID ni yozing!"
        ),
        "ru": (
            "🪙 <b>Оплата криптовалютой:</b>\n\n"
            "USDT (TRC20): <code>{usdt}</code>\n"
            "BTC: <code>{btc}</code>\n"
            "ETH: <code>{eth}</code>\n\n"
            "⚠️ Укажите Order ID в комментарии!"
        ),
        "en": (
            "🪙 <b>Pay with Crypto:</b>\n\n"
            "USDT (TRC20): <code>{usdt}</code>\n"
            "BTC: <code>{btc}</code>\n"
            "ETH: <code>{eth}</code>\n\n"
            "⚠️ Include Order ID in memo/note!"
        )
    },

    # ── CONFIRMATION ───────────────────────────────────────────────────────
    "enter_transaction_id": {
        "uz": "🔢 Iltimos, to'lov raqamini (tranzaksiya ID) yuboring:",
        "ru": "🔢 Пожалуйста, отправьте номер транзакции:",
        "en": "🔢 Please send the transaction ID:"
    },
    "payment_pending": {
        "uz": "⏳ To'lovingiz tekshirilmoqda. Admin tasdiqlagunga kutib turing...",
        "ru": "⏳ Ваш платёж проверяется. Ожидайте подтверждения администратора...",
        "en": "⏳ Your payment is being verified. Wait for admin confirmation..."
    },
    "payment_confirmed": {
        "uz": (
            "✅ <b>To'lov tasdiqlandi!</b>\n\n"
            "🎉 Tabriklaymiz! Siz VIP a'zosi bo'ldingiz!\n"
            "📅 Obuna muddati: <b>{expires}</b>\n\n"
            "👇 Quyidagi havola orqali kanalga qo'shiling:"
        ),
        "ru": (
            "✅ <b>Оплата подтверждена!</b>\n\n"
            "🎉 Поздравляем! Вы стали VIP участником!\n"
            "📅 Подписка до: <b>{expires}</b>\n\n"
            "👇 Присоединяйтесь по ссылке ниже:"
        ),
        "en": (
            "✅ <b>Payment confirmed!</b>\n\n"
            "🎉 Congratulations! You are now a VIP member!\n"
            "📅 Subscription until: <b>{expires}</b>\n\n"
            "👇 Join the channel via link below:"
        )
    },
    "payment_rejected": {
        "uz": "❌ To'lov rad etildi. Iltimos, qayta urinib ko'ring yoki @admin bilan bog'laning.",
        "ru": "❌ Платёж отклонён. Пожалуйста, попробуйте снова или свяжитесь с @admin.",
        "en": "❌ Payment rejected. Please try again or contact @admin."
    },

    # ── VIP STATUS ─────────────────────────────────────────────────────────
    "vip_status_active": {
        "uz": "✅ <b>VIP Holati:</b> Faol\n📅 Muddati: <b>{expires}</b>",
        "ru": "✅ <b>VIP Статус:</b> Активен\n📅 До: <b>{expires}</b>",
        "en": "✅ <b>VIP Status:</b> Active\n📅 Until: <b>{expires}</b>"
    },
    "vip_status_expired": {
        "uz": "❌ <b>VIP Holati:</b> Muddati tugagan. Obuna yangilang!",
        "ru": "❌ <b>VIP Статус:</b> Истёк. Обновите подписку!",
        "en": "❌ <b>VIP Status:</b> Expired. Please renew your subscription!"
    },
    "vip_expired_notification": {
        "uz": (
            "⚠️ <b>VIP obunangiz tugadi!</b>\n\n"
            "Kanalga kirishingiz bloklandi. Obunani yangilash uchun /start ni bosing."
        ),
        "ru": (
            "⚠️ <b>Ваша VIP подписка истекла!</b>\n\n"
            "Доступ к каналу заблокирован. Нажмите /start для продления."
        ),
        "en": (
            "⚠️ <b>Your VIP subscription has expired!</b>\n\n"
            "Channel access revoked. Press /start to renew."
        )
    },

    # ── REFERRAL ───────────────────────────────────────────────────────────
    "referral_info": {
        "uz": (
            "👥 <b>Referral Tizimi</b>\n\n"
            "Do'stlaringizni taklif qiling va bonus kunlar oling!\n\n"
            "🔗 Sizning havolangiz:\n<code>{link}</code>\n\n"
            "📊 Taklif qilinganlar: <b>{count}</b> kishi\n"
            "🎁 Bonus: <b>{bonus_days}</b> kun"
        ),
        "ru": (
            "👥 <b>Реферальная система</b>\n\n"
            "Приглашайте друзей и получайте бонусные дни!\n\n"
            "🔗 Ваша ссылка:\n<code>{link}</code>\n\n"
            "📊 Приглашено: <b>{count}</b> чел.\n"
            "🎁 Бонус: <b>{bonus_days}</b> дней"
        ),
        "en": (
            "👥 <b>Referral System</b>\n\n"
            "Invite friends and earn bonus days!\n\n"
            "🔗 Your link:\n<code>{link}</code>\n\n"
            "📊 Invited: <b>{count}</b> people\n"
            "🎁 Bonus: <b>{bonus_days}</b> days"
        )
    },

    # ── PROMO CODE ─────────────────────────────────────────────────────────
    "enter_promo": {
        "uz": "🎟 Promo kodingizni kiriting:",
        "ru": "🎟 Введите ваш промо-код:",
        "en": "🎟 Enter your promo code:"
    },
    "promo_valid": {
        "uz": "✅ Promo kod qabul qilindi! Chegirma: <b>{discount}</b>",
        "ru": "✅ Промо-код принят! Скидка: <b>{discount}</b>",
        "en": "✅ Promo code applied! Discount: <b>{discount}</b>"
    },
    "promo_invalid": {
        "uz": "❌ Noto'g'ri yoki muddati tugagan promo kod.",
        "ru": "❌ Неверный или истёкший промо-код.",
        "en": "❌ Invalid or expired promo code."
    },

    # ── ADMIN ──────────────────────────────────────────────────────────────
    "admin_new_payment": {
        "uz": (
            "💰 <b>Yangi to'lov!</b>\n\n"
            "👤 Foydalanuvchi: {name} (@{username})\n"
            "🆔 Telegram ID: <code>{telegram_id}</code>\n"
            "🔖 Order ID: <code>{order_id}</code>\n"
            "💳 Usul: {method}\n"
            "💵 Summa: <b>{amount:,} so'm</b>\n"
            "📅 Reja: {months} oylik\n"
            "🔢 Tranzaksiya: <code>{transaction_id}</code>"
        ),
        "ru": (
            "💰 <b>Новый платёж!</b>\n\n"
            "👤 Пользователь: {name} (@{username})\n"
            "🆔 Telegram ID: <code>{telegram_id}</code>\n"
            "🔖 Order ID: <code>{order_id}</code>\n"
            "💳 Метод: {method}\n"
            "💵 Сумма: <b>{amount:,} сум</b>\n"
            "📅 Тариф: {months} месяцев\n"
            "🔢 Транзакция: <code>{transaction_id}</code>"
        ),
        "en": (
            "💰 <b>New Payment!</b>\n\n"
            "👤 User: {name} (@{username})\n"
            "🆔 Telegram ID: <code>{telegram_id}</code>\n"
            "🔖 Order ID: <code>{order_id}</code>\n"
            "💳 Method: {method}\n"
            "💵 Amount: <b>{amount:,} UZS</b>\n"
            "📅 Plan: {months} months\n"
            "🔢 Transaction: <code>{transaction_id}</code>"
        )
    },

    # ── GENERAL ────────────────────────────────────────────────────────────
    "choose_language": {
        "uz": "🌐 Tilni tanlang:",
        "ru": "🌐 Выберите язык:",
        "en": "🌐 Choose language:"
    },
    "language_set": {
        "uz": "✅ Til o'rnatildi: O'zbek",
        "ru": "✅ Язык установлен: Русский",
        "en": "✅ Language set: English"
    },
    "back": {"uz": "⬅️ Orqaga", "ru": "⬅️ Назад", "en": "⬅️ Back"},
    "cancel": {"uz": "❌ Bekor qilish", "ru": "❌ Отмена", "en": "❌ Cancel"},
    "main_menu": {"uz": "🏠 Bosh menyu", "ru": "🏠 Главное меню", "en": "🏠 Main menu"},
    "not_admin": {
        "uz": "⛔ Siz admin emassiz!",
        "ru": "⛔ Вы не администратор!",
        "en": "⛔ You are not an admin!"
    },
    "error_occurred": {
        "uz": "❌ Xatolik yuz berdi. Iltimos, qayta urinib ko'ring.",
        "ru": "❌ Произошла ошибка. Пожалуйста, попробуйте снова.",
        "en": "❌ An error occurred. Please try again."
    }
}


def get_text(key: str, lang: str = "uz", **kwargs) -> str:
    """Matnni til bo'yicha olish"""
    text_dict = TEXTS.get(key, {})
    text = text_dict.get(lang) or text_dict.get("uz") or f"[{key}]"
    if kwargs:
        try:
            return text.format(**kwargs)
        except KeyError:
            return text
    return text
