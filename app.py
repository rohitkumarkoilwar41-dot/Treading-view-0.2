import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Chart", layout="wide", initial_sidebar_state="collapsed")

st.markdown("""
    <style>
        .stApp { background: #ffffff !important; }
        .block-container { padding: 0 !important; max-width: 100% !important; }
        header, footer, #MainMenu { visibility: hidden; }
    </style>
""", unsafe_allow_html=True)

# Photo jaisa Light Theme, Desktop Layout
tv_url = (
    "https://s.tradingview.com/widgetembed/?symbol=OANDA%3AXAUUSD"
    "&interval=240"
    "&hidesidetoolbar=0"
    "&symboledit=1"
    "&saveimage=1"
    "&toolbarbg=f1f3f6"
    "&theme=light"
    "&style=1"
    "&timezone=Asia%2FKolkata"
    "&withdateranges=1"
    "&hidevolume=0"
    "&allow_symbol_change=1"
    "&locale=en"
)

iframe_code = f"""
<div style="width:100%; height:920px; background:#ffffff; overflow:auto;">
    <div style="width:100%; min-width:1100px; height:100%;">
        <iframe
            src="{tv_url}"
            style="width:100%; height:100%; border:none; touch-action: pinch-zoom;"
            scrolling="yes"
            allowfullscreen>
        </iframe>
    </div>
</div>
"""

components.html(iframe_code, height=930, scrolling=True)
