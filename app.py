import streamlit as st
import streamlit.components.v1 as components
import urllib.parse

st.set_page_config(page_title="Chart", layout="wide", initial_sidebar_state="collapsed")

st.markdown("""
    <style>
        .stApp { background: #ffffff !important; }
        .block-container { padding: 0.3rem 0.4rem !important; max-width: 100% !important; }
        header, footer, #MainMenu { visibility: hidden; }
        .topbar { background: #131722; border: 1px solid rgba(212,175,55,0.55); border-radius: 10px; padding: 7px; margin-bottom: 7px; }
        .pair-row { display: flex; gap: 6px; }
        .pair-btn { flex: 1; text-align: center; padding: 8px 0px; border-radius: 8px; background: #1c1f2a; color: #fff !important; text-decoration: none !important; font-weight: 800; font-size: 13px; border: 1px solid rgba(212,175,55,0.5); }
        .pair-btn.active { background: linear-gradient(90deg, #ffe27a, #d4af37) !important; color: #000 !important; }
        .tf-row { display: flex; gap: 6px; margin-top: 6px; }
        .tf-btn { flex: 1; text-align: center; padding: 6px 0px; border-radius: 7px; background: #0f1117; color: #ccc !important; text-decoration: none !important; font-weight: 700; font-size: 12px; border: 1px solid rgba(255,255,255,0.12); }
        .tf-btn.active { background: #d4af37 !important; color: #000 !important; font-weight: 900; }
        .viewbar { display: flex; gap: 6px; margin-bottom: 7px; }
        .view-btn { flex: 1; text-align: center; padding: 8px 0px; border-radius: 8px; background: #131722; color: #ffd700 !important; text-decoration: none !important; font-weight: 900; font-size: 13px; border: 1px solid rgba(212,175,55,0.6); }
    </style>
""", unsafe_allow_html=True)

params = st.query_params
symbol = params.get("symbol", "OANDA:XAUUSD")
interval = params.get("interval", "15")
fullscreen = params.get("fullscreen", "0") == "1"
if symbol not in ["OANDA:XAUUSD", "OANDA:EURUSD", "BINANCE:BTCUSDT"]:
    symbol = "OANDA:XAUUSD"
if interval not in ["1", "5", "15", "60", "240", "D"]:
    interval = "15"

pairs = [("GOLD", "OANDA:XAUUSD"), ("EURUSD", "OANDA:EURUSD"), ("BTCUSD", "BINANCE:BTCUSDT")]
tfs = [("1m", "1"), ("5m", "5"), ("15m", "15"), ("1H", "60"), ("4H", "240"), ("1D", "D")]

def link(sym, tf, fs):
    return f"?symbol={urllib.parse.quote(sym)}&interval={tf}&fullscreen={fs}"

pair_name = "GOLD"
for n, s in pairs:
    if s == symbol:
        pair_name = n
tf_label = "15m"
for lab, val in tfs:
    if val == interval:
        tf_label = lab

