import requests

API_KEY = "eolX0AOOeOZgcEr4AyJhac9v9y6Dv8VA"

URL = "https://app.ticketmaster.com/discovery/v2/suggest.json"

def extrair_dados_pais(codigo_pais, tamanho_pagina=5, max_paginas=1):
    eventos = []

    pagina_atual = 0

    print("Iniciando extração de dados...")

    while pagina_atual < max_paginas:
        params = {
            "apikey": API_KEY,
            "countryCode": codigo_pais,
            "size": tamanho_pagina,
            "page": pagina_atual,
            "resource": "events"
        }

        print(f"Extraindo página {pagina_atual} de {codigo_pais}")
        response = requests.get(URL, params=params)
        response.raise_for_status()

        data = response.json()

        # Verifica se a resposta contém eventos e os adiciona à lista
        if "_embedded" in data and "events" in data["_embedded"]:
            eventos.extend(data["_embedded"]["events"])
        else:
            print(f"Nenhum evento encontrado na página {pagina_atual} para {codigo_pais}.")
            break

        # Verifica se é a última página
        if pagina_atual >= data.get("page", {}).get("totalPages", 0) - 1:
            print(f"Última página alcançada para {codigo_pais}.")
            break
        
        pagina_atual += 1
        
    print(f"Extração de dados concluída para {codigo_pais}. Total de eventos encontrados: {len(eventos)}")
    
    return eventos