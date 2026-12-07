import streamlit as st


def metric_card(title: str, value: str, help_text: str = "") -> None:
    with st.container(border=True):
        st.metric(label=title, value=value, help=help_text or None)