if not fullscreen:
    pair_html = ""
    for name, sym in pairs:
        active = "active" if sym == symbol else ""
        pair_html += f'<a class="pair-btn {active}" href="{link(sym, interval, "0")}">{name}</a>'
    tf_html = ""
    for label, val in tfs:
        active = "active" if val == interval else ""
        tf_html += f'<a class="tf-btn {active}" href="{link(symbol, val, "0")}">{label}</a>'
    st.markdown(f'<div class="topbar"><div class="pair-row">{pair_html}</div><div class="tf-row">{tf_html}</div></div>', unsafe_allow_html=True)

    interval_min_map = {"1": 1, "5": 5, "15": 15, "60": 60, "240": 240, "D": 1440}
    interval_min = interval_min_map.get(interval, 15)
    timer_html = f"""
    <div style="width:100%; background:#0f1117; border:1px solid rgba(212,175,55,0.6); border-radius:10px; padding:8px 10px; font-family:sans-serif;">
        <div style="display:flex; justify-content:space-between; align-items:center;">
            <div style="color:#ccc; font-size:10px; font-weight:800;">NEXT CANDLE<br><span style="color:#fff; font-size:12px;">{pair_name} • {tf_label}</span></div>
            <div id="countdown" style="color:#ffd700; font-size:26px; font-weight:900;">--:--</div>
            <div style="text-align:right;"><div id="next-time" style="color:#fff; font-size:11px; font-weight:800;">Next: --:--</div><div id="live-clock" style="color:#aaa; font-size:10px; font-weight:700;">--</div></div>
        </div>
        <div style="height:6px; background:#2a2e3d; border-radius:10px; overflow:hidden; margin-top:6px;"><div id="progress" style="height:100%; width:0%; background:linear-gradient(90deg,#ffe27a,#d4af37);"></div></div>
        <div id="session-main" style="text-align:center; color:#22c55e; font-size:12px; font-weight:900; margin-top:6px;">Session check...</div>
        <div id="session-pills" style="display:flex; gap:4px; margin-top:6px;"></div>
    </div>
    <script>
    const intervalMin = {interval_min};
    function pad(n) {{ return String(n).padStart(2,'0'); }}
    function getIST() {{ const now = new Date(); const utc = now.getTime() + now.getTimezoneOffset()*60000; return new Date(utc + 330*60000); }}
    function updateAll() {{
      const ist = getIST();
      let totalSec = intervalMin * 60; let remaining = 0;
      if (intervalMin >= 1440) {{ const next = new Date(ist); next.setHours(24,0,0,0); remaining = Math.floor((next - ist)/1000); totalSec = 86400; }}
      else {{ const minsSinceMid = ist.getHours()*60 + ist.getMinutes(); const passed = (minsSinceMid % intervalMin)*60 + ist.getSeconds(); remaining = totalSec - passed; }}
      if (remaining < 0) remaining = 0;
      const h = Math.floor(remaining/3600); const m = Math.floor((remaining%3600)/60); const s = remaining%60;
      document.getElementById('countdown').textContent = h > 0 ? pad(h)+":"+pad(m)+":"+pad(s) : pad(m)+":"+pad(s);
      const nextDate = new Date(ist.getTime() + remaining*1000);
      document.getElementById('next-time').textContent = "Next: "+pad(nextDate.getHours())+":"+pad(nextDate.getMinutes())+" IST";
      document.getElementById('live-clock').textContent = pad(ist.getHours())+":"+pad(ist.getMinutes())+":"+pad(ist.getSeconds())+" IST";
      document.getElementById('progress').style.width = ((totalSec - remaining)/totalSec*100) + "%";
      const day = ist.getDay(); const mins = ist.getHours()*60 + ist.getMinutes(); const minsExt = mins < 200 ? mins + 1440 : mins;
      const sessions = [{{n:"Sydney", s:"SYD", st:330, en:870}}, {{n:"Tokyo / Asia", s:"ASIA", st:390, en:930}}, {{n:"London", s:"LON", st:810, en:1350}}, {{n:"New York", s:"NY", st:1110, en:1650}}];
      let closed = (day===0) || (day===6 && mins>150) || (day===1 && mins<330);
      let active = [];
      if (!closed) {{ sessions.forEach(function(x) {{ let cur = mins; if (x.n==="New York" && mins<200) cur = minsExt; if (cur>=x.st && cur<x.en) active.push(x); }}); }}
      let pills = "";
      sessions.forEach(function(x) {{ const on = active.some(a=>a.n===x.n); pills += '<div style="flex:1; text-align:center; padding:5px 0; border-radius:6px; background:'+(on?"#22c55e":"#2a2e3d")+'; color:'+(on?"#000":"#aaa")+'; font-size:10px; font-weight:900;">'+(on?"● ":"○ ")+x.s+'</div>'; }});
      document.getElementById('session-pills').innerHTML = pills;
      const main = document.getElementById('session-main');
      if (closed) {{ main.textContent = "🔴 MARKET BAND HAI - Monday 05:30 AM par khulega"; main.style.color = "#ef4444"; }}
      else if (active.length >= 2) {{ main.textContent = "🟢 LIVE: "+active.map(a=>a.n).join(" + ")+" OVERLAP - Sabse Zyada Movement"; main.style.color = "#22c55e"; }}
      else if (active.length === 1) {{ main.textContent = "🟢 LIVE: "+active[0].n+" SESSION CHAL RAHA HAI"; main.style.color = "#22c55e"; }}
      else {{ main.textContent = "🟡 SESSION GAP - Halki Movement"; main.style.color = "#facc15"; }}
    }}
    updateAll(); setInterval(updateAll, 1000);
    </script>
    """
    components.html(timer_html, height=135)
    st.markdown(f'<div class="viewbar"><a class="view-btn" href="{link(symbol, interval, "1")}">⛶ FULL VIEW</a></div>', unsafe_allow_html=True)
    chart_h = 680
    comp_h = 690
