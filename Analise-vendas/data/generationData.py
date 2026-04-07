import random
from datetime import datetime, timedelta
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

# funcao geracao de dados
def generationData(num_registros = 600):

    print(f"\nIniciando a geracao de {num_registros} registros de vendas...")

    produtos = {
        'laptop': {'categoria': 'eletronicos', 'preco': 1500},
        'smartphone': {'categoria': 'eletronicos', 'preco': 800},
        'tablet': {'categoria': 'eletronicos', 'preco': 600},
        'cama': {'categoria': 'moveis', 'preco': 300},
        'sofa': {'categoria': 'moveis', 'preco': 1200},
        'cadeira': {'categoria': 'moveis', 'preco': 150},
        'camisa': {'categoria': 'roupas', 'preco': 50},
        'calca': {'categoria': 'roupas', 'preco': 80},
        'sapato': {'categoria': 'roupas', 'preco': 120},
    }

    lista_produtos = list(produtos.keys())

    cidades_estados = {
        'Sao paulo': 'SP',
        'Rio de Janeiro': 'RJ',
        'Belo Horizonte': 'MG',
        'Curitiba': 'PR',
        'Porto Alegre': 'RS',
        'Salvador': 'BA',
        'Fortaleza': 'CE',
    }

    lista_cidades = list(cidades_estados.keys())

    dados_vendas = []

    data_inicial = datetime(2026, 1, 1)

    for i in range(num_registros):
        produto_nome = random.choice(lista_produtos)

        cidades = random.choice(lista_cidades)

        quantidade = np.random.randint(1, 10)

        data_pedido = data_inicial + timedelta(days = int(i/5), hours = random.randint(0, 23))

        if produto_nome in ['laptop', 'sofa']:
            preco_unitario = produtos[produto_nome]['preco'] * np.random.uniform(0.9, 1.0)
        else:
            preco_unitario = produtos[produto_nome]['preco']

        dados_vendas.append({
            'ID_Pedido': 1000 + i,
            'Data_Pedido': data_pedido,
            'Nome_Produto': produto_nome,
            'Categoria': produtos[produto_nome]['categoria'],
            'Quantidade': quantidade,
            'Preco_Unitario': round(preco_unitario, 2),
            'ID_Cliente': random.randint(100, 150),
            'Cidade': cidades,
            'Estado': cidades_estados[cidades]
        })

    print(f"geracao de {num_registros} registros de vendas concluida com sucesso!")

    return pd.DataFrame(dados_vendas)

df_vendas = generationData()

# shape
df_vendas.shape

# exibir as 5 primeiras linhas do DataFrame
df_vendas.head()

# exibir as 5 ultimas linhas do DataFrame
df_vendas.tail()

# exibir as estatísticas descritivas do DataFrame
df_vendas.describe()

# exibir tipos de dados do DataFrame
df_vendas.dtypes

# exibir o número de valores únicos em cada coluna
df_vendas.nunique()

# exibir o número de valores nulos em cada coluna
df_vendas.isnull().sum()

#exibir as informações do DataFrame
#df_vendas.info()

# conversao explicita
df_vendas['Data_Pedido'] = pd.to_datetime(df_vendas['Data_Pedido'])

# engenharia de atributos - criano coluna de faturamentos
df_vendas['Faturamento'] = df_vendas['Preco_Unitario'] * df_vendas['Quantidade']

# engenharia de atribuitos - criando coluna de status de entrega com lambda
df_vendas['Status_Entrega'] = df_vendas['Estado'].apply(lambda estado: 'Rapida' if estado in ['SP', 'RJ', 'MG'] else 'Normal')

# Top 10 produtos
# agrupa todas as linhas com o mesmo nome, soma a quantidade de cada grupo e ordena para encontrar os mais vendidos
top_10 = df_vendas.groupby('Nome_Produto')['Quantidade'].sum().sort_values(ascending= False).head(10)
#print(top_10)

# definir um estilo para os graficos =======================================
sns.set_style("whitegrid")

