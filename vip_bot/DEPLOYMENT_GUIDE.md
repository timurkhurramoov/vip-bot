# 🚀 VIP Bot - To'liq O'rnatish Qo'llanmasi

---

## 📋 MUNDARIJA
1. Telegram Bot Token olish
2. VIP Kanal sozlash
3. VPS serverga o'rnatish
4. Botni ishga tushirish
5. Systemd bilan avtomatik ishlatish
6. To'lov tizimlarini ulash

---

## 1️⃣ TELEGRAM BOT TOKEN OLISH

1. Telegramda **@BotFather** ga yozing
2. `/newbot` yuboring
3. Botingiz nomini kiriting (masalan: `VIP Channel Bot`)
4. Username kiriting (masalan: `my_vip_channel_bot`)
5. BotFather sizga token beradi:
   ```
   1234567890:AAFxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
   ```
6. Bu tokenni `.env` faylga yozing: `BOT_TOKEN=...`

**Muhim sozlamalar:**
```
/setprivacy → Disable  (guruh xabarlarini o'qish)
/setjoingroups → Disable  (guruhga qo'shilishni bloklash)
```

---

## 2️⃣ VIP KANAL SOZLASH

### Kanal yaratish:
1. Telegram → Yangi kanal yarating
2. Kanal turini **Private** qiling
3. Kanalga botingizni **Admin** sifatida qo'shing
4. Bot admin huquqlari: **Foydalanuvchilarni boshqarish** ✅

### Kanal ID olish:
**Usul 1:** @username_to_id_bot ga kanal linkini yuboring

**Usul 2:** 
1. Kanalga istalgan xabar yuboring
2. Xabarni @JsonDumpBot ga forward qiling
3. `"chat": {"id": -1001234567890}` - mana shu ID

```
VIP_CHANNEL_ID=-1001234567890
```

---

## 3️⃣ VPS SERVERGA O'RNATISH

### Talablar:
- Ubuntu 20.04+ / Debian 11+
- Python 3.11+
- Minimal: 1 GB RAM, 10 GB disk

### Qadam 1: Serverni yangilash
```bash
sudo apt update && sudo apt upgrade -y
sudo apt install python3 python3-pip python3-venv git -y
```

### Qadam 2: Python 3.11 o'rnatish (agar yo'q bo'lsa)
```bash
sudo add-apt-repository ppa:deadsnakes/ppa
sudo apt update
sudo apt install python3.11 python3.11-venv python3.11-pip -y
```

### Qadam 3: Bot fayllarini yuklash
```bash
cd /home
mkdir vip_bot_project
cd vip_bot_project

# Fayllarni FTP/SFTP orqali yuklang yoki git clone:
# git clone https://github.com/sizning-repo/vip_bot.git .

# Yoki SCP orqali yuklash:
# scp -r ./vip_bot user@server_ip:/home/vip_bot_project/
```

### Qadam 4: Virtual muhit yaratish
```bash
cd /home/vip_bot_project/vip_bot
python3 -m venv venv
source venv/bin/activate
```

### Qadam 5: Kutubxonalarni o'rnatish
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Qadam 6: .env faylini sozlash
```bash
cp .env.example .env
nano .env
```

Kerakli ma'lumotlarni kiriting (BOT_TOKEN, ADMIN_IDS, VIP_CHANNEL_ID va boshqalar).

### Qadam 7: Botni test qilish
```bash
python main.py
```

Bot ishlamoqda bo'lsa, `Ctrl+C` bilan to'xtating va keyingi qadamga o'ting.

---

## 4️⃣ SYSTEMD BILAN AVTOMATIK ISHLATISH

### Service fayl yaratish:
```bash
sudo nano /etc/systemd/system/vip_bot.service
```

Quyidagini yozing:
```ini
[Unit]
Description=VIP Telegram Bot
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/home/vip_bot_project/vip_bot
ExecStart=/home/vip_bot_project/vip_bot/venv/bin/python main.py
Restart=always
RestartSec=10
StandardOutput=journal
StandardError=journal
Environment=PYTHONUNBUFFERED=1

[Install]
WantedBy=multi-user.target
```

### Serviceni ishga tushirish:
```bash
sudo systemctl daemon-reload
sudo systemctl enable vip_bot
sudo systemctl start vip_bot
sudo systemctl status vip_bot
```

### Foydali buyruqlar:
```bash
# Statusni ko'rish
sudo systemctl status vip_bot

# Loglarni ko'rish (real vaqtda)
sudo journalctl -u vip_bot -f

# Qayta ishga tushirish
sudo systemctl restart vip_bot

# To'xtatish
sudo systemctl stop vip_bot
```

---

## 5️⃣ TO'LOV TIZIMLARINI ULASH

### Click Merchant:
1. https://merchant.click.uz ga kiring
2. Hisob oching va merchant ro'yxatdan o'ting
3. `CLICK_MERCHANT_ID`, `CLICK_SERVICE_ID`, `CLICK_SECRET_KEY` ni oling
4. `.env` fayliga yozing

### Payme:
1. https://checkout.paycom.uz ga kiring  
2. Biznes hisob yarating
3. `PAYME_MERCHANT_ID` va `PAYME_SECRET_KEY` ni oling
4. Test rejimida sinab ko'ring: `PAYME_TEST_MODE=True`

### Uzum Bank:
1. https://business.uzumbank.uz ga murojaat qiling
2. Merchant hisob oching
3. API kalitlarni `.env` ga yozing

### Crypto (USDT/BTC/ETH):
- O'z wallet adresingizni `.env` ga yozing
- Foydalanuvchilar to'lovdan so'ng tranzaksiya ID yuboradi
- Admin tasdiqlaydi

---

## 6️⃣ ADMIN BUYRUQLARI

```
/admin       - Admin panel
/users       - Foydalanuvchilar statistikasi
/payments    - Oxirgi to'lovlar
/viplist     - Faol VIP a'zolar
/broadcast   - Barcha foydalanuvchilarga xabar
/addpromo    - Promo kod yaratish

# Promo kod qo'shish:
/addpromo SUMMER30 30 100
# (KOD, chegirma%, max ishlatish soni)
```

---

## 7️⃣ LOG FAYLLARNI KUZATISH

```bash
# Bot log fayli
tail -f /home/vip_bot_project/vip_bot/bot.log

# System log
sudo journalctl -u vip_bot -f --no-pager
```

---

## 8️⃣ MUAMMOLAR VA YECHIMLAR

| Muammo | Yechim |
|--------|--------|
| Bot javob bermayapti | `systemctl status vip_bot` tekshiring |
| Token xato | `.env` dagi `BOT_TOKEN` ni tekshiring |
| Kanal ID xato | `-100` bilan boshlanishini tekshiring |
| Bot kanalga qo'sha olmaydi | Botni kanal admini qiling |
| Database xato | `vip_bot.db` faylini o'chiring, qayta ishga tushiring |

---

## 📞 YORDAM

Muammo bo'lsa, `bot.log` faylini ko'ring yoki admin bilan bog'laning.

---

*VIP Bot v1.0 | Python + aiogram 3.x | SQLite*
