import streamlit as st
import streamlit.components.v1 as components
import urllib.parse

st.set_page_config(
    page_title="Live Chart - 【entity-TradingView¦canonical_name=TradingView】",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
    <style>
        .stApp { background: #0b0d12 !important; }
        .block-container {
            padding-top: 0.3rem !important;
            padding-bottom: 0.1rem !important;
            padding-left: 0.4rem !important;
            padding-right: 0.4rem !important;
            max-width: 100% !important;
        }
        header, footer, #MainMenu {visibility: hidden;}

        .tv-topbar {
            background: #131722;
            border: 1px solid rgba(212,175,55,0.55);
            border-radius: 12px;
            padding: 8px;
            margin-bottom: 8px;
            box-shadow: 0 0 20px rgba(212,175,55,0.15);
        }
        .pair-row { display: flex; gap: 6px; }
        .pair-btn {
            flex: 1;
            text-align: center;
            padding: 9px 0px;
            border-radius: 9px;
            background: #1c1f2a;
            color: #fff !important;
            text-decoration: none !important;
            font-weight: 800;
            font-size: 13px;
            border: 1px solid rgba(212,175,55,0.5);
        }
        .pair-btn.active {
            background: linear-gradient(90deg, #ffe27a, #d4af37) !important;
            color: #000 !important;
            border-color: #ffd700 !important;
        }
        .tf-row {
            display: flex;
            gap: 6px;
            margin-top: 6px;
        }
        .tf-btn {
            flex: 1;
            text-align: center;
            padding: 7px 0px;
            border-radius: 8px;
            background: #0f1117;
            color: #ccc !important;
            text-decoration: none !important;
            font-weight: 700;
            font-size: 12px;
            border: 1px solid rgba(255,255,255,0.12);
            min-width: 0;
        }
        .tf-btn.active {
            background: #d4af37 !important;
            color: #000 !important;
            font-weight: 900;
        }
        .live-line {
            text-align: center;
            color: #ffd700;
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 1px;
            margin-top: 6px;
        }
    </style>
""", unsafe_allow_html=True)

# URL se pair aur TF lo, taaki refresh par bhi wahi rahe
params = st.query_params
symbol = params.get("symbol", "OANDA:XAUUSD")
interval = params.get("interval", "5")

# Agar symbol list me nahi hai to default GOLD
if symbol not in ["OANDA:XAUUSD", "OANDA:EURUSD", "BINANCE:BTCUSDT"]:
    symbol = "OANDA:XAUUSD"
if interval not in ["1", "5", "15", "60", "240", "D"]:
    interval = "5"

pairs = [
    ("GOLD", "OANDA:XAUUSD"),
    ("EURUSD", "OANDA:EURUSD"),
    ("BTCUSD", "BINANCE:BTCUSDT"),
]

tfs = [
    ("1m", "1"),
    ("5m", "5"),
    ("15m", "15"),
    ("1H", "60"),
    ("4H", "240"),
    ("1D", "D"),
]

# Top Bar - Pair Buttons
pair_html = ""
for name, sym in pairs:
    active = "active" if sym == symbol else ""
    link = f"?symbol={urllib.parse.quote(sym)}&interval={interval}"
    pair_html += f'<a class="pair-btn {active}" href="{link}">{name}</a>'

# Top Bar - TF Buttons
tf_html = ""
for label, val in tfs:
    active = "active" if val == interval else ""
    link = f"?symbol={urllib.parse.quote(symbol)}&interval={val}"
    tf_html += f'<a class="tf-btn {active}" href="{link}">{label}</a>'

pair_name = dict(pairs).get(symbol, symbol) if False else ""
for n, s in pairs:
    if s == symbol:
        pair_name = n

tf_label = ""
for lab, val in tfs:
    if val == interval:
        tf_label = lab

st.markdown(f"""
    <div class="tv-topbar">
        <div class="pair-row">{pair_html}</div>
        <div class="tf-row">{tf_html}</div>
        <div class="live-line">● LIVE &nbsp; {pair_name} &nbsp;|&nbsp; TF: {tf_label} &nbsp;|&nbsp; Asia/Kolkata &nbsp;|&nbsp; Candle har {tf_label} me banegi</div>
    </div>
""", unsafe_allow_html=True)

# TradingView ka asli embed - yahi live chalega, timing ke sath
symbol_enc = urllib.parse.quote(symbol)
tv_url = (
    f"https://s.tradingview.com/widgetembed/?symbol={symbol_enc}"
    f"&interval={interval}"
    f"&hidesidetoolbar=0"
    f"&symboledit=1"
    f"&saveimage=1"
    f"&toolbarbg=131722"
    f"&theme=dark"
    f"&style=1"
    f"&timezone=Asia%2FKolkata"
    f"&withdateranges=1"
    f"&hidevolume=0"
    f"&allow_symbol_change=1"
    f"&locale=en"
)

iframe_code = f"""
<div style="width:100%; height:720px; border:1px solid rgba(212,175,55,0.55); border-radius:12px; overflow:hidden; background:#131722;">
    <iframe
        src="{tv_url}"
        style="width:100%; height:100%; border:none;"
        allowtransparency="true"
        scrolling="no"
        allowfullscreen>
    </iframe>
</div>
"""

components.html(iframe_code, height=730)
