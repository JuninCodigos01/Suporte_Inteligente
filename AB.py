import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Treinamento de Atendimento",
    layout="centered",  # Usa a largura total da área útil do Streamlit
)

with open("Atende Bem.html", "r", encoding="utf-8") as f:
    html_pronto = f.read()

# Aumente o height conforme a altura do seu conteúdo (ex.: 900 ou 1000)
components.html(html_pronto, height=680, scrolling=True)
