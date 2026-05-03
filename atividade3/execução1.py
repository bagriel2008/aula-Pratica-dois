import json

from extrator import extrair_dados_pais

code_pais = "BR"
tamanhao_pagina = 5
maximo_paginas = 1

print("chamada de informações simples do ticketmaster")

eventos = extrair_dados_pais(
    codigo_pais = code_pais,
    tamanho_pagina = tamanhao_pagina,
    max_paginas = maximo_paginas
)

print(f"Total de eventos encontrados: {len(eventos)}")

# Salva os dados em um arquivo JSON
if len(eventos) > 0:
    with open("eventos.json", "w") as f:
        json.dump(eventos, f)
else:
    print("Nenhum evento encontrado.")