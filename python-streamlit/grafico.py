import plotly.express as px
from utils import df_rec_estado, df_rec_mensal, df_categoria_produto, df_vendedores

grafico_map_estado = px.scatter_geo(
    df_rec_estado,
    lat='lat',
    lon='lon',
    scope='south america',
    size='Preço',
    template='plotly_white',
    hover_name='Local da compra',
    hover_data={'lat': False, 'lon': False},
    title='Receitas por Estado'
)

grafico_rec_mensal = px.line(
    df_rec_mensal,
    x = 'Mes',
    y = 'Preço',
    markers = True,
    range_y=(0, df_rec_mensal.max()),
    color = 'Ano',
    title = 'Receita Mensal'
)

grafico_rec_mensal.update_layout(yaxis_title ='Receita')

grafico_rec_estado = px.bar(
    df_rec_estado.head(7),
    x='Local da compra',
    y='Preço',
    text_auto=True,
    title='Top Estado'
)

grafico_rec_categoria = px.bar(
    df_categoria_produto.head(7),
    text_auto= True,
    title ='Top 7'
)

grafico_vendedores = px.bar(
    df_vendedores[['sum']].sort_values('sum', ascending=False).head(7),
    x = 'sum',
    y = df_vendedores[['sum']].sort_values('sum', ascending=False).head(7).index,
    text_auto = True,
    title= 'Top 7'
)

