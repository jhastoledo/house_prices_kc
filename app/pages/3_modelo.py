"""Pagina 3 - Desempenho do modelo."""
import streamlit as st
from pathlib import Path
from utils import carregar_json

st.title("🎯 Desempenho do Modelo")
st.caption("XGBoost tunado via Ray Tune + OptunaSearch")

meta = carregar_json("metadados.json")
ROOT = Path(__file__).resolve().parents[2]   # pages/ -> app/ -> raiz
FIG  = ROOT / "reports" / "figures"

col1, col2, col3 = st.columns(3)
col1.metric("R² (log)", f"{meta['r2_log']:.4f}")
col2.metric("MAPE", f"{meta['mape']:.1f}%")
col3.metric("MAE", f"${meta['mae_dolar']:,.0f}")

st.markdown("""
<div class='card'>
<p>O <strong>XGBoost</strong> (otimizado com Ray Tune) alcanca R² 0.911 em log
e MAPE de 11.5% — o melhor desempenho entre os projetos de regressao do
portfolio. O target foi modelado em <strong>log(price)</strong> para normalizar
a forte assimetria do preco.</p>
</div>
""", unsafe_allow_html=True)

st.subheader("Comparacao de modelos")
fig = FIG / "nb03_comparativo.png"
if fig.exists():
    st.image(str(fig), use_container_width=True)
    st.caption("Os ensembles superam os lineares (MAPE ~12% vs ~20%)")

st.subheader("Analise de residuos (em log)")
fig = FIG / "nb04_residuos.png"
if fig.exists():
    st.image(str(fig), use_container_width=True)
    st.caption("Residuos em log homogeneos — a transformacao log estabilizou a "
               "variancia, eliminando o funil tipico de precos imobiliarios")

with st.expander("Hiperparametros (Ray Tune, 50 trials)"):
    st.json(meta.get("hiperparametros", {}))
