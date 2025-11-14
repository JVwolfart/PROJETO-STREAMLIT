import streamlit as st
from dataset import df
from utils import convert_csv, mensagem_sucesso, convert_excel

st.title("Dataset de Vendas")
with st.expander("Colunas"):
    colunas = st.multiselect("Selecione as colunas", list(df.columns), list(df.columns))
st.sidebar.title("Filtros")
with st.sidebar.expander("Categoria do produto"):
    categorias = st.multiselect("Selecione as categorias", df["Categoria do Produto"].unique(), df["Categoria do Produto"].unique())

with st.sidebar.expander("Preço do produto"):
    preco = st.slider("Selecione o preço", df["Preço"].min(), df["Preço"].max(), (df["Preço"].min(), df["Preço"].max()))

with st.sidebar.expander("Data da compra"):
    data_compra = st.date_input("Selecione a data", (df["Data da Compra"].min(), df["Data da Compra"].max()))

if len(data_compra) == 2:
    query = f"""
    `Categoria do Produto` in @categorias and \
    @preco[0] <= Preço <= @preco[1] and \
    @data_compra[0] <= `Data da Compra` <= @data_compra[1]
    """
else:
    query = f"""
    `Categoria do Produto` in @categorias and \
    @preco[0] <= Preço <= @preco[1] and \
    `Data da Compra` == @data_compra[0]
    """
filtro_dados = df.query(query)
filtro_dados = filtro_dados[colunas]
st.markdown(f"A tabela possui :blue[{filtro_dados.shape[0]}] linhas e :blue[{filtro_dados.shape[1]}] colunas")
st.dataframe(filtro_dados)
st.markdown(f"Escreva o nome do arquivo")

col1, col2 = st.columns(2)

with col1:
    nome_arquivo = st.text_input("Teste", label_visibility="collapsed")
    #nome_arquivo += ".csv"
    nome_arquivo += ".xlsx"

with col2:
    #st.download_button("Baixar arquivo", data=convert_csv(filtro_dados), file_name=nome_arquivo, mime="text/csv", on_click=mensagem_sucesso)
    excel_data = convert_excel(filtro_dados)
    st.download_button(
    label="📥 Baixar Excel",
    data=excel_data,
    file_name=nome_arquivo,
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    on_click=mensagem_sucesso
    )