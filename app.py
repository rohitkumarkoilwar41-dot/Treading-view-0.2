import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Live Chart",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# LUXURY BLACK-GOLD THEME
st.markdown("""
    <style>
        .stApp {
            background: radial-gradient(circle at top, #1a1d2e 0%, #0b0d12 55%, #000000 100%) !important;
        }
        .block-container {
            padding-top: 0.4rem !important;
            padding-bottom: 0.2rem !important;
            padding-left: 0.5rem !important;
            padding-right: 0.5rem !important;
            max-width: 100% !important;
        }
        header, footer, #MainMenu {visibility: hidden;}

        /* Top Luxury Header */
        .lux-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 10px 12px 8px 12px;
            background: linear-gradient(90deg, rgba(212,175,55,0.18), rgba(255,255,255,0.03) 40%, rgba(212,175,55,0.18));
            border: 1px solid rgba(212, 175, 55, 0.45);
            border-radius: 12px;
            margin-bottom: 10px;
        }
        .lux-logo {
            font-size: 18px;
            font-weight: 900;
            letter-spacing: 1px;
            background: linear-gradient(90deg, #ffe27a, #d4af37, #b48811);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .lux-sub {
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 2px;
            color: #f8fafc;
            margin-left: 6px;
        }
        .live-badge {
            display: flex;
            align-items: center;
            gap: 6px;
            background: #0f1117;
            border: 1px solid rgba(212,175,55,0.5);
            padding: 4px 10px;
            border-radius: 20px;
            color: #ffd700;
            font-size: 11px;
            font-weight: 800;
            letter-spacing: 1px;
        }
        .live-dot {
            width: 8px;
            height: 8px;
            background: #22c55e;
            border-radius: 50%;
            box-shadow: 0 0 0 0 rgba(34,197,94,0.7);
            animation: pulse 1.5s infinite;
        }
        @keyframes pulse {
            0% { box-shadow: 0 0 0 0 rgba(34,197,94,0.6); }
            70% { box-shadow: 0 0 0 8px rgba(34,197,94,0); }
            100% { box-shadow: 0 0 0 0 rgba(34,197,94,0); }
        }

        /* Active Pair Pill */
        .active-pill {
            text-align: center;
            background: linear-gradient(90deg, #d4af37, #ffe27a, #d4af37);
            color: #000;
            font-weight: 900;
            font-size: 12px;
            letter-spacing: 1px;
            padding: 6px 10px;
            border-radius: 20px;
            margin-bottom: 10px;
        }

        /* Mobile par sab ek line me */
        [data-testid="stHorizontalBlock"] {
            flex-direction: row !important;
            flex-wrap: nowrap !important;
            gap: 6px !important;
            align-items: center !important;
        }
        [data-testid="column"] {
            min-width: 0 !important;
            flex: 1 1 0 !important;
            padding: 0px !important;
        }

        /* Premium Buttons */
        div.stButton > button {
            background: linear-gradient(145deg, #1c1f2a, #0f1117) !important;
            color: #f8fafc !important;
            border: 1px solid rgba(212, 175, 55, 0.55) !important;
            border-radius: 10px !important;
            font-weight: 800 !important;
            font-size: 12px !important;
            padding: 6px 2px !important;
            height: 40px !important;
            box-shadow: 0 2px 10px rgba(0,0,0,0.4) !important;
        }
        div.stButton > button:hover, div.stButton > button:focus {
            background: linear-gradient(90deg, #ffd700, #d4af37) !important;
            color: #000000 !important;
            border-color: #ffe27a !important;
        }

        /* Timeframe Box */
        div[data-baseweb="select"] > div {
            background-color: #171a23 !important;
            border: 1px solid rgba(212, 175, 55, 0.55) !important;
            border-radius: 10px !important;
            color: #ffd700 !important;
            font-weight: 800 !important;
            font-size: 12px !important;
            min-height: 40px !important;
        }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
    <div class="lux-header">
        <div><span class="lux-logo">◆ JANTA</span><span class="lux-sub">LIVE CHART</span></div>
        <div class="live-badge"><span class="live-dot"></span> LIVE</div>
    </div>
""", unsafe_allow_html=True)

if "symbol" not in st.session_state:
    st.session_state.symbol = "OANDA:XAUUSD"
if "pair_name" not in st.session_state:
    st.session_state.pair_name = "GOLD • XAUUSD"

# 3 Pair Button + 1 Timeframe, ek hi line me
c1, c2, c3, c4 = st.columns([1, 1, 1, 0.9])

with c1:
    if st.button("GOLD", use_container_width=True):
        st.session_state.symbol = "OANDA:XAUUSD"
        st.session_state.pair_name = "GOLD • XAUUSD"
with c2:
    if st.button("EURUSD", use_container_width=True):
        st.session_state.symbol = "OANDA:EURUSD"
        st.session_state.pair_name = "EURUSD"
with c3:
    if st.button("BTCUSD", use_container_width=True):
        st.session_state.symbol = "BINANCE:BTCUSDT"
        st.session_state.pair_name = "BTCUSD • BTCUSDT"
with c4:
    tf_map = {"15m": "15", "1H": "60", "4H": "240", "1D": "D"}
    selected_tf = st.selectbox("TF", list(tf_map.keys()), index=1, label_visibility="collapsed")
    interval = tf_map[selected_tf]

# Active Pair Show
st.markdown(f"<div class='active-pill'>● {st.session_state.pair_name} &nbsp;|&nbsp; TF: {selected_tf} &nbsp;|&nbsp; Asia/Kolkata</div>", unsafe_allow_html=True)

symbol = st.session_state.symbol

# SAHI TradingView Widget - tv.js se, direct tradingview.com iframe nahi
widget_html = f"""
<div style="width:100%; height:640px; border:1px solid rgba(212,175,55,0.55); border-radius:14px; overflow:hidden; background-color:#131722; box-shadow: 0 0 28px rgba(212,175,55,0.22);">
    <div id="tv_chart" style="width:100%; height:100%;"></div>
</div>
<script type="text/javascript" src="https://s3.tradingview.com/tv.js"></script>
<script type="text/javascript">
new TradingView.widget({{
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
  "save_image": true,
  "withdateranges": true,
  "backgroundColor": "#131722",
  "gridColor": "rgba(255,255,255,0.06)"
}});
</script>
"""

components.html(widget_html, height=660, scrolling=False)
