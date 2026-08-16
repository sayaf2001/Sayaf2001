import os, time, threading, requests
from flask import Flask, jsonify
from market import scan_symbol

app = Flask(__name__)
BOT_TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN', '')
CHAT_ID = os.environ.get('TELEGRAM_CHAT_ID', '')
SYMBOLS = [s.strip() for s in os.environ.get('SYMBOLS','META,NVDA,TSLA,SPY,QQQ,^SPX').split(',') if s.strip()]
INTERVAL_SECONDS = int(os.environ.get('INTERVAL_SECONDS','300'))
MIN_SCORE = int(os.environ.get('MIN_SCORE','7'))


def telegram(text):
    if not BOT_TOKEN or not CHAT_ID:
        print('Telegram secrets are not configured')
        return False
    r = requests.post(f'https://api.telegram.org/bot{BOT_TOKEN}/sendMessage',
                      json={'chat_id': CHAT_ID, 'text': text}, timeout=15)
    r.raise_for_status()
    return True


def scan_loop():
    while True:
        for symbol in SYMBOLS:
            try:
                result = scan_symbol(symbol)
                if result and result['score'] >= MIN_SCORE:
                    telegram(result['message'])
            except Exception as exc:
                print(f'scan error {symbol}: {exc}')
        time.sleep(INTERVAL_SECONDS)


@app.get('/')
def home():
    return jsonify({'status':'ok','service':'Siyaf Market Bot','symbols':SYMBOLS})


@app.get('/test')
def test():
    ok = telegram('🤖 Siyaf Market Bot\n✅ الاتصال ناجح\nالنظام جاهز لمراقبة السوق.')
    return jsonify({'sent': ok})


if __name__ == '__main__':
    threading.Thread(target=scan_loop, daemon=True).start()
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT','10000')))
