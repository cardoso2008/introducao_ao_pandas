import pandas as pd

df_excel = pd.read_excel("tipos_dados/dados_estruturados.xlsx", sheet_name=['planilha1'])

print(df_excel)