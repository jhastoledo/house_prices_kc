"""Pagina 2 - Mapas Folium interativos."""
import streamlit as st
import streamlit.components.v1 as components
from utils import ler_html_mapa

st.title("🗺️ Mapas Interativos")
st.caption("A geografia dos precos imobiliarios de Seattle")

st.markdown("""
<div class='card'>
<p>Os mapas abaixo exploram como a <strong>localizacao</strong> se relaciona
com o preco. Sao interativos: arraste, de zoom e clique.</p>
</div>
""", unsafe_allow_html=True)

mapa_escolhido = st.selectbox(
    "Escolha o mapa:",
    [
        "Precos por casa",
        "Densidade de casas",
        "SHAP geografico (o que o modelo aprendeu)",
        "Apresentacao do condado",
    ],
)

ARQUIVOS = {
    "Precos por casa":                            "mapa_scatter_precos.html",
    "Densidade de casas":                         "mapa_heatmap_densidade.html",
    "SHAP geografico (o que o modelo aprendeu)":  "mapa_shap_geografico.html",
    "Apresentacao do condado":                    "mapa0_apresentacao.html",
}

DESCRICOES = {
    "Precos por casa": "Verde = barato, vermelho = caro. O eixo do Lake Washington "
        "(Bellevue, Medina, Seattle) concentra os imoveis mais valorizados.",
    "Densidade de casas": "Mancha de calor da concentracao de casas — mostra onde "
        "estao os imoveis, independente do preco.",
    "SHAP geografico (o que o modelo aprendeu)": "O que o modelo aprendeu sobre a "
        "geografia: vermelho = a localizacao agrega valor (norte); azul = tira "
        "valor (sul). A fronteira norte-sul e nitida.",
    "Apresentacao do condado": "King County, suas fronteiras e as principais "
        "cidades de referencia.",
}

st.markdown(f"<div class='card'>{DESCRICOES[mapa_escolhido]}</div>",
            unsafe_allow_html=True)

html = ler_html_mapa(ARQUIVOS[mapa_escolhido])
if html:
    components.html(html, height=600, scrolling=False)
else:
    st.warning(f"Mapa nao encontrado: {ARQUIVOS[mapa_escolhido]}. "
               "Gere os mapas nos notebooks primeiro.")
