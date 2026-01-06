# Dashboard de Análise de Dados Administrativos
# Desenvolvido por Fernando Chrisostomo
# Projeto fictício para portfólio – Analista de Dados em Formação / Desenvolvedor Fullstack Jr

import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

# ==============================
# Geração de dados fictícios
# ==============================

dados = {
    'data': pd.date_range(start='2025-01-01', periods=12, freq='M'),
    'vendas': [12000, 13500, 12800, 15000, 16000, 17000, 16500, 18000, 17500, 19000, 20000, 21000],
    'custos': [8000, 8200, 8100, 9000, 9500, 9800, 9700, 10000, 10200, 10500, 10800, 11000]
}

df = pd.DataFrame(dados)
df['lucro'] = df['vendas'] - df['custos']

# Salva dados em CSV
arquivo_csv = 'dados_administrativos.csv'
df.to_csv(arquivo_csv, index=False)

# ==============================
# Análises
# ==============================

print('Resumo Geral')
print(df.describe())

lucro_total = df['lucro'].sum()
media_lucro = df['lucro'].mean()

print(f"\nLucro total no período: R$ {lucro_total:,.2f}")
print(f"Lucro médio mensal: R$ {media_lucro:,.2f}")

# ==============================
# Visualizações
# ==============================

plt.figure()
plt.plot(df['data'], df['vendas'])
plt.title('Vendas Mensais')
plt.xlabel('Data')
plt.ylabel('Valor')
plt.show()

plt.figure()
plt.plot(df['data'], df['custos'])
plt.title('Custos Mensais')
plt.xlabel('Data')
plt.ylabel('Valor')
plt.show()

plt.figure()
plt.plot(df['data'], df['lucro'])
plt.title('Lucro Mensal')
plt.xlabel('Data')
plt.ylabel('Valor')
plt.show()

print('\nDashboard gerado com sucesso!')
