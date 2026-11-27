import streamlit as st
import streamlit.components.v1 as components
import urllib.parse

st.set_page_config(
    page_title="Live Chart - TradingView",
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
        .note {
            text-align:center; color:#aaa; font-size:11px; margin-top:6px;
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

# TIMER + SESSION - Timer ke neeche session likha hoga
interval_min_map = {"1": 1, "5": 5, "15": 15, "60": 60, "240": 240, "D": 1440}
interval_min = interval_min_map.get(interval, 5)

timer_session_html = f"""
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

    <div style="height:1px; background:rgba(255,255,255,0.1); margin:10px 0;"></div>

    <div id="session-main" style="text-align:center; color:#22c55e; font-size:13px; font-weight:900;">Session check ho raha hai...</div>
    <div id="session-sub" style="text-align:center; color:#ccc; font-size:11px; font-weight:700; margin-top:3px;">--</div>
    <div id="session-pills" style="display:flex; gap:6px; margin-top:8px;"></div>
    <div id="session-next" style="text-align:center; color:#ffd700; font-size:11px; font-weight:700; margin-top:6px;">--</div>
</div>
<script>
const intervalMin = {interval_min};
function pad(n) {{ return String(n).padStart(2,'0'); }}

function getIST() {{
  const now = new Date();
  const utc = now.getTime() + now.getTimezoneOffset()*60000;
  return new Date(utc + 330*60000);
}}

function updateTimer() {{
  const ist = getIST();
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

function updateSession() {{
  const ist = getIST();
  const day = ist.getDay();
  const mins = ist.getHours()*60 + ist.getMinutes();
  const minsExt = mins < 200 ? mins + 1440 : mins;

  const sessions = [
    {{ name: "Sydney", short: "SYD", start: 330, end: 870 }},
    {{ name: "Tokyo / Asia", short: "ASIA", start: 390, end: 930 }},
    {{ name: "London", short: "LON", start: 810, end: 1350 }},
    {{ name: "New York", short: "NY", start: 1110, end: 1650 }}
  ];

  let isClosed = false;
  if (day === 0) isClosed = true;
  if (day === 6 && mins > 150) isClosed = true;
  if (day === 1 && mins < 330) isClosed = true;

  let active = [];
  if (!isClosed) {{
    sessions.forEach(function(s) {{
      let cur = mins;
      if (s.name === "New York" && mins < 200) cur = minsExt;
      if (cur >= s.start && cur < s.end) active.push(s);
    }});
  }}

  const mainEl = document.getElementById('session-main');
  const subEl = document.getElementById('session-sub');
  const pillsEl = document.getElementById('session-pills');
  const nextEl = document.getElementById('session-next');

  let pills = "";
  sessions.forEach(function(s) {{
    const isOn = active.some(a => a.name === s.name);
    const bg = isOn ? "#22c55e" : "#2a2e3d";
    const col = isOn ? "#000" : "#aaa";
    const dot = isOn ? "● " : "○ ";
    pills += '<div style="flex:1; text-align:center; padding:6px 0; border-radius:8px; background:'+bg+'; color:'+col+'; font-size:11px; font-weight:900;">'+dot+s.short+'</div>';
  }});
  pillsEl.innerHTML = pills;

  if (isClosed) {{
    mainEl.textContent = "🔴 MARKET BAND HAI";
    mainEl.style.color = "#ef4444";
    subEl.textContent = "Forex band hai. Monday 05:30 AM IST par khulega";
    nextEl.textContent = "Agla Session: Sydney - Monday 05:30 AM";
    return;
  }}
  if (active.length === 0) {{
    mainEl.textContent = "🟡 SESSION GAP - Halki Movement";
    mainEl.style.color = "#facc15";
    subEl.textContent = "Abhi koi bada session nahi chal raha";
  }} else if (active.length >= 2) {{
    const names = active.map(a => a.name).join(" + ");
    mainEl.textContent = "🟢 LIVE: " + names + " OVERLAP";
    mainEl.style.color = "#22c55e";
    subEl.textContent = "Sabse zyada movement wala time - London + New York overlap";
  }} else {{
    mainEl.textContent = "🟢 LIVE: " + active[0].name + " SESSION";
    mainEl.style.color = "#22c55e";
    if (active[0].name === "London") subEl.textContent = "London session - GOLD / EURUSD me acchi movement";
    else if (active[0].name === "New York") subEl.textContent = "New York session - GOLD / BTC me tez movement";
    else if (active[0].name === "Tokyo / Asia") subEl.textContent = "Asia session - Dheemi movement, range market";
    else subEl.textContent = "Sydney session - Dheemi shuruaat";
  }}

  let nextName = "Sydney";
  let nextTime = "05:30 AM";
  if (active.length > 0) {{
    if (active.some(a => a.name === "Sydney")) {{ nextName = "Tokyo / Asia"; nextTime = "06:30 AM"; }}
    else if (active.some(a => a.name === "Tokyo / Asia")) {{ nextName = "London"; nextTime = "01:30 PM"; }}
    else if (active.some(a => a.name === "London")) {{ nextName = "New York"; nextTime = "06:30 PM"; }}
    else if (active.some(a => a.name === "New York")) {{ nextName = "Sydney"; nextTime = "05:30 AM Kal"; }}
  }}
  nextEl.textContent = "Agla Session: " + nextName + " - " + nextTime;
}}

updateTimer();
updateSession();
setInterval(updateTimer, 1000);
setInterval(updateSession, 1000);
</script>
"""

components.html(timer_session_html, height=250)

# TRADINGVIEW CHART - Full Tools + Drawing Save
chart_html = f"""
<div style="width:100%; height:720px; border:1px solid rgba(212,175,55,0.55); border-radius:12px; overflow:hidden; background:#131722;">
    <div id="tv_chart" style="width:100%; height:100%;"></div>
</div>
<script type="text/javascript" src="https://s3.tradingview.com/tv.js"></script>
<script type="text/javascript">
var saveKey = "janta_chart_{symbol}";
var widget = new TradingView.widget({{
  "autosize": true,
  "symbol": "{symbol}",
  "interval": "{interval}",
  "timezone": "Asia/Kolkata",
  "theme": "dark",
  "style": "1",
  "locale": "en",
  "toolbar_bg": "#131722",
  "enable_publishing": false,
  "allow_symbol_change": true,
  "container_id": "tv_chart",
  "hide_side_toolbar": false,
  "hide_top_toolbar": false,
  "hide_legend": false,
  "save_image": true,
  "withdateranges": true,
  "show_popup_button": true,
  "backgroundColor": "#131722",
  "gridColor": "rgba(255,255,255,0.06)"
}});
widget.onChartReady(function() {{
  try {{
    var saved = localStorage.getItem(saveKey);
    if (saved) {{
      widget.load(JSON.parse(saved));
    }}
  }} catch(e) {{}}
  widget.subscribe('onAutoSaveNeeded', function() {{
    widget.save(function(data) {{
      try {{ localStorage.setItem(saveKey, JSON.stringify(data)); }} catch(e) {{}}
    }});
  }});
  setInterval(function() {{
    widget.save(function(data) {{
      try {{ localStorage.setItem(saveKey, JSON.stringify(data)); }} catch(e) {{}}
    }});
  }}, 5000);
}});
</script>
"""

components.html(chart_html, height=730)

st.markdown('<div class="note">✏️ Drawing karne ke baad 5 second ruko, auto-save ho jayega. Dobara khologe to drawing wapas milegi. Left side wali patti me saare drawing tools hai, mobile me left edge wale arrow par tap karo.</div>', unsafe_allow_html=True)
