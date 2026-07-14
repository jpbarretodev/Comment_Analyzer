#cd C:\Users\Deyvison\Music\backup_deyvison\codigos\projeto_LP2\Comment_Analyzer
#python -m streamlit run dashboard.py

import streamlit as st
import pandas as pd
from banco.banco_csv import BancoCSV
from collections import Counter

st.set_page_config(
    page_title="Dashboard Comentários",
    layout="wide"
)

banco = BancoCSV()

# -----------------------
# Carregando os CSVs
# -----------------------

whatsapp = banco.carregar("WhatsApp")
whatsapp["app"] = "WhatsApp"

instagram = banco.carregar("Instagram")
instagram["app"] = "Instagram"

spotify = banco.carregar("Spotify")
spotify["app"] = "Spotify"

df = pd.concat(
    [whatsapp, instagram, spotify],
    ignore_index=True
)

# Data
df["dataAvaliacao"] = pd.to_datetime(
    df["dataAvaliacao"],
    format="%d/%m/%Y"
)

# -----------------------
# Sidebar
# -----------------------

st.sidebar.title("Filtros")

apps = ["Todos"] + sorted(df["app"].unique())

app = st.sidebar.selectbox(
    "Aplicativo",
    apps
)

nota = st.sidebar.slider(
    "Faixa de notas",
    1,
    5,
    (1,5)
)

datas = st.sidebar.date_input(
    "Período",
    (
        df["dataAvaliacao"].min(),
        df["dataAvaliacao"].max()
    )
)

# -----------------------
# Aplicando filtros
# -----------------------

dados = df.copy()

if app != "Todos":
    dados = dados[dados["app"] == app]

dados = dados[
    (dados["avaliacao/estrela"] >= nota[0]) &
    (dados["avaliacao/estrela"] <= nota[1])
]

if len(datas) == 2:
    dados = dados[
        (dados["dataAvaliacao"] >= pd.to_datetime(datas[0])) &
        (dados["dataAvaliacao"] <= pd.to_datetime(datas[1]))
    ]

# -----------------------
# Indicadores
# -----------------------

st.title("Dashboard de Comentários")

c1,c2,c3,c4 = st.columns(4)

c1.metric(
    "Total de comentários",
    len(dados)
)

c2.metric(
    "Média das avaliações",
    round(dados["avaliacao/estrela"].mean(),2)
)

c3.metric(
    "Comentários positivos",
    len(dados[dados["avaliacao/estrela"] >= 4])
)

c4.metric(
    "Comentários negativos",
    len(dados[dados["avaliacao/estrela"] <= 2])
)

st.divider()

# -----------------------
# Distribuição das notas
# -----------------------

st.subheader("Distribuição das notas")

notas = (
    dados["avaliacao/estrela"]
    .value_counts()
    .sort_index()
)

st.bar_chart(notas)

# -----------------------
# Média por aplicativo
# -----------------------

st.subheader("Comparação das médias")

medias = (
    df.groupby("app")["avaliacao/estrela"]
    .mean()
)

st.bar_chart(medias)

# -----------------------
# Palavras mais frequentes
# -----------------------

st.subheader("Palavras mais frequentes")

texto = " ".join(
    dados["comentario"].astype(str)
)

palavras = texto.lower().split()

contador = Counter(palavras)

mais = pd.DataFrame(
    contador.most_common(20),
    columns=["Palavra","Frequência"]
)

st.bar_chart(
    mais.set_index("Palavra")
)

# -----------------------
# Comentários
# -----------------------

st.subheader("Comentários")

st.dataframe(
    dados,
    use_container_width=True
)