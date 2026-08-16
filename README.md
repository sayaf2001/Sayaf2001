# Siyaf Market Bot — Prototype

روبوت تنبيهات تحليلي أولي لـ Telegram.

## ماذا يفعل؟
يراقب META وNVDA وTSLA وSPY وQQQ وSPX، ويحسب درجة مبسطة من 10 اعتمادًا على EMA20/50 وRSI وMACD وVolume وقرب السعر من قمة/قاع 20 يوم. عند وصول الدرجة إلى الحد المحدد يرسل تنبيهًا إلى Telegram.

## Render
1. ارفع الملفات إلى GitHub.
2. في Render أنشئ Web Service من المستودع.
3. Build Command: `pip install -r requirements.txt`
4. Start Command: `python app.py`
5. أضف Environment Variables:
   - `TELEGRAM_BOT_TOKEN` = توكن البوت (Secret)
   - `TELEGRAM_CHAT_ID` = Chat ID
   - `SYMBOLS` = `META,NVDA,TSLA,SPY,QQQ,^SPX`
   - `INTERVAL_SECONDS` = `300`
   - `MIN_SCORE` = `7`

## اختبار Telegram
بعد تشغيل الخدمة افتح مسار `/test` على رابط Render. يجب أن تصلك رسالة اختبار.

## مهم
هذا نموذج أولي تعليمي وليس توصية استثمارية ولا يضع أوامر تداول. بيانات yfinance ليست بديلًا عن مصدر لحظي مخصص للتداول، وقد تكون متأخرة أو محدودة. النسخة الأولى لا تحتوي على Options Flow ولا تنبيهات لحظية من TradingView.
