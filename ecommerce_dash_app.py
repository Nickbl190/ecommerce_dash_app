# dash_app_ecommerce.py

import pandas as pd
from dash import Dash, dcc, html
import plotly.express as px

# Carregar os dados
df = pd.read_csv('ecommerce_estatistica.csv')

# Exemplo de gráfico: vendas por produto
fig_vendas = px.bar(df, x='Produto', y='Qtd_Vendidos', title='Vendas por Produto')

# Criar app Dash
app = Dash(__name__)

# Layout do app
app.layout = html.Div(children=[
    html.H1(children='Dashboard de E-commerce'),

    html.Div(children='''
        Visualização de estatísticas de vendas.
    '''),

    dcc.Graph(
        id='grafico-vendas',
        figure=fig_vendas
    )
])

if __name__ == "__main__":
    app.run_server(host="0.0.0.0", port=8050, debug=True)
    

