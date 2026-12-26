from dataset import df
import pandas as pd

def format_number(value, prefix= ''):
    for unit in['', 'mil']:
        if value < 1000:
            return f'{prefix} {value:.2f} {unit}'
        value = value / 1000
    return f'{prefix} {value:.2f} milhões'

# 1. Agrupar e somar os preços por local
df_rec_estado = df.groupby('Local da compra')[['Preço']].sum()

# 2. Recuperar as coordenadas
df_rec_estado = df.drop_duplicates(subset='Local da compra')[['Local da compra', 'lat', 'lon']].merge(df_rec_estado, left_on='Local da compra', right_index=True).sort_values('Preço', ascending=False)

#print(df_rec_estado)

#Receita Mesal

df_rec_mensal = df.set_index('Data da Compra').groupby(pd.Grouper(freq='ME'))['Preço'].sum().reset_index()
df_rec_mensal['Ano'] = df_rec_mensal['Data da Compra'].dt.year
df_rec_mensal['Mes'] = df_rec_mensal['Data da Compra'].dt.month_name()

#print(df_rec_mensal)

df_categoria_produto = df.groupby('Categoria do Produto')[['Preço']].sum().sort_values('Preço', ascending=False)

df_vendedores = pd.DataFrame(df.groupby('Vendedor')['Preço'].agg(['sum', 'count']))