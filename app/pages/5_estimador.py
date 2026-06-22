"""Pagina 5 - Estimador com clique no mapa."""
import streamlit as st
import pandas as pd
import numpy as np
import folium
from streamlit_folium import st_folium
from utils import carregar_pipeline, carregar_json
from style import CORES

st.title("📍 Estimador de Preco")
st.caption("Clique no mapa para escolher a localizacao e estime o valor")

pipeline = carregar_pipeline()
opcoes = carregar_json("opcoes.json")
R = opcoes["ranges"]
M = opcoes["medianas"]

# ── Estado inicial (centro de Seattle) ──────────────────────────
if "lat" not in st.session_state:
    st.session_state.lat = 47.56
    st.session_state.lon = -122.23

col_mapa, col_form = st.columns([1.2, 1])

with col_mapa:
    st.markdown("**1. Clique no mapa para escolher o local**")
    m = folium.Map(location=[47.56, -122.23], zoom_start=10,
                   tiles="CartoDB dark_matter")
    folium.Marker(
        [st.session_state.lat, st.session_state.lon],
        tooltip="Local escolhido",
        icon=folium.Icon(color="orange"),
    ).add_to(m)
    m.fit_bounds([[47.15, -122.55], [47.80, -121.30]])

    saida = st_folium(m, height=400, width=None, key="mapa_click")
    if saida and saida.get("last_clicked"):
        st.session_state.lat = saida["last_clicked"]["lat"]
        st.session_state.lon = saida["last_clicked"]["lng"]

    st.caption(f"📍 Lat: {st.session_state.lat:.3f} · "
               f"Lon: {st.session_state.lon:.3f}")

with col_form:
    st.markdown("**2. Caracteristicas da casa**")

    sqft_living = st.slider("Area construida (sqft)",
        int(R["sqft_living"][0]), int(R["sqft_living"][1]),
        int(M["sqft_living"]), step=50)
    grade = st.slider("Grade (qualidade da construcao)",
        int(R["grade"][0]), int(R["grade"][1]), int(M["grade"]))
    bedrooms = st.slider("Quartos",
        int(R["bedrooms"][0]), int(R["bedrooms"][1]), int(M["bedrooms"]))
    bathrooms = st.slider("Banheiros",
        float(R["bathrooms"][0]), float(R["bathrooms"][1]),
        float(M["bathrooms"]), step=0.25)
    condition = st.slider("Condicao (1-5)",
        int(R["condition"][0]), int(R["condition"][1]), int(M["condition"]))
    view = st.slider("Vista (0-4)",
        int(R["view"][0]), int(R["view"][1]), int(M["view"]))
    waterfront = st.checkbox("A beira d'agua (waterfront)")

    with st.expander("Caracteristicas avancadas"):
        sqft_lot = st.slider("Area do terreno (sqft)",
            int(R["sqft_lot"][0]), int(R["sqft_lot"][1]),
            int(M["sqft_lot"]), step=100)
        floors = st.slider("Andares",
            float(R["floors"][0]), float(R["floors"][1]),
            float(M["floors"]), step=0.5)
        house_age = st.slider("Idade da casa (anos)",
            int(R["house_age"][0]), int(R["house_age"][1]), int(M["house_age"]))
        has_basement = st.checkbox("Tem porao")

# ── Estimar ─────────────────────────────────────────────────────
st.subheader("3. Estimativa")
if st.button("Estimar preco da casa", type="primary"):
    registro = pd.DataFrame([{
        "sqft_living": sqft_living,
        "sqft_living15": M["sqft_living15"],
        "sqft_lot": sqft_lot,
        "sqft_lot15": M["sqft_lot15"],
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "floors": floors,
        "grade": grade,
        "view": view,
        "condition": condition,
        "lat": st.session_state.lat,
        "long": st.session_state.lon,
        "house_age": house_age,
        "years_since_renovation": M["years_since_renovation"],
        "sale_month": M["sale_month"],
        "waterfront": int(waterfront),
        "was_renovated": 0,
        "has_basement": int(has_basement),
    }])
    # Modelo preve em log → reverter com expm1
    pred_log = pipeline.predict(registro)[0]
    pred = np.expm1(pred_log)

    if pred < 350000:
        faixa, cor = "Acessivel", CORES["verde"]
    elif pred < 600000:
        faixa, cor = "Medio", CORES["azul"]
    elif pred < 1000000:
        faixa, cor = "Alto", CORES["laranja"]
    else:
        faixa, cor = "Premium", CORES["vermelho"]

    st.markdown(f"""
    <div class='card' style='border-left-color:{cor};text-align:center'>
    <p style='color:{CORES["texto2"]};margin:0'>Preco estimado</p>
    <p style='font-size:2.5em;font-weight:700;color:{cor};margin:0.2rem 0'>
    ${pred:,.0f}</p>
    <p style='color:{cor};font-size:1.1em;margin:0'>Faixa: {faixa}</p>
    </div>
    """, unsafe_allow_html=True)

    st.caption("Referencia: mediana do dataset = $450k · "
               "media $540k · max $7.7M")
    if waterfront:
        st.success("🌊 Casas a beira d'agua tem um premio significativo no preco "
                   "(ate +35%, segundo o modelo).")
