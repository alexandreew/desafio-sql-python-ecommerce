import pandas as pd
import sqlite3

# 1. Ler o CSV
df = pd.read_csv("E:/ComuniDados/desafio-sql-python-ecommerce/data/raw/vendas_desafio.csv")

# 2. Criar um DB SQLite
conn = sqlite3.connect("ecommerce.db")

# 3. Envia o DataFrame para dentro do DB como uma tabela chamada "vendas"
df.to_sql('vendas', conn, if_exists='replace', index=False)

# 4. Fecha a conexão
conn.close()

print("DB criado com sucesso!")
print(f"Tabela 'vendas' criada com {len(df)} linhas e {len(df.columns)} colunas!")
print(f"Colunas encontradas: {list(df.columns)}")
