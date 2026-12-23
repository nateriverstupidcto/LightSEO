import html
import requests
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Keyword Scout", page_icon="🔎", layout="centered")

st.markdown("""<style>
.head{display:flex;gap:12px;align-items:center}
.head h1{margin:0;padding:0;font-size:2rem}
svg{stroke:#FF8A1F;fill:none;stroke-width:2;stroke-linecap:round}
[data-testid="stMetric"]{border-top:3px solid #FF8A1F;background:#1A222E;padding:12px;border-radius:4px}
</style>""", unsafe_allow_html=True)

def icon(path, size=28):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24">{path}</svg>'

SEARCH = '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>'

st.markdown(f'<div class="head">{icon(SEARCH, 36)}<h1>Keyword Scout</h1></div>',
            unsafe_allow_html=True)
st.caption("Type a topic to get long-tail and question keywords.")

QUESTIONS = ["how", "what", "why", "when", "where", "which", "who", "can", "is", "are"]
MODIFIERS = ["best {}", "{} for", "{} vs", "{} near", "{} without", "{} free",
             "{} price", "{} online"]

@st.cache_data(ttl=3600, show_spinner=False)
def suggest(query, country):
