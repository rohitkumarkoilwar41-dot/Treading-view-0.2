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
        }
        .tf-row { display: flex; gap: 6px; margin-top: 6px; }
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
    </style>
""", unsafe_allow_html=True)

params = st.query_params
symbol = params.get("symbol", "OANDA:XAUUSD")
interval = params.get("interval", "5")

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

pair_html = ""
for name, sym in pairs:
    active = "active" if sym == symbol else ""
    link = f"?symbol={urllib.parse.quote(sym)}&interval={interval}"
    pair_html += f'<a class="pair-btn {active}" href="{link}">{name}</a>'

tf_html = ""
for label, val in tfs:
    active = "active" if val == interval else ""
    link = f"?symbol={urllib.parse.quote(symbol)}&interval={val}"
    tf_html += f'<a class="tf-btn {active}" href="{link}">{label}</a>'

pair_name = "GOLD"
for n, s in pairs:
    if s == symbol:
        pair_name = n
tf_label = "5m"
for lab, val in tfs:
    if val == interval:
        tf_label = lab

st.markdown(f"""
    <div class="tv-topbar">
        <div class="pair-row">{pair_html}</div>
        <div class="tf-row">{tf_html}</div>
    </div>
""", unsafe_allow_html=True)

# COUNTDOWN TIMER - Nayi candle kitni der me banegi
interval_min_map = {"1": 1, "5": 5, "15": 15, "60": 60, "240": 240, "D": 1440}
interval_min = interval_min_map.get(interval, 5)

timer_html = f"""
<div style="width:100%; background: linear-gradient(90deg, #1a1d2e, #131722); border:1px solid rgba(212,175,55,0.6); border-radius:12px; padding:10px 12px; font-family: sans-serif;">
    <div style="display:flex; justify-content:space-between; align-items:center;">
        <div style="color:#ccc; font-size:11px; font-weight:800; letter-spacing:1px;">⏳ NEXT CANDLE<br><span style="color:#fff; font-size:13px;">{pair_name} • {tf_label}</span></div>
        <div id="countdown" style="color:#ffd700; font-size:30px; font-weight:900; letter-spacing:1px;">--:--</div>
        <div id="next-time" style="color:#fff; font-size:12px; font-weight:800; text-align:right;">Next: --:-- IST</div>
    </div>
    <div style="height:10px; background:#2a2e3d; border-radius:10px; overflow:hidden; margin-top:8px;">
        <div id="progress" style="height:100%; width:0%; background:linear-gradient(90deg,#ffe27a,#d4af37);"></div>
    </div>
    <div id="candle-info" style="color:#ffd700; font-size:11px; font-weight:700; margin-top:6px; text-align:center;">Loading...</div>
    <div id="live-clock" style="color:#aaa; font-size:11px; font-weight:700; margin-top:2px; text-align:center;">--</div>
</div>
<script>
const intervalMin = {interval_min};
function pad(n) {{ return String(n).padStart(2,'0'); }}
function updateTimer() {{
  const now = new Date();
  const utc = now.getTime() + now.getTimezoneOffset()*60000;
  const ist = new Date(utc + 330*60000);
  let totalSec = intervalMin * 60;
  let remaining = 0;
  if (intervalMin >= 1440) {{
    const next = new Date(ist);
    next.setHours(24,0,0,0);
    remaining = Math.floor((next - ist)/1000);
    totalSec = 86400;
  }} else {{
    const minsSinceMid = ist.getHours()*60 + ist.getMinutes();
    const passed = (minsSinceMid % intervalMin)*60 + ist.getSeconds();
    remaining = totalSec - passed;
  }}
  if (remaining < 0) remaining = 0;
  const h = Math.floor(remaining/3600);
  const m = Math.floor((remaining%3600)/60);
  const s = remaining%60;
  let txt = "";
  if (h > 0) {{ txt = pad(h)+":"+pad(m)+":"+pad(s); }}
  else {{ txt = pad(m)+":"+pad(s); }}
  document.getElementById('countdown').textContent = txt;
  const nextDate = new Date(ist.getTime() + remaining*1000);
  const nextStr = pad(nextDate.getHours())+":"+pad(nextDate.getMinutes());
  document.getElementById('next-time').textContent = "Next: "+nextStr+" IST";
  const done = ((totalSec - remaining)/totalSec*100);
  document.getElementById('progress').style.width = done + "%";
  const curStart = new Date(ist.getTime() - (totalSec - remaining)*1000);
  const curStr = pad(curStart.getHours())+":"+pad(curStart.getMinutes());
  document.getElementById('candle-info').textContent = "Chal rahi candle: "+curStr+" wali | "+Math.floor(done)+"% bani | Nayi candle: "+nextStr+" par";
  document.getElementById('live-clock').textContent = "Abhi ka time IST: "+pad(ist.getHours())+":"+pad(ist.getMinutes())+":"+pad(ist.getSeconds());
}}
updateTimer();
setInterval(updateTimer, 1000);
</script>
"""

components.html(timer_html, height=125)

# TradingView Chart - Live, timing ke sath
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
<div style="width:100%; height:680px; border:1px solid rgba(212,175,55,0.55); border-radius:12px; overflow:hidden; background:#131722;">
    <iframe src="{tv_url}" style="width:100%; height:100%; border:none;" allowtransparency="true" scrolling="no" allowfullscreen></iframe>
</div>
"""
components.html(iframe_code, height=690)
