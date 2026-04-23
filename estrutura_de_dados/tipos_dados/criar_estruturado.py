#DADOS ESTRUTURADOS - CRIAÇÃO DE ARQUIVOS
import pandas as pd
# import openpyxl as os

#criacao de dicionario
dados_planilha = {
    "nome": ["Epanimondas", "Claudio", "Jefferson", "Maria de Lurdes"],
    "idade": [23, 50, 16, 35],
    "cidade": ["Mogi das Cruzes", "Mogi Mirim", "Mogi Guaçu", "Cardoso"],
}

df_planilha = pd.DataFrame(dados_planilha)

with pd.ExcelWriter("dados_estruturados.xlsx") as writer:
    df_planilha.to_excel(writer, sheet_name='planilha1', index=False)

# df_planilha.to_csv('dados_estruturados.csv', index=False, encoding='utf-8')