"""Funcoes utilitarias compartilhadas pelo app."""
import json
from pathlib import Path
import joblib
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]   # app/ -> raiz do projeto

@st.cache_resource
def carregar_pipeline(nome="pipeline_final.joblib"):
    """Carrega o pipeline treinado (cache para nao recarregar)."""
    return joblib.load(ROOT / "models" / nome)

@st.cache_data
def carregar_json(nome):
    """Carrega um JSON de models/ ou app/."""
    for pasta in ("models", "app"):
        caminho = ROOT / pasta / nome
        if caminho.exists():
            with open(caminho, encoding="utf-8") as f:
                return json.load(f)
    raise FileNotFoundError(f"{nome} nao encontrado")

def ler_html_mapa(nome):
    """Le um mapa Folium salvo como HTML (reports/figures/)."""
    caminho = ROOT / "reports" / "figures" / nome
    if caminho.exists():
        return caminho.read_text(encoding="utf-8")
    return None
