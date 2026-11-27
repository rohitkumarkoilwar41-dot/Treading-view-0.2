import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Pro TradingView Chart",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
    <style>
        .block-container {
            padding-top: 0.4rem;
            padding-bottom: 0rem;
            padding-left: 0.4rem;
            padding-right: 0.4rem;
        }
        header {visibility: hidden;}
        footer {visibility: hidden;}
        #MainMenu {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

if "symbol" not in st.session_state:
    st.session_state.symbol = "OANDA:XAUUSD"
if "theme" not in st.session_state:
    st.session_state.theme = "dark"

col1, col2, col3, col4 = st.columns([2, 2, 2, 1.5])

with col1:
    if st.button("🟡 XAUUSD (Gold)", use_container_width=True):
        st.session_state.symbol = "OANDA:XAUUSD"
with col2:
    if st.button("💶 EURUSD", use_container_width=True):
        st.session_state.symbol = "OANDA:EURUSD"
with col3:
    if st.button("₿ BTCUSD", use_container_width=True):
        st.session_state.symbol = "BINANCE:BTCUSDT"
with col4:
    if st.button("🌓 Theme", use_container_width=True):
        st.session_state.theme = "light" if st.session_state.theme == "dark" else "dark"

bg_color = "#1e222d" if st.session_state.theme == "dark" else "#f1f3f6"

tradingview_widget = f"""
<!DOCTYPE html>
<html>
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <style>
    html, body {{
      margin: 0;
      padding: 0;
      width: 100%;
      height: 100%;
      overflow: hidden;
      background-color: {bg_color};
    }}
    #tv_chart_container {{
      width: 100%;
      height: 100vh;
    }}
  </style>
</head>
<body>
  <div id="tv_chart_container"></div>
  <script type="text/javascript" src="https://tradingview.com"></script>
  <script type="text/javascript">
    new TradingView.widget({{
      "autosize": true,
      "symbol": "{st.session_state.symbol}",
      "interval": "60",
      "timezone": "Asia/Kolkata",
      "theme": "{st.session_state.theme}",
      "style": "1",
      "locale": "en",
      "toolbar_bg": "{bg_color}",
      "enable_publishing": false,
      "withdateranges": true,
      "hide_side_toolbar": false,
      "allow_symbol_change": true,
      "save_image": true,
      "container_id": "tv_chart_container"
    }});
  </script>
</body>
</html>
"""

components.html(tradingview_widget, height=680, scrolling=False)