else:
    st.markdown(f'<div class="viewbar"><a class="view-btn" href="{link(symbol, interval, "0")}">✕ EXIT FULL VIEW</a></div>', unsafe_allow_html=True)
    chart_h = 950
    comp_h = 960

# Chart + Arrow Toggle - Chart ke bagal me arrow, click karne par drawing khulega / band hoga
chart_html = f"""
<div id="chart_wrap" style="position:relative; width:100%; height:{chart_h}px; border:1px solid rgba(212,175,55,0.55); border-radius:10px; overflow:hidden; background:#ffffff;">
    <div id="tv_chart" style="width:100%; height:100%;"></div>
    <div id="arrowBtn" title="Drawing kholo" style="position:absolute; left:0; top:50%; transform:translateY(-50%); z-index:999; width:30px; height:64px; background:linear-gradient(180deg,#ffe27a,#d4af37); color:#000; display:flex; align-items:center; justify-content:center; font-size:18px; font-weight:900; border-radius:0 10px 10px 0; cursor:pointer; box-shadow:2px 0 10px rgba(0,0,0,0.4); user-select:none;">▶</div>
</div>
<script type="text/javascript" src="https://s3.tradingview.com/tv.js"></script>
<script type="text/javascript">
var saveKey = "janta_chart_{symbol}";
var toolsVisible = false;
var curWidget = null;
function createWidget(hideToolbar) {{
  document.getElementById('tv_chart').innerHTML = "";
  curWidget = new 【entity-TradingView¦canonical_name=TradingView】.widget({{
    "autosize": true,
    "symbol": "{symbol}",
    "interval": "{interval}",
    "timezone": "Asia/Kolkata",
    "theme": "light",
    "style": "1",
    "locale": "en",
    "toolbar_bg": "#f1f3f6",
    "enable_publishing": false,
    "allow_symbol_change": true,
    "container_id": "tv_chart",
    "hide_side_toolbar": hideToolbar,
    "hide_top_toolbar": false,
    "hide_legend": false,
    "save_image": true,
    "withdateranges": true,
    "show_popup_button": true,
    "backgroundColor": "#ffffff",
    "gridColor": "rgba(0,0,0,0.06)"
  }});
  curWidget.onChartReady(function() {{
    try {{ var saved = localStorage.getItem(saveKey); if (saved) {{ curWidget.load(JSON.parse(saved)); }} }} catch(e) {{}}
    curWidget.subscribe('onAutoSaveNeeded', function() {{
      curWidget.save(function(data) {{ try {{ localStorage.setItem(saveKey, JSON.stringify(data)); }} catch(e) {{}} }});
    }});
  }});
}}
createWidget(true);
document.getElementById('arrowBtn').addEventListener('click', function() {{
  var btn = document.getElementById('arrowBtn');
  function toggle() {{
    toolsVisible = !toolsVisible;
    btn.textContent = toolsVisible ? "◀" : "▶";
    btn.title = toolsVisible ? "Drawing band karo" : "Drawing kholo";
    createWidget(!toolsVisible);
  }}
  if (curWidget) {{
    curWidget.save(function(data) {{ try {{ localStorage.setItem(saveKey, JSON.stringify(data)); }} catch(e) {{}} toggle(); }});
  }} else {{ toggle(); }}
}});
</script>
"""
components.html(chart_html, height=comp_h)
