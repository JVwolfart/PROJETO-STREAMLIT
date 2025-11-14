import streamlit as st
import plotly.express as px
from dataset import df
import locale
from utils import format_number
from graficos import grafico_map_estado, grafico_rec_mensal, grafico_mes_estado, grafico_rec_categoria, grafico_rec_vendedores, grafico_vendas_vendedores
from pathlib import Path
import os

rootdir = Path.cwd()
image_path = os.path.join(rootdir, "img", "logo_comercial_pinheira_dark.png")

locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')

st.set_page_config(layout="wide")
st.image(image_path, width=300 )

st.title("Dashboard de vendas 🛒")
st.sidebar.title("Filtro de vendedores")
filtro_vendedor = st.sidebar.multiselect("Vendedores", options=df["Vendedor"].unique())

if filtro_vendedor:
    df = df[df["Vendedor"].isin(filtro_vendedor)]

aba1, aba2, aba3 = st.tabs(["Dataset", "Receita", "Vendedores"])

total_vendas = len(df)
total_valor_venda = df["Preço"].sum()

with aba1:
    st.dataframe(df)

with aba2:
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total valor: ", format_number(total_valor_venda, "R$"))
        st.plotly_chart(grafico_map_estado)
        st.plotly_chart(grafico_mes_estado)
    with col2:
        st.metric("Total de vendas", format_number(total_vendas))
        st.plotly_chart(grafico_rec_mensal)
        st.plotly_chart(grafico_rec_categoria)
with aba3:
    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(grafico_rec_vendedores)
    with col2:
        st.plotly_chart(grafico_vendas_vendedores)