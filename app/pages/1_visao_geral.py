"""Pagina 1 - Visao Geral."""
import streamlit as st
from style import CORES

st.title("🏠 Predicao de Precos de Imoveis em King County")
st.caption("Regressao · 21.613 casas · Seattle 2014-2015 · XGBoost + Ray Tune + mapas")

st.markdown("""
<div class='card'>
<p>Este projeto preve o <strong>preco de venda</strong> de casas em King County
(regiao de Seattle) a partir de caracteristicas de tamanho, qualidade e
localizacao. Combina <strong>analise geografica</strong> (GeoPandas + Folium),
<strong>Ray Tune</strong> para otimizacao e <strong>transformacao log</strong>
do target.</p>
</div>
""", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Casas", "21.613")
col2.metric("R² (log)", "0.911")
col3.metric("Erro medio (MAPE)", "11.5%")
col4.metric("MAE", "$64k")

st.subheader("O achado principal")
st.markdown("""
<div class='card' style='border-left-color:#58a6ff'>
<p><strong>A geografia domina o preco.</strong> A latitude e a feature mais
importante (SHAP 0.234), a frente do tamanho e da qualidade. Seattle tem uma
fronteira norte-sul nitida: o norte (Bellevue, Medina, eixo do Lake Washington)
agrega valor; o sul (Kent, Auburn, Federal Way) o reduz.</p>
</div>
""", unsafe_allow_html=True)

col_a, col_b = st.columns(2)
with col_a:
    st.markdown("""
    **Tres diferenciais tecnicos**
    1. **GeoPandas + Folium** — mapas estaticos e interativos
    2. **Ray Tune + OptunaSearch** — tuning distribuido
    3. **Transformacao log** — normaliza o preco (skew 4.02 → 0.43)
    """)
with col_b:
    st.markdown("""
    **O curinga: waterfront**
    - Casas a beira d'agua: 3.1x mais caras
    - Mas so 163 casos (0.75%)
    - Importancia media baixa, efeito enorme quando presente (+35%)
    - Importancia media ≠ impacto pontual
    """)

st.info("Explore: **Mapas** (geografia de Seattle), **Modelo** (desempenho), "
        "**Interpretabilidade** (SHAP) e **Estimador** (clique no mapa para "
        "estimar uma casa).")
