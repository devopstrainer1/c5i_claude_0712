import streamlit as st


def loading(label: str):
    return st.spinner(label)
