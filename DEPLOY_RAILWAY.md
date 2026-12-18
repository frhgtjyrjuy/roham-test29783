# 🚀 راهنمای استقرار روی Railway

این پروژه از قبل برای Railway آماده است:

| فایل | نقش |
|---|---|
| `requirements.txt` | وابستگی‌ها (Flask + requests + bs4 + gunicorn) — Nixpacks خودکار تشخیص می‌دهد |
| `Procfile` | دستور شروع: `gunicorn -w 1 --threads 4 --timeout 180 -b 0.0.0.0:$PORT app:app` |
| `railway.json` | سازنده Nixpacks + سلامت‌سنجی روی `/api/stats` + `restartPolicyType: ON_FAILURE` |
| `app.py` | پورت را از متغیر محیطی `PORT` می‌گیرد (پورت پویای Railway) |
| `.gitignore` | جلوگیری از کامیت `data/index.json` و `__pycache__` |

> ⚠️ **نکته مهم:** سرور باید با **یک worker** اجرا شود (همین‌طور هم هست) چون ایندکس در حافظه نگه داشته می‌شود؛ با چند worker، صفحات خزیده‌شده بین آن‌ها پخش می‌شد.

---

## روش A — از طریق GitHub (پیشنهادی ✅)

### ۱. ساخت مخزن GitHub و آپلود کد

```bash
cd search-engine

# اگر ریپوی GitHub آماده دارید:
git remote add origin https://github.com/YOUR_USERNAME/jostojugar.git
git push -u origin main
```

اگر مخزن ندارید، اول از [github.com/new](https://github.com/new) یک **Repository خالی** بسازید (بدون README)، بعد دستورات بالا را بزنید.

### ۲. اتصال به Railway

1. وارد [railway.app](https://railway.app) شوید (با GitHub login ساده‌تر است)
2. دکمه **New Project** → **Deploy from GitHub repo**
3. مخزن `jostojugar` را انتخاب کنید
4. Railway خودکار `requirements.txt` و `Procfile` را تشخیص می‌دهد و شروع به build می‌کند

### ۳. تنظیمات Service (خودکار انجام می‌شود، فقط بررسی کنید)

- **Builder:** Nixpacks (خودکار)
- **Start Command:** از `Procfile` خوانده می‌شود
- Railway خودش متغیر `PORT` را ست می‌کند و `app.py` از آن استفاده می‌کند

### ۴. اتمام

چند دقیقه بعد دامنه‌ای مثل `https://jostojugar-production.up.railway.app` می‌گیرید. روی **Settings → Generate Domain** هم می‌توانید دامنه سفارشی بزنید.

---

## روش B — با Railway CLI (بدون GitHub)

```bash
# نصب CLI (نیاز به Node.js)
npm install -g @railway/cli

# ورود به حساب
railway login

# داخل پوشه پروژه
cd search-engine
railway init          # ساخت پروژه جدید
railway up            # آپلود و استقرار
railway domain        # ساخت دامنه عمومی
```

---

## ⚙️ متغیرهای محیطی اختیاری

| متغیر | پیش‌فرض | توضیح |
|---|---|---|
| `PORT` | `5000` | توسط Railway خودکار ست می‌شود — دست نزنید |
| `DATA_DIR` | `./data` | مسیر ذخیره `index.json` — برای Volume در Railway از این استفاده کنید |

### ذخیره‌سازی دائمی ایندکس (Volume)

فایل‌سیستم Railway بین هر Deploy پاک می‌شود؛ یعنی صفحات خزیده‌شده بعد از هر دیپلوی از بین می‌روند و فقط دیتای نمونه (۳۶ سند) برمی‌گردد. برای ماندگاری:

1. در Railway روی سرویس → **Volumes** → **Mount Volume** (مثلاً مسیر `/data`)
2. در **Variables** یک متغیر بسازید:
   ```
   DATA_DIR=/data
   ```
   (کد از قبل از این متغیر پشتیبانی می‌کند)

---

## 🧪 تست بعد از استقرار

```
https://YOUR-DOMAIN.up.railway.app/api/stats     → آمار ایندکس (JSON)
https://YOUR-DOMAIN.up.railway.app/api/search?q=python   → نتایج جستجو
https://YOUR-DOMAIN.up.railway.app/              → صفحه اصلی
```

از پنل ⚙️ داخل سایت هم می‌توانید خزش وب را از دامنه production تست کنید.

---

## 🔧 عیب‌یابی

| مشکل | راه‌حل |
|---|---|
| Build شکست خورد | در تب Logs ببینید؛ معمولاً مشکل از `requirements.txt` است |
| `Error: '' is not a valid port number` | یعنی دستور جای دیگری غیر از `Procfile` اجرا شده؛ Start Command را خالی بگذارید تا از `Procfile` خوانده شود |
| سایت بالا نمی‌آید | Settings → Healthcheck باید روی `/api/stats` باشد؛ لاگ‌ها را چک کنید |
| صفحات خزیده بعد از دیپلوی رفتند | Volume بزنید و `DATA_DIR=/data` بگذارید (بالا توضیح داده شد) |
| خزش کند است | طبیعی است؛ خزنده ۰.۳ ثانیه بین درخواست‌ها صبر می‌کند (احترام به سایت‌ها) |
