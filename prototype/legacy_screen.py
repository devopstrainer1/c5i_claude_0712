# DELIBERATELY BAD PROTOTYPE - used in Lab 8 Task 2. Do not "fix" in place.
import streamlit as st
import requests, os, json, sys, re   # dead imports
import pandas as pd

claims = []          # global state
selected = None      # global state

st.markdown("<h1 style='color:#ff6600;font-size:31px'>Claims</h1>", unsafe_allow_html=True)

def badge1(t):
    st.markdown(f"<span style='background:#00aa00;color:#fff;padding:3px 7px'>{t}</span>", unsafe_allow_html=True)
def badge2(t):
    st.markdown(f"<span style='background:#009900;color:#eee;padding:4px 6px;border-radius:3px'>{t}</span>", unsafe_allow_html=True)
def badge3(t, unused_color=None, unused_size=None):
    st.markdown(f"<b style='color:green'>{t}</b>", unsafe_allow_html=True)

claim_id = st.text_input("")            # no label
r = requests.get("http://localhost:8000/similar?id=" + claim_id)   # no timeout, no error handling
data = r.json()
claims = data["results"]

cols = st.columns([300, 300, 300, 300])   # fixed, breaks when narrow
for i, c in enumerate(claims[:4]):
    with cols[i]:
        st.markdown(f"<div style='color:#333;font-size:13px;background:#eee'>{c['summary']}</div>", unsafe_allow_html=True)
        badge1(c["outcome"])

if st.button("🗑"):                      # icon-only button
    selected = None
    st.write("deleted")
st.markdown("<span style='color:red'>Rejected</span> <span style='color:green'>Approved</span>", unsafe_allow_html=True)
