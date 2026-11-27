import streamlit as st
import streamlit.components.v1 as components
import urllib.parse

st.set_page_config(page_title="Chart", layout="wide", initial_sidebar_state="collapsed")

st.markdown("""
    <style>
        .stApp { background: #ffffff !important; }
        .block-container { padding: 0.2rem 0.3rem !important; max-width: 100% !important; }
        header, footer, #MainMenu { visibility: hidden; }
        .topbar { background: #131722; border: 1px solid rgba(212,175,55,0.55); border-radius: 8px; padding: 7px; margin-bottom: 6px; }
        .pair-row { display: flex; gap: 6px; }
        .pair-btn { flex: 1; text-align: center; padding: 8px 0px; border-radius: 8px; background: #1c1f2a; color: #fff !important; text-decoration: none !important; font-weight: 800; font-size: 13px; border: 1px solid rgba(212,175,55,0.5); }
        .pair-btn.active { background: linear-gradient(90deg, #ffe27a, #d4af37) !important; color: #000 !important; }
        .tf-row { display: flex; gap: 6px; margin-top: 6px; }
        .tf-btn { flex: 1; text-align: center; padding: 6px 0px; border-radius: 7px; background: #0f1117; color: #ccc !important; text-decoration: none !important; font-weight: 700; font-size: 12px; border: 1px solid rgba(255,255,255,0.12); }
        .tf-btn.active { background: #d4af37 !important; color: #000 !important; font-weight: 900; }
        .viewbar { display: flex; gap: 6px; margin-bottom: 6px; }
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

def make_link(sym, tf, fs):
    return "?symbol=" + urllib.parse.quote(sym) + "&interval=" + tf + "&fullscreen=" + fs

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
        pair_html += '<a class="pair-btn ' + active + '" href="' + make_link(sym, interval, "0") + '">' + name + '</a>'
    tf_html = ""
    for label, val in tfs:
        active = "active" if val == interval else ""
        tf_html += '<a class="tf-btn ' + active + '" href="' + make_link(symbol, val, "0") + '">' + label + '</a>'
    st.markdown('<div class="topbar"><div class="pair-row">' + pair_html + '</div><div class="tf-row">' + tf_html + '</div></div>', unsafe_allow_html=True)

    interval_min_map = {"1": 1, "5": 5, "15": 15, "60": 60, "240": 240, "D": 1440}
    interval_min = interval_min_map.get(interval, 15)

    timer_template = """
    <div style="width:100%; background:#0f1117; border:1px solid rgba(212,175,55,0.6); border-radius:8px; padding:8px 10px; font-family:sans-serif;">
        <div style="display:flex; justify-content:space-between; align-items:center;">
            <div style="color:#ccc; font-size:10px; font-weight:800;">NEXT CANDLE<br><span style="color:#fff; font-size:12px;">PAIR_NAME_PH - TF_LABEL_PH</span></div>
            <div id="countdown" style="color:#ffd700; font-size:26px; font-weight:900;">--:--</div>
            <div style="text-align:right;"><div id="next-time" style="color:#fff; font-size:11px; font-weight:800;">Next: --:--</div><div id="live-clock" style="color:#aaa; font-size:10px; font-weight:700;">--</div></div>
        </div>
        <div style="height:6px; background:#2a2e3d; border-radius:10px; overflow:hidden; margin-top:6px;"><div id="progress" style="height:100%; width:0%; background:linear-gradient(90deg,#ffe27a,#d4af37);"></div></div>
        <div id="session-main" style="text-align:center; color:#22c55e; font-size:12px; font-weight:900; margin-top:6px;">Session check...</div>
        <div id="session-pills" style="display:flex; gap:4px; margin-top:6px;"></div>
    </div>
    <script>
    var intervalMin = INTERVAL_MIN_PH;
    function pad(n) { return String(n).padStart(2, '0'); }
    function getIST() { var now = new Date(); var utc = now.getTime() + now.getTimezoneOffset() * 60000; return new Date(utc + 330 * 60000); }
    function updateAll() {
      var ist = getIST();
      var totalSec = intervalMin * 60;
      var remaining = 0;
      if (intervalMin >= 1440) { var nxt = new Date(ist); nxt.setHours(24,0,0,0); remaining = Math.floor((nxt - ist) / 1000); totalSec = 86400; }
      else { var minsSinceMid = ist.getHours() * 60 + ist.getMinutes(); var passed = (minsSinceMid % intervalMin) * 60 + ist.getSeconds(); remaining = totalSec - passed; }
      if (remaining < 0) { remaining = 0; }
      var h = Math.floor(remaining / 3600); var m = Math.floor((remaining % 3600) / 60); var s = remaining % 60;
      document.getElementById('countdown').textContent = h > 0 ? pad(h) + ":" + pad(m) + ":" + pad(s) : pad(m) + ":" + pad(s);
      var nextDate = new Date(ist.getTime() + remaining * 1000);
      document.getElementById('next-time').textContent = "Next: " + pad(nextDate.getHours()) + ":" + pad(nextDate.getMinutes()) + " IST";
      document.getElementById('live-clock').textContent = pad(ist.getHours()) + ":" + pad(ist.getMinutes()) + ":" + pad(ist.getSeconds()) + " IST";
      document.getElementById('progress').style.width = ((totalSec - remaining) / totalSec * 100) + "%";
      var day = ist.getDay(); var mins = ist.getHours() * 60 + ist.getMinutes(); var minsExt = mins < 200 ? mins + 1440 : mins;
      var sessions = [{n:"Sydney", s:"SYD", st:330, en:870}, {n:"Tokyo / Asia", s:"ASIA", st:390, en:930}, {n:"London", s:"LON", st:810, en:1350}, {n:"New York", s:"NY", st:1110, en:1650}];
      var closed = (day === 0) || (day === 6 && mins > 150) || (day === 1 && mins < 330);
      var active = [];
      if (!closed) { sessions.forEach(function(x) { var cur = mins; if (x.n === "New York" && mins < 200) { cur = minsExt; } if (cur >= x.st && cur < x.en) { active.push(x); } }); }
      var pills = "";
      sessions.forEach(function(x) { var on = false; active.forEach(function(a) { if (a.n === x.n) { on = true; } }); pills += '<div style="flex:1; text-align:center; padding:5px 0; border-radius:6px; background:' + (on ? "#22c55e" : "#2a2e3d") + '; color:' + (on ? "#000" : "#aaa") + '; font-size:10px; font-weight:900;">' + (on ? "● " : "○ ") + x.s + '</div>'; });
      document.getElementById('session-pills').innerHTML = pills;
      var main = document.getElementById('session-main');
      if (closed) { main.textContent = "MARKET BAND HAI - Monday 05:30 AM par khulega"; main.style.color = "#ef4444"; }
      else if (active.length >= 2) { var names = ""; active.forEach(function(a, i) { names += a.n + (i < active.length - 1 ? " + " : ""); }); main.textContent = "LIVE: " + names + " OVERLAP - Sabse Zyada Movement"; main.style.color = "#22c55e"; }
      else if (active.length === 1) { main.textContent = "LIVE: " + active[0].n + " SESSION CHAL RAHA HAI"; main.style.color = "#22c55e"; }
      else { main.textContent = "SESSION GAP - Halki Movement"; main.style.color = "#facc15"; }
    }
    updateAll(); setInterval(updateAll, 1000);
    </script>
    """
    timer_html = timer_template.replace("PAIR_NAME_PH", pair_name).replace("TF_LABEL_PH", tf_label).replace("INTERVAL_MIN_PH", str(interval_min))
    components.html(timer_html, height=135)
    st.markdown('<div class="viewbar"><a class="view-btn" href="' + make_link(symbol, interval, "1") + '">FULL VIEW</a></div>', unsafe_allow_html=True)
    chart_h = 620
    comp_h = 630
else:
    st.markdown('<div class="viewbar"><a class="view-btn" href="' + make_link(symbol, interval, "0") + '">EXIT FULL VIEW</a></div>', unsafe_allow_html=True)
    chart_h = 760
    comp_h = 770

chart_template = """
<div id="chart_wrap" style="position:relative; width:100%; height:CHART_H_PHpx; border:1px solid rgba(212,175,55,0.55); border-radius:8px; overflow:hidden; background:#ffffff; margin:0; padding:0;">
    <div id="tv_chart" style="width:100%; height:100%;"></div>
    <div id="arrowBtn" title="Drawing kholo / band karo" style="position:absolute; left:0; top:50%; transform:translateY(-50%); z-index:999; width:30px; height:64px; background:linear-gradient(180deg,#ffe27a,#d4af37); color:#000; display:flex; align-items:center; justify-content:center; font-size:18px; font-weight:900; border-radius:0 10px 10px 0; cursor:pointer; box-shadow:2px 0 10px rgba(0,0,0,0.4); user-select:none;">ARROW_PH</div>
</div>
<script type="text/javascript" src="https://s3.tradingview.com/tv.js"></script>
<script type="text/javascript">
var saveKey = "janta_chart_SYMBOL_PH";
var toolsKey = "janta_tools_SYMBOL_PH";
var toolsVisible = localStorage.getItem(toolsKey) === "show";
var btn = document.getElementById('arrowBtn');
btn.textContent = toolsVisible ? "◀" : "▶";
var widget = new 【entity-TradingView¦canonical_name=TradingView】.widget({
  "autosize": true,
  "symbol": "SYMBOL_PH",
  "interval": "INTERVAL_PH",
  "timezone": "Asia/Kolkata",
  "theme": "light",
  "style": "1",
  "locale": "en",
  "toolbar_bg": "#f1f3f6",
  "enable_publishing": false,
  "allow_symbol_change": true,
  "container_id": "tv_chart",
  "hide_side_toolbar": !toolsVisible,
  "hide_top_toolbar": false,
  "hide_legend": false,
  "save_image": true,
  "withdateranges": true,
  "show_popup_button": true,
  "backgroundColor": "#ffffff",
  "gridColor": "rgba(0,0,0,0.06)"
});
widget.onChartReady(function() {
  try { var saved = localStorage.getItem(saveKey); if (saved) { widget.load(JSON.parse(saved)); } } catch(e) {}
  widget.subscribe('onAutoSaveNeeded', function() {
    widget.save(function(data) { try { localStorage.setItem(saveKey, JSON.stringify(data)); } catch(e) {} });
  });
});
btn.addEventListener('click', function() {
  widget.save(function(data) {
    try { localStorage.setItem(saveKey, JSON.stringify(data)); } catch(e) {}
    var next = toolsVisible ? "hide" : "show";
    localStorage.setItem(toolsKey, next);
    location.reload();
  });
});
</script>
"""
chart_html = chart_template.replace("CHART_H_PH", str(chart_h)).replace("SYMBOL_PH", symbol).replace("INTERVAL_PH", interval).replace("ARROW_PH", "▶")
components.html(chart_html, height=comp_h)
