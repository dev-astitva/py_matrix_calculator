from pathlib import Path

import streamlit as st

from functions.interface import workspace

st.set_page_config(page_title="Matrix Calculator", page_icon="🔢", layout="wide")
st.html(Path(__file__).with_name("style.css"))
workspace()
