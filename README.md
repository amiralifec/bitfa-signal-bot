# BITFA Signal Scorer — Quality Layer v2.0.0

ربات تلگرام + داشبورد وب برای اسکن و امتیازدهی سیگنال‌های کانال BITFA.

## فایل‌های اصلی

| فایل | نقش |
|------|-----|
| `main.py` | FastAPI + وبهوک تلگرام + داشبورد + گزارش‌ها |
| `scorer.py` | موتور امتیازدهی + Price Action + Quality Layer |
| `QUALITY_LAYER.md` | مستند کامل قوانین کیفیت |

## لایه کیفیت (خلاصه)

- **Quality Gate**: Chase / Parabolic → HOT نمی‌شود، حجم پیشنهادی خیلی کوچک
- **ConfluenceQuality**: حجم + خریدار + MTF → اولویت بالاتر
- **ThinLiquidity**: لیکوئیدیتی نازک → جریمه و تگ
- **quality_score (0–10)**: امتیاز فشرده برای مرتب‌سازی
- **شفافیت**: `/rules` (وب) و `/rules` (تلگرام) + فیلد `quality_law`

جزئیات کامل در `QUALITY_LAYER.md`.

## دیپلوی سریع

1. این فایل‌ها را در ریپوی پروژه بگذار (یا جایگزین فایل‌های قبلی کن).
2. وابستگی‌ها مثل قبل: FastAPI, Telethon, pypdf, requests, …
3. متغیرهای محیطی قبلی (`BOT_TOKEN`, …) را حفظ کن.
4. سرویس (مثلاً Render) را redeploy کن.

## دستورات تلگرام

- `/scan` — اسکن کانال
- `/pump` — مومنتوم
- `/rules` — قوانین کیفیت
- تیکر / آدرس / PDF مستقیم

## API

- `GET /` — داشبورد
- `POST /analyze` — تحلیل تک‌تیکر
- `GET /rules` — قوانین JSON
- `GET /health` — سلامت

NFA | DYOR
