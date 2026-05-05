import requests

def buscar_jogos_do_dia(api_key):
    url = "https://v3.football.api-sports.io/fixtures"
    headers = {
        'x-rapidapi-host': "v3.football.api-sports.io",
        'x-rapidapi-key': api_key
    }
    
    # Exemplo: Buscando jogos da Premier League (League ID: 39)
    querystring = {"league": "39", "season": "2023", "next": "10"}
    
    response = requests.get(url, headers=headers, params=querystring)
    jogos = response.json()['response']
    
    lista_analises = []
    for jogo in jogos:
        casa = jogo['teams']['home']['name']
        fora = jogo['teams']['away']['name']
        
        # Aqui o seu algoritmo entra em ação
        # Vamos supor uma análise baseada em sorteio para o exemplo
        analise = {
            "partida": f"{casa} vs {fora}",
            "palpite": "Vitória Casa" if 0.5 > 0.2 else "Empate"
        }
        lista_analises.append(analise)
    
    return lista_analises

# Exemplo de chamada:
# resultados = buscar_jogos_do_dia("SUA_CHAVE_AQUI")