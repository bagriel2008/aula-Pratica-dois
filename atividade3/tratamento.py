#tratamento de dados utilizando duckdb
import duckdb
from pathlib import Path
import datetime as dt

# Informações da origem bronze e do destino silver.
nome_api = "ticketmaster"
nome_endpoint = "discovery_v2_events"
data_extracao = "2026-05-03"

# Caminho do parquet bruto gerado no exemplo 04.
caminho_bronze = (
    Path("datalake")
    / "bronze"
    / nome_api
    / nome_endpoint
    / "parquet"
    / f"data_extracao={data_extracao}"
    / "events.parquet"
)

print("tratamento de dados utilizando duckdb")

conexao = duckdb.connect()
sql_bronze = str(caminho_bronze).replace("'", "''")

schema = conexao.execute(f"""
SELECT *
FROM read_parquet('{sql_bronze}')
""").fetchall()

for linha in schema:
    print(linha)

# tabelas silver principal com campos diretos

consulta_eventos = f"""
SELECT
    id as id_evento,
    name as nome_evento,
    type as tipo_evento,
    locale as localizacao_evento,
    dates.start.localDate AS data_evento,
    dates.start.localTime AS hora_evento,
    url as url_evento,
    etl_data_hora_extracao
FROM read_parquet(?)
"""


caminho_eventos = (
    Path("datalake")
    / "silver"
    / nome_api
    / nome_endpoint
    / "parquet"
    / f"data_extracao={data_extracao}"
    / "eventos.parquet"
)

sql_eventos = str(caminho_eventos).replace("'", "''")

caminho_eventos.parent.mkdir(parents=True, exist_ok=True)

conexao.execute(
    "COPY ("
    + consulta_eventos.replace("?", f"'{sql_bronze}'")
    + ") TO '"
    + sql_eventos + 
    "' (FORMAT 'parquet')"
)

print(f"Dados tratados e salvos em: {caminho_eventos}")
conexao.close()

print