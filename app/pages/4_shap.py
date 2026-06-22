"""Pagina 4 - Interpretabilidade SHAP."""
import streamlit as st
from pathlib import Path

st.title("🔍 Interpretabilidade (SHAP)")
st.caption("O que determina o preco — e por que a geografia domina")

ROOT = Path(__file__).resolve().parents[2]   # pages/ -> app/ -> raiz
FIG  = ROOT / "reports" / "figures"

st.markdown("""
<div class='card'>
<p>A analise SHAP revela que a <strong>latitude</strong> e a feature mais
importante (0.234), a frente do tamanho (sqft_living) e da qualidade (grade).
Em Seattle, <em>onde</em> a casa esta importa mais que suas caracteristicas
intrinsecas.</p>
</div>
""", unsafe_allow_html=True)

st.subheader("Importancia por feature")
fig = FIG / "nb05_importancia.png"
if fig.exists():
    st.image(str(fig), use_container_width=True)
    st.caption("A latitude domina — a geografia norte-sul e o fator #1")

st.subheader("Como cada feature move o preco")
fig = FIG / "nb05_beeswarm.png"
if fig.exists():
    st.image(str(fig), use_container_width=True)
    st.caption("Latitude alta (norte) → +preco · waterfront raro mas potente (+35%)")

st.info("Veja o **mapa de SHAP geografico** na pagina Mapas — ele mostra "
        "visualmente a fronteira norte-sul de valor que o modelo aprendeu.")
