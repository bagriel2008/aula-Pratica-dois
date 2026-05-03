#armazenamento de dados em arquivos
import json
import datetime as dt
from pathlib import Path
import duckdb
from extrator import URL, extrair_dados_pais

codigo_pais = "BR"
tamanho_pagina = 5
maximo_paginas = 1


nome_api = "ticketmaster"
nome_endpoint = "discovery_v2_events"
nome_arquivo = "events"
data_extracao = dt.date.today().isoformat()

print("armazenamento bronze")

eventos = extrair_dados_pais(
    codigo_pais = codigo_pais,
    tamanho_pagina = tamanho_pagina,
    max_paginas = maximo_paginas
)

for evento in eventos:
    evento["etl_data_hora_extracao"] = dt.datetime.now().isoformat()

caminho_json = (
    Path("datalake")
    / "bronze"
    / nome_api
    / nome_endpoint
    / "json"
    / f"data_extracao={data_extracao}"
    / f"{nome_arquivo}.json"
)

caminho_parquet = (
    Path("datalake")
    / "bronze"
    / nome_api
    / nome_endpoint
    / "parquet"
    / f"data_extracao={data_extracao}"
    / f"{nome_arquivo}.parquet"
)

caminho_json.parent.mkdir(parents=True, exist_ok=True)
caminho_parquet.parent.mkdir(parents=True, exist_ok=True)

caminho_json.write_text(
    json.dumps(eventos, indent=4, ensure_ascii=False),
    encoding="utf-8"
)

print(f"Dados salvos em JSON: {caminho_json}")

conexao = duckdb.connect()
sql_json = str(caminho_json).replace("'", "''")
sql_parquet = str(caminho_parquet).replace("'", "''")
conexao.execute(f"""
    COPY (
        SELECT *
        FROM read_json_auto('{sql_json}')
    ) TO '{sql_parquet}' (FORMAT 'parquet')
""")
conexao.close()

print(f"Dados convertidos para Parquet: {caminho_parquet}")
print("encontrado total de eventos: ", len(eventos))