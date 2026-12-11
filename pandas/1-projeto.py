import pandas as pd
import streamlit as st
import json

caminho_arquivo = 'dados/PixFraudes.json'

df = pd.read_json(caminho_arquivo, encoding='utf-8')
colunas = list(df.columns)
colunas_selecionadas =st.sidebar.multiselect('Selecione as colunas que deseja visualizar:', colunas, default=colunas, key='colunas_selecionadas') 

col1, col2 = st.sidebar.columns(2)
col1.selectbox('Selecione a coluna para ordenação:', colunas, key='coluna_ordenacao')

valor_filtro = col2.selectbox('Selecione o valor para filtrar:', df[col1.selectbox('Selecione a coluna para ordenação:', colunas, key='coluna_ordenacao')].unique(), key='valor_filtro')