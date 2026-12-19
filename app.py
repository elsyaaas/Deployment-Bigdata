"""Streamlit wrapper untuk dasbor Analisis US Accidents.

Seluruh pengolahan CSV berjalan di browser (JavaScript di index.html),
jadi file CSV tidak dikirim ke server Streamlit.
"""
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Analisis US Accidents", page_icon="🚧", layout="wide")

st.markdown(
    "<style>.block-container{padding-top:1rem;padding-bottom:0}</style>",
    unsafe_allow_html=True,
)

html = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")
components.html(html, height=2600, scrolling=True)
