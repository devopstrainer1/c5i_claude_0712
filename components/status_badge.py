import streamlit as st
from ._tokens import TOKENS

_KINDS = {"success": "success", "warning": "warning", "danger": "danger"}


def status_badge(label: str, kind: str = "neutral") -> None:
    c = TOKENS["color"]
    bg = c.get(_KINDS.get(kind, ""), c["text_muted"])
    st.markdown(
        f'<span style="background:{bg};color:{c["primary_text"]};'
        f'padding:{TOKENS["space"]["xs"]} {TOKENS["space"]["sm"]};'
        f'border-radius:{TOKENS["radius"]["md"]};font-size:{TOKENS["font_size"]["small"]}">'
        f"{label}</span>",
        unsafe_allow_html=True,
    )
