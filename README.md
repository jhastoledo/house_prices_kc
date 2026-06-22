# 🏠 Predição de Preços de Imóveis em King County (Seattle)

[![Python](https://img.shields.io/badge/Python-3.11-3776ab?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Pipeline-f7931e?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org)
[![XGBoost](https://img.shields.io/badge/XGBoost-Regressor-189fdd?style=for-the-badge)](https://xgboost.readthedocs.io)
[![Ray Tune](https://img.shields.io/badge/Ray%20Tune-Tuning-028cf0?style=for-the-badge)](https://docs.ray.io/en/latest/tune/index.html)
[![GeoPandas](https://img.shields.io/badge/GeoPandas-Mapas-139c5a?style=for-the-badge)](https://geopandas.org)
[![Folium](https://img.shields.io/badge/Folium-Interativo-77b829?style=for-the-badge)](https://python-visualization.github.io/folium/)
[![SHAP](https://img.shields.io/badge/SHAP-TreeExplainer-00b894?style=for-the-badge)](https://shap.readthedocs.io)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-ff4b4b?style=for-the-badge&logo=streamlit&logoColor=white)](https://housepriceskc-4dp6hcnpzqvubocewirhfh.streamlit.app/estimador)
[![License](https://img.shields.io/badge/License-MIT-8b949e?style=for-the-badge)](LICENSE)

> Pipeline completa de **regressão** para prever o preço de venda de imóveis
> em King County (região de Seattle). Combina **análise geográfica rica**
> (GeoPandas + Folium), **Ray Tune** para otimização e **transformação log**
> do target. `Pipeline` sklearn + XGBoost + SHAP + mapas.

🔗 **[Acessar App no Streamlit Cloud](https://housepriceskc-4dp6hcnpzqvubocewirhfh.streamlit.app/estimador)**

---

## 📋 Sumário

- [Contexto](#contexto)
- [Diferenciais Técnicos](#diferenciais-técnicos)
- [Resultados](#resultados)
- [O Achado Principal](#o-achado-principal)
- [Visualizações](#visualizações)
- [Pipeline](#pipeline)
- [Estrutura do Repositório](#estrutura-do-repositório)
- [Como Executar](#como-executar)
- [Principais Insights](#principais-insights)
- [Tecnologias](#tecnologias)
- [Autor](#autor)

---

## Contexto

Dataset clássico de imóveis de King County, que abrange Seattle e arredores,
com vendas registradas entre maio de 2014 e maio de 2015.

| Dado | Valor |
|---|---|
| Fonte | King County House Sales (Kaggle) |
| Casas | 21.613 |
| Período | maio/2014 – maio/2015 |
| Target | `price` (preço de venda) |
| Features | tamanho, qualidade, localização, características temporais |
| Tipo | Regressão |

---

## Diferenciais Técnicos

Este projeto introduz três técnicas que o distinguem:

| Técnica | O que é | Onde |
|---|---|---|
| **GeoPandas + Folium** | Mapas estáticos (com basemap real) e interativos | NB01, NB05 |
| **Ray Tune + OptunaSearch** | Tuning distribuído (substitui Optuna puro) | NB04 |
| **Transformação log** | Normaliza o target assimétrico (skew 4.02 → 0.43) | NB02 |

> A **transformação log** não é cosmética: a análise de resíduos comprovou que
> ela estabilizou a variância (homocedasticidade), eliminando o "funil" típico
> de preços imobiliários.

---

## Resultados

### Comparação de modelos (5-fold CV)

| Modelo | R² (log) | MAPE | RMSE |
|---|---|---|---|
| **XGBoost** (Ray Tune) | **0.911** | **11.5%** | `$118k` |
| LightGBM | 0.900 | 12.1% | `$121k` |
| RandomForest | 0.884 | 12.8% | `$135k` |
| LinearRegression | 0.769 | 19.9% | `$188k` |
| DummyRegressor (baseline) | ~0 | 43.8% | `$369k` |

> O salto dos lineares (0.77) para os ensembles (0.91) — **+13 pontos de R²**.
> O log já elevou os lineares; os ensembles capturam as interações geográficas.

### Modelo final (teste intocado)

**XGBoost (Ray Tune + OptunaSearch):** R² **0.911** (log) · MAPE **11.5%** · MAE **$64.191**

> Erro médio de 11.5% — o melhor desempenho entre os projetos de regressão do
> portfólio. Sem overfitting (teste ≤ CV).

---

## O Achado Principal

A **geografia domina o preço** em Seattle:

| Feature | Importância SHAP |
|---|---|
| `lat` (latitude) | 0.234 |
| `sqft_living` (tamanho) | 0.134 |
| `grade` (qualidade) | 0.100 |
| `long` (longitude) | 0.043 |

> A **latitude** é a feature mais importante, à frente do tamanho e da qualidade.
> O mapa de SHAP geográfico revela uma **fronteira norte-sul** nítida: o norte
> (Seattle, Bellevue, eixo do Lake Washington) agrega valor; o sul (Kent, Auburn,
> Federal Way) o reduz.

### O curinga: waterfront

Casas à beira d'água são **3.1x mais caras** (mediana `$1.4M` vs `$450k`), mas
representam só 163 casos (0.75%). Sua importância SHAP *média* é baixa, mas o
beeswarm mostra que, **quando presente, o efeito é enorme** (~+35% no preço) —
um exemplo de como importância média e impacto pontual diferem.

---

## Visualizações

### A transformação log do target
> skew 4.02 → 0.43: de cauda longa para quase normal

![Log target](reports/figures/nb01_log_target.png)

---

### Preços sobre o mapa de Seattle (GeoPandas + contextily)
> Caro no eixo do Lake Washington (Bellevue, Medina); barato no sul

![Mapa basemap](reports/figures/nb01_geopandas_basemap.png)

---

### Testes estatísticos
> Waterfront 3.1x mais caro · grade com efeito forte (η²=0.45)

![Testes](reports/figures/nb01_testes.png)

---

### Comparação de modelos
> Os ensembles superam os lineares (MAPE ~12% vs ~20%)

![Comparação](reports/figures/nb03_comparativo.png)

---

### Análise de resíduos (em log)
> Resíduos homogêneos — o log estabilizou a variância

![Resíduos](reports/figures/nb04_residuos.png)

---

### Importância das features (SHAP)
> A latitude (geografia) domina

![SHAP](reports/figures/nb05_importancia.png)

---

## Pipeline

```
NB01 → NB02 → NB03 → NB04 → NB05 → NB06
 EDA   Feat.  Base  Ray Tune SHAP   Rel.
+Mapas  +log  line  +Optuna +Mapa
```

| Notebook | Descrição | Entregável |
|---|---|---|
| `01_eda.ipynb` | EDA + 5 mapas · testes · outliers/VIF/normalidade | figuras + mapas |
| `02_feature_engineering.ipynb` | log do target · features · resolve VIF · split | splits + prep |
| `03_modelagem_baseline.ipynb` | 9 modelos (R² log + MAPE em $) | comparativo |
| `04_tuning.ipynb` | Ray Tune + OptunaSearch · resíduos | pipeline final |
| `05_interpretabilidade.ipynb` | SHAP · mapa de SHAP geográfico | figuras + mapa |
| `06_relatorio_final.ipynb` | Integridade · relatório HTML | HTML |

---

## Estrutura do Repositório

```
house_prices_kc/
├── app/
│   ├── main.py
│   ├── utils.py
│   ├── style.py
│   └── pages/
├── configs/
│   └── config.yaml
├── data/
│   ├── raw/                        # kc_house_data.csv
│   └── processed/                  # splits em parquet
├── models/
│   ├── pipeline_final.joblib       # XGBoost tunado
│   └── metadados.json
├── notebooks/                      # 6 notebooks
├── reports/
│   ├── figures/                    # PNGs + mapas .html
│   └── relatorio_final.html
├── src/
│   ├── config.py
│   ├── viz_config.py
│   ├── report.py
│   └── __init__.py
├── requirements.txt
├── setup.py
└── README.md
```

---

## Como Executar

### 1. Clonar

```bash
git clone https://github.com/jhastoledo/house_prices_kc.git
cd house_prices_kc
```

### 2. Ambiente

```bash
conda create -n singularity python=3.11
conda activate singularity
# GeoPandas via conda-forge (resolve dependências geoespaciais)
conda install -c conda-forge geopandas folium mapclassify contextily
pip install -r requirements.txt
pip install -e .
```

### 3. Dados

Colocar `kc_house_data.csv` em `data/raw/`.

### 4. Notebooks

```bash
jupyter lab
```

### 5. App (com mapas interativos)

```bash
streamlit run app/main.py
```

---

## Principais Insights

### A latitude é o rei do preço
A análise SHAP coloca a `lat` como a feature mais importante (0.234), à frente
do tamanho e da qualidade. Seattle tem um gradiente de preço norte-sul nítido:
o norte (perto do Lake Washington e dos polos de tecnologia) é caro; o sul é
acessível. O modelo aprendeu essa geografia sozinho.

### O log do target faz diferença mensurável
O preço tinha assimetria 4.02 e kurtose 34.6 (caudas pesadíssimas). A
transformação log derrubou para skew 0.43 e kurtose 0.69, e a análise de
resíduos confirmou o benefício: variância estabilizada, sem o funil de
heterocedasticidade típico de preços imobiliários.

### Importância média ≠ impacto pontual
O `waterfront` ilustra uma sutileza de interpretabilidade: importância SHAP
média baixa (porque raro: 163 casas), mas efeito enorme quando presente (+35%).
Olhar só a importância média esconderia esse padrão — o beeswarm o revela.

### Ray Tune como otimizador distribuído
O tuning usou Ray Tune com OptunaSearch — o Ray orquestra a paralelização, o
Optuna guia a busca. Aprendizado da API de tuning usada em escala industrial,
mantendo a inteligência de busca bayesiana.

### Feature engineering temporal agrega valor
Features derivadas das datas (`house_age`, `sale_month`, `years_since_renovation`)
provaram valor no SHAP — inclusive a sazonalidade da venda (`sale_month`), que
captura que o mercado imobiliário tem épocas mais aquecidas.

---

## Tecnologias

**Linguagem**

![Python](https://img.shields.io/badge/Python-3.11-3776ab?style=for-the-badge&logo=python&logoColor=white)

**Dados e Análise**

![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?style=for-the-badge&logo=scipy&logoColor=white)
![statsmodels](https://img.shields.io/badge/statsmodels-VIF-4051b5?style=for-the-badge)

**Machine Learning**

![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-189FDD?style=for-the-badge)
![Ray Tune](https://img.shields.io/badge/Ray%20Tune-028CF0?style=for-the-badge)
![SHAP](https://img.shields.io/badge/SHAP-00b894?style=for-the-badge)

**Visualização e Mapas**

![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=python&logoColor=white)
![Seaborn](https://img.shields.io/badge/Seaborn-4C72B0?style=for-the-badge&logo=python&logoColor=white)
![GeoPandas](https://img.shields.io/badge/GeoPandas-139C5A?style=for-the-badge)
![Folium](https://img.shields.io/badge/Folium-77B829?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

**Ambiente**

![Conda](https://img.shields.io/badge/Conda-44A833?style=for-the-badge&logo=anaconda&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)

---

## Autor

<div align="center">

### Jhonnes Toledo

**Físico | Data Science practitioner**

Background em física, estatística e machine learning. Experiência em Python,
análise exploratória, modelagem preditiva, visualização geográfica e deploy
de aplicações.

<br>

[![LinkedIn](https://img.shields.io/badge/-LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/jhostoledo)
[![GitHub](https://img.shields.io/badge/-GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/jhastoledo)
[![Outlook](https://img.shields.io/badge/-Outlook-0078D4?style=for-the-badge&logo=microsoft-outlook&logoColor=white)](mailto:jas_toledo@hotmail.com)

</div>

---

<div align="center">
  <i>21.613 casas · Seattle 2014-2015 · XGBoost + Ray Tune · R² 0.91 ·
  GeoPandas + Folium · SHAP revela: em Seattle, a latitude é o rei do preço</i>
</div>