# cria a figura e os eixos
plt.figure(figsize=(12, 7))

# cria o grafico de barras horizontais
top_10.sort_values(ascending=True).plot(kind='barh', color= 'skyblue')

# adiciona titulos e labels
plt.title('Top 10 Produtos mais vendidos', fontsize=16)
plt.xlabel('Quantidade Vendida', fontsize=12)
plt.ylabel('Produto', fontsize=12)

# exibe o grafico
plt.tight_layout()
plt.savefig('top_10-3.png')

#==============================================================================

# engenharia de atributos- criar coluna de mes
df_vendas['Mes'] = df_vendas['Data_Pedido'].dt.to_period('M');

# agrupar por mes e somar o faturamento
faturamento_mensal = df_vendas.groupby('Mes')['Faturamento'].sum();
# formatar o index para string
faturamento_mensal.index = faturamento_mensal.index.strftime('%Y-%m');
# formatar para duas casas decimais
print(faturamento_mensal.map('R$ {:,.2f}'.format))

# grafico TOP 10 ================================================================

plt.figure(figsize=(12, 6))

# plota os dados do faturamente mensal em formato de linha
faturamento_mensal.plot(kind='line', marker = 'o', linestyle = '-', color = 'green')

#define o titulo do grafico com fonte tamanho 16
plt.xlabel('Evolucao do faturamento mensal', fontsize = 16)

# define rotulo do eixo x
plt.xlabel('Mes', fontsize = 12)

# define o rotulo do eixo y
plt.xlabel('Faturamento (R$)', fontsize = 12)

# rotaciona os valores do eixo x em 45 graus para melhor visualizacao
plt.xticks(rotation = 45)

# adiciona uma grade com estilo tracejado e linhas finas
plt.grid(True, which= 'both', linestyle = '--', linewidth = 0.5)

#ajusta aautomaticamente os elementos para evitar sobreposicao
plt.tight_layout()

# exibe o grafico
#plt.savefig('faturamento.png')

#print(df_vendas.head())

# vendas por estados
# agrupa por estado e soma faturamento
vendas_estados = df_vendas.groupby('Estado')['Faturamento'].sum().sort_values(ascending=False)

# formata para duas casas decimais
print(vendas_estados.map('R$ {:,.2f}'.format))

# grafico VENDAS ESTADO ===========================================================

plt.figure(figsize=(12, 7))

vendas_estados.plot(kind = 'bar', color = sns.color_palette("husl", 7))

plt.title('Faturamento por Estado', fontsize = 16)

plt.xlabel('Estado', fontsize = 12)

plt.ylabel('Faturamento (R$)', fontsize = 12)

plt.xticks(rotation = 0)

plt.tight_layout()

#plt.savefig('Faturamento_Estado.jpeg')

# ================================================================================

# agrupa por categoria 
faturamento_categoria = df_vendas.groupby('Categoria')['Faturamento'].sum().sort_values(ascending=False)
print(faturamento_categoria)
faturamento_categoria.map('R$ {:,.2f}'.format)

# grafico por categoria ===========================================================

fig, ax = plt.subplots(figsize = (12, 7))

# cria uma funcao para formatar numeros
# funcao recebe valor y, e o transforma em uma string no formato 'R$ XX K'
def formatador_milhares(y, pos):
    return f'R$ {y/1000:,.0f}K'

formatter = FuncFormatter(formatador_milhares)

# aplicar o formatador ao eitxo Y (ax.yaxis)
ax.yaxis.set_major_formatter(formatter)

faturamento_categoria.plot(kind = 'bar', ax = ax, color = sns.color_palette("viridis", len(faturamento_categoria)))

ax.set_title('Faturamento por Categoria', fontsize = 16)
ax.set_xlabel('Categoria', fontsize = 12)
ax.set_ylabel('Faturamento', fontsize = 12)

plt.xticks(rotation = 45, ha = 'right')

# garante que tudo fique bem ajustado na imagem final
plt.tight_layout()
#plt.savefig('Faturamento por Categoria.pdf')

#=======================================================================================