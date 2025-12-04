import streamlit as st

st.set_page_config(page_title="Redirecting...", layout="wide")

st.markdown("""
    <style>
        [data-testid="stSidebar"] {display: none;}
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

VERCEL_URL = "https://your-vercel-project-name.vercel.app"

st.title("Redirecting to Home Page...")
st.markdown(f'<meta http-equiv="refresh" content="0; url={VERCEL_URL}">', unsafe_allow_html=True)
st.link_button("Click here if not redirected", VERCEL_URL)