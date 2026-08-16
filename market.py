import yfinance as yf
import pandas as pd


def ema(series, n):
    return series.ewm(span=n, adjust=False).mean()


def rsi(series, n=14):
    delta = series.diff()
    gain = delta.clip(lower=0).rolling(n).mean()
    loss = (-delta.clip(upper=0)).rolling(n).mean()
    rs = gain / loss.replace(0, pd.NA)
    return 100 - (100 / (1 + rs))


def macd(series):
    line = ema(series, 12) - ema(series, 26)
    signal = line.ewm(span=9, adjust=False).mean()
    return line, signal


def scan_symbol(symbol):
    df = yf.download(symbol, period='6mo', interval='1d', auto_adjust=False, progress=False, threads=False)
    if df.empty or len(df) < 60:
        return None
    close = df['Close'].squeeze().dropna()
    volume = df['Volume'].squeeze().fillna(0)
    if len(close) < 60:
        return None
    price = float(close.iloc[-1])
    e20 = float(ema(close,20).iloc[-1])
    e50 = float(ema(close,50).iloc[-1])
    rv = float(rsi(close).iloc[-1])
    m, sig = macd(close)
    macd_line = float(m.iloc[-1]); macd_sig = float(sig.iloc[-1])
    avgvol = float(volume.tail(20).mean())
    vr = float(volume.iloc[-1] / avgvol) if avgvol > 0 else 0
    high20 = float(close.tail(20).max())
    low20 = float(close.tail(20).min())

    score = 0; reasons = []
    if price > e20: score += 1; reasons.append('فوق EMA20')
    if e20 > e50: score += 2; reasons.append('EMA20 أعلى EMA50')
    if rv >= 55: score += 1; reasons.append('RSI داعم')
    if macd_line > macd_sig: score += 2; reasons.append('MACD إيجابي')
    if vr >= 1.5: score += 2; reasons.append('Volume مرتفع')
    if price >= high20 * 0.99: score += 1; reasons.append('قرب قمة 20 يوم')
    if price > low20 * 1.05: score += 1; reasons.append('بعيد عن قاع 20 يوم')

    label = '🟢 إشارة صعود' if score >= 7 else '🟡 مراقبة'
    display = '^SPX' if symbol == '^SPX' else symbol
    msg = (f'{label} — {display}\n'
           f'السعر: {price:.2f}\n'
           f'Score: {score}/10\n'
           f'RSI: {rv:.1f}\n'
           f'Volume/Avg20: {vr:.2f}x\n'
           f'EMA20: {e20:.2f} | EMA50: {e50:.2f}\n'
           f'الأسباب: {", ".join(reasons) if reasons else "لا توجد"}\n\n'
           'تنبيه تحليلي فقط — ليس توصية شراء أو بيع.')
    return {'score': score, 'message': msg}
