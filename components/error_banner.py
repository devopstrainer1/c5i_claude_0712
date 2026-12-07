import streamlit as st


def error_banner(message: str) -> None:
    st.error(message, icon=None)
