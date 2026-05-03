#processamento paralelo
from concurrent.futures import ThreadPoolExecutor, as_completed
import json

from extrator import extrair_dados_pais

code_pais = ["BR", "US"]  # Lista de códigos de países
tamanhao_pagina = 5
maximo_paginas = 1

print("chamada de informações paralelas do ticketmaster")

max_workers = 5  # Número máximo de workers para o ThreadPoolExecutor

print(f"Iniciando extração de dados para os países: {code_pais} com {max_workers} workers...")

resultado_por_pais = {}

with ThreadPoolExecutor(max_workers=max_workers) as executor:
    tasks = {}

    for codigo_pais in code_pais:
        print(f"Enviando tarefa para extrair dados do país: {codigo_pais}")
        task = executor.submit(
            extrair_dados_pais, 
            codigo_pais,
            tamanhao_pagina, 
            maximo_paginas
        )
        tasks[task] = codigo_pais
    
    for task in as_completed(tasks):
        codigo_pais = tasks[task]
        try:
            eventos = task.result()
            resultado_por_pais[codigo_pais] = eventos
            print(f"Total de eventos encontrados para {codigo_pais}: {len(eventos)}")
        except Exception as error:
            resultado_por_pais[codigo_pais] = []
            print(f"Erro ao extrair dados para {codigo_pais}: {error}")

total_paralelo = 0
for eventos in resultado_por_pais.values():
    total_paralelo += len(eventos)

print(f"Total de eventos encontrados em paralelo: {total_paralelo}")
print("Extração de dados paralela concluída.")

# Salva os dados em um arquivo JSON
if total_paralelo > 0:
    with open("eventos_paralelos.json", "w") as f:
        json.dump(resultado_por_pais, f)
else:
    print("Nenhum evento encontrado.")