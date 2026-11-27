import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="ROHIT VIP PRO | Trading Terminal",
    page_icon="👑",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Luxury Black & Gold Theme CSS
st.markdown("""
    <style>
        .stApp {
            background: radial-gradient(circle at top, #181a20 0%, #0b0c10 100%);
            color: #f3f4f6;
        }
        .block-container {
            padding-top: 0.6rem !important;
            padding-bottom: 0.5rem !important;
            padding-left: 0.6rem !important;
            padding-right: 0.6rem !important;
            max-width: 100% !important;
        }
        header, footer, #MainMenu {visibility: hidden;}
        
        /* Luxury Header Box */
        .luxury-header {
            background: linear-gradient(90deg, #14161d 0%, #1f232e 50%, #14161d 100%);
            border: 1px solid rgba(212, 175, 55, 0.45);
            border-radius: 12px;
            padding: 10px 14px;
            margin-bottom: 8px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.6);
        }
        .luxury-title {
            font-size: 16px;
            font-weight: 800;
            letter-spacing: 0.8px;
            background: linear-gradient(90deg, #ffd700, #f59e0b, #fff3b0);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .luxury-badge {
            background: rgba(212, 175, 55, 0.15);
            border: 1px solid #d4af37;
            color: #ffd700;
            font-size: 11px;
            font-weight: 700;
            padding: 3px 8px;
            border-radius: 20px;
        }

        /* Luxury Gold Buttons */
        div.stButton > button {
            background: linear-gradient(145deg, #1b1e26, #12141a) !important;
            color: #f8fafc !important;
            border: 1px solid rgba(212, 175, 55, 0.4) !important;
            border-radius: 10px !important;
            font-weight: 700 !important;
            font-size: 13px !important;
            padding: 8px 4px !important;
            box-shadow: 0 3px 10px rgba(0,0,0,0.4) !important;
            transition: all 0.2s ease !important;
        }
        div.stButton > button:hover, div.stButton > button:focus {
            background: linear-gradient(90deg, #d4af37, #b48811) !important;
            color: #0b0c10 !important;
            border-color: #ffd700 !important;
            box-shadow: 0 0 15px rgba(212, 175, 55, 0.5) !important;
        }
        
        /* Selectbox Styling */
        div[data-baseweb="select"] > div {
            background-color: #161922 !important;
            border: 1px solid rgba(212, 175, 55, 0.4) !important;
            border-radius: 10px !important;
            color: #ffd700 !important;
            font-weight: 600 !important;
        }
    </style>
""", unsafe_allow_html=True)

# Session State Defaults
if "symbol" not in st.session_state:
    st.session_state.symbol = "OANDA:XAUUSD"
if "interval" not in st.session_state:
    st.session_state.interval = "60"

# 1. Luxury Top Banner
st.markdown(f"""
    <div class="luxury-header">
        <div class="luxury-title">👑 ROHIT VIP TERMINAL</div>
        <div class="luxury-badge">LIVE • {st.session_state.symbol.split(':')[-1]}</div>
    </div>
""", unsafe_allow_html=True)

# 2. Live Running Ticker Tape (चलती हुई लाइव रेट पट्टी)
ticker_html = """
<div class="tradingview-widget-container" style="margin-bottom: 6px;">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://tradingview.com" async>
  {
    "symbols": [
      {"proName": "OANDA:XAUUSD", "title": "GOLD"},
      {"proName": "OANDA:EURUSD", "title": "EUR/USD"},
      {"proName": "BINANCE:BTCUSDT", "title": "BITCOIN"},
      {"proName": "OANDA:GBPUSD", "title": "GBP/USD"},
      {"proName": "TVC:DXY", "title": "DXY"}
    ],
    "showSymbolLogo": true,
    "isTransparent": true,
    "displayMode": "adaptive",
    "colorTheme": "dark",
    "locale": "en"
  }
  </script>
</div>
"""
components.html(ticker_html, height=48)

# 3. Pair & Timeframe Control Bar (सजे हुए बटन और टाइमफ्रेम)
c1, c2, c3, c4 = st.columns([1.2, 1.1, 1.1, 1.2])

with c1:
    if st.button("🟡 GOLD", use_container_width=True):
        st.session_state.symbol = "OANDA:XAUUSD"
        st.rerun()
with c2:
    if st.button("💶 EURUSD", use_container_width=True):
        st.session_state.symbol = "OANDA:EURUSD"
        st.rerun()
with c3:
    if st.button("₿ BTCUSD", use_container_width=True):
        st.session_state.symbol = "BINANCE:BTCUSDT"
        st.rerun()
with c4:
    tf_map = {"15m": "15", "1H": "60", "4H": "240", "1D": "D"}
    selected_tf = st.selectbox(
        "TF",
        options=list(tf_map.keys()),
        index=1,
        label_visibility="collapsed"
    )
    st.session_state.interval = tf_map[selected_tf]

# 4. Main TradingView Advanced Real-Time Chart (100% Working Embed)
chart_html = f"""
<div class="tradingview-widget-container" style="height: 620px; width: 100%; border: 1px solid rgba(212, 175, 55, 0.35); border-radius: 12px; overflow: hidden; box-shadow: 0 8px 25px rgba(0,0,0,0.7);">
  <div class="tradingview-widget-container__widget" style="height: 100%; width: 100%;"></div>
  <script type="text/javascript" src="https://tradingview.com" async>
  {{
    "autosize": true,
    "symbol": "{st.session_state.symbol}",
    "interval": "{st.session_state.interval}",
    "timezone": "Asia/Kolkata",
    "theme": "dark",
    "style": "1",
    "locale": "en",
    "backgroundColor": "#0f1117",
    "gridColor": "rgba(212, 175, 55, 0.06)",
    "allow_symbol_change": true,
    "hide_side_toolbar": false,
    "details": false,
    "hotlist": false,
    "calendar": false,
    "support_host": "https://tradingview.com"
  }}
  </script>
</div>
"""
components.html(chart_html, height=630)
