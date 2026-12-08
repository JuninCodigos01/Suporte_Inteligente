import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Treinamento de Atendimento", layout="wide")

with open("Atende Bem.html", "r", encoding="utf-8") as f:
    html_pronto = f.read()

components.html(html_pronto, height=750, scrolling=True)
