import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Live Chart",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# क्लीन लक्ज़री ब्लैक-गोल्ड थीम और मोबाइल पर एक ही लाइन में बटन रखने की CSS
st.markdown("""
    <style>
        .stApp {
            background-color: #0b0d12;
        }
        .block-container {
            padding-top: 0.5rem !important;
            padding-bottom: 0.2rem !important;
            padding-left: 0.5rem !important;
            padding-right: 0.5rem !important;
            max-width: 100% !important;
        }
        header, footer, #MainMenu {visibility: hidden;}

        /* मोबाइल पर सभी बटनों को एक ही लाइन (Row) में रखने के लिए */
        [data-testid="stHorizontalBlock"] {
            flex-direction: row !important;
            flex-wrap: nowrap !important;
            gap: 6px !important;
            align-items: center !important;
        }
        [data-testid="column"] {
            min-width: 0 !important;
            flex: 1 1 0 !important;
        }

        /* गोल्डन बॉर्डर वाले प्रीमियम बटन */
        div.stButton > button {
            background: linear-gradient(145deg, #171a23, #0f1117) !important;
            color: #f8fafc !important;
            border: 1px solid rgba(212, 175, 55, 0.5) !important;
            border-radius: 8px !important;
            font-weight: 700 !important;
            font-size: 12px !important;
            padding: 6px 2px !important;
            height: 38px !important;
        }
        div.stButton > button:hover, div.stButton > button:focus {
            background: linear-gradient(90deg, #d4af37, #b48811) !important;
            color: #000000 !important;
            border-color: #ffd700 !important;
        }

        /* टाइमफ्रेम बॉक्स */
        div[data-baseweb="select"] > div {
            background-color: #171a23 !important;
            border: 1px solid rgba(212, 175, 55, 0.5) !important;
            border-radius: 8px !important;
            color: #ffd700 !important;
            font-weight: 700 !important;
            font-size: 12px !important;
            min-height: 38px !important;
        }
    </style>
""", unsafe_allow_html=True)

if "symbol" not in st.session_state:
    st.session_state.symbol = "OANDA%3AXAUUSD"

# एक ही लाइन में 3 पेयर बटन और 1 टाइमफ्रेम बॉक्स
c1, c2, c3, c4 = st.columns([1, 1, 1, 0.9])

with c1:
    if st.button("GOLD", use_container_width=True):
        st.session_state.symbol = "OANDA%3AXAUUSD"
with c2:
    if st.button("EURUSD", use_container_width=True):
        st.session_state.symbol = "OANDA%3AEURUSD"
with c3:
    if st.button("BTCUSD", use_container_width=True):
        st.session_state.symbol = "BINANCE%3ABTCUSDT"
with c4:
    tf_map = {"15m": "15", "1H": "60", "4H": "240", "1D": "D"}
    selected_tf = st.selectbox("TF", list(tf_map.keys()), index=1, label_visibility="collapsed")
    interval = tf_map[selected_tf]

# सीधा TradingView Iframe (ताकि काला बॉक्स न दिखे और तुरंत चार्ट खुले)
tv_url = (
    f"https://tradingview.com?"
    f"symbol={st.session_state.symbol}"
    f"&interval={interval}"
    f"&hidesidetoolbar=0"
    f"&symboledit=1"
    f"&saveimage=1"
    f"&toolbarbg=131722"
    f"&theme=dark"
    f"&style=1"
    f"&timezone=Asia%2FKolkata"
    f"&withdateranges=1"
    f"&locale=en"
)

iframe_code = f"""
<div style="width: 100%; height: 630px; border: 1px solid rgba(212, 175, 55, 0.45); border-radius: 10px; overflow: hidden; background-color: #131722;">
    <iframe
        src="{tv_url}"
        style="width: 100%; height: 100%; border: none;"
        allowtransparency="true"
        scrolling="no"
        allowfullscreen>
    </iframe>
</div>
"""

components.html(iframe_code, height=640)
