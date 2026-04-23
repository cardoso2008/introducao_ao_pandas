import pandas as pd

dados_json = {
    "nome": ["Epanimondas", "Claudio", "Jefferson", "Maria de Lurdes"],
    "idade": [23, 50, 16, 35],
    "cidade": ["Mogi das Cruzes", "Mogi Mirim", "Mogi Guaçu", "Cardoso"],
}

df_json = pd.DataFrame(dados_json)

df_json.to_json("dados_semiestruturados.json", orient="records", lines=False)