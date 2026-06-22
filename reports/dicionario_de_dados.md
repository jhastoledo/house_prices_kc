# 📖 Dicionário de Dados — House Prices King County

Dataset de vendas de imóveis em King County (região de Seattle, WA), com
transações registradas entre maio de 2014 e maio de 2015.

**Fonte:** King County House Sales (Kaggle)
**Casas:** 21.613
**Target:** `price` (preço de venda) — modelado como `log(price)`

---

## Variáveis Originais

| Coluna | Tipo | Descrição |
|---|---|---|
| `id` | int | Identificador da venda (descartado) |
| `date` | datetime | Data da venda (vira `sale_month`) |
| `price` | float | **Target** — preço de venda em US$ |
| `bedrooms` | int | Número de quartos |
| `bathrooms` | float | Número de banheiros (frações = lavabos) |
| `sqft_living` | int | Área construída (pés²) |
| `sqft_lot` | int | Área do terreno (pés²) |
| `floors` | float | Número de andares |
| `waterfront` | int | 1 se à beira d'água, 0 caso contrário |
| `view` | int | Qualidade da vista (0–4) |
| `condition` | int | Condição do imóvel (1–5) |
| `grade` | int | Qualidade da construção/design (1–13) |
| `sqft_above` | int | Área acima do solo (descartado — VIF) |
| `sqft_basement` | int | Área do porão (vira `has_basement`) |
| `yr_built` | int | Ano de construção (vira `house_age`) |
| `yr_renovated` | int | Ano da reforma (0 = nunca) |
| `zipcode` | int | CEP (descartado — lat/long cobre a geografia) |
| `lat` | float | Latitude |
| `long` | float | Longitude |
| `sqft_living15` | int | Área construída média das 15 casas vizinhas |
| `sqft_lot15` | int | Área de terreno média das 15 casas vizinhas |

---

## Transformação do Target

O preço é fortemente assimétrico, então o modelo usa **`log(price)`**:

| Métrica | price | log(price) |
|---|---|---|
| Assimetria (skew) | 4.02 | 0.43 |
| Kurtose | 34.6 | 0.69 |

> O modelo treina e prevê em escala log; a avaliação reverte com `expm1` para
> mostrar valores em dólares. A análise de resíduos confirmou que o log
> estabilizou a variância (homocedasticidade), eliminando o "funil" típico.

---

## Correção de Outlier

| Caso | Problema | Tratamento |
|---|---|---|
| Casa com 33 quartos | Apenas 1.620 sqft (impossível) | Corrigido para 3 (erro de digitação) |

> Casas com 10-11 quartos (3.000-4.590 sqft) são plausíveis e foram mantidas;
> apenas a de 33 quartos era erro evidente.

---

## Features Derivadas (NB02)

| Feature | Fórmula | Motivo |
|---|---|---|
| `house_age` | 2015 − yr_built | Idade da casa |
| `was_renovated` | yr_renovated > 0 | Binária: reformada (4.2%) |
| `has_basement` | sqft_basement > 0 | Binária: tem porão (39.3%) · resolve VIF |
| `sale_month` | mês de `date` | Sazonalidade da venda |
| `years_since_renovation` | anos desde reforma (ou idade) | Quão atualizada a casa está |

---

## Multicolinearidade (VIF)

O VIF revelou multicolinearidade **perfeita** no trio de áreas:

| Feature | VIF | Decisão |
|---|---|---|
| `sqft_living` | ∞ | **Mantida** (a soma) |
| `sqft_above` | ∞ | Descartada |
| `sqft_basement` | ∞ | Descartada (vira `has_basement`) |

> `sqft_living = sqft_above + sqft_basement` (relação exata → VIF infinito).
> Mantendo só `sqft_living` + `has_basement`, a redundância é eliminada. Todas
> as outras features têm VIF < 4 (saudável).

---

## Features Finais do Modelo (18)

| Tipo | Features |
|---|---|
| Numéricas (15) | sqft_living, sqft_living15, sqft_lot, sqft_lot15, bedrooms, bathrooms, floors, grade, view, condition, lat, long, house_age, years_since_renovation, sale_month |
| Binárias (3) | waterfront, was_renovated, has_basement |

> Preprocessor: `StandardScaler` nas numéricas, `passthrough` nas binárias
> (já 0/1). Sem imputação (zero nulos). `set_output('pandas')`.

---

## Análise Estatística (NB01)

### Correlação com log(price) (Spearman)

| Feature | ρ |
|---|---|
| `grade` | 0.66 |
| `sqft_living` | 0.64 |
| `sqft_living15` | 0.57 |
| `lat` | 0.46 |

### Testes de hipótese

| Teste | Resultado |
|---|---|
| Waterfront (Mann-Whitney) | 3.1x mais caro (`$1.4M` vs `$450k`), p=3e-64 |
| Grade (Kruskal-Wallis) | η²=0.448 (efeito forte) |
| View (Kruskal-Wallis) | efeito ordinal significativo |

---

## Modelo Final (NB04)

| Métrica | Valor |
|---|---|
| Modelo | XGBoost (Ray Tune + OptunaSearch) |
| R² (log) | 0.911 |
| MAPE | 11.5% |
| MAE | `$64.191` |
| RMSE | `$118.264` |

**Hiperparâmetros:** n_estimators=711, max_depth=7, learning_rate=0.019,
subsample=0.97, colsample_bytree=0.65.

---

## Interpretabilidade (NB05)

### Importância SHAP (escala log)

| Feature | Importância |
|---|---|
| `lat` | 0.234 |
| `sqft_living` | 0.134 |
| `grade` | 0.100 |
| `long` | 0.043 |

> A geografia (lat + long) supera tamanho e qualidade. Fronteira norte-sul
> nítida: norte caro, sul barato.

---

## Mapas Interativos (Folium)

| Arquivo | Conteúdo |
|---|---|
| `mapa0_apresentacao.html` | King County + cidades |
| `mapa_scatter_precos.html` | Preço por casa |
| `mapa_heatmap_densidade.html` | Densidade de casas |
| `mapa_shap_geografico.html` | Contribuição SHAP da localização |

> Além dos mapas estáticos GeoPandas (`nb01_geopandas_precos.png`,
> `nb01_geopandas_basemap.png`) com basemap real de Seattle.
