import streamlit as st

st.markdown("""
<style>
    [data-testid="stSidebar"] {display: none;}
</style>
""", unsafe_allow_html=True)

st.title("Redirecting...")
st.write("Please use our new Home Page.")

st.markdown('<meta http-equiv="refresh" content="0; url=https://your-vercel-app-name.vercel.app/">', unsafe_allow_html=True)
st.link_button("Go to Home Page", "https://your-vercel-app-name.vercel.app/")