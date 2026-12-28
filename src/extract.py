
import requests

def extrair_dados():
    url = "https://api.open-meteo.com/v1/forecast"

    parametros = {
        "latitude": -8.05,
        "longitude": -34.9,
        "hourly": "temperature_2m,relative_humidity_2m,precipitation",
        "timezone": "America/Recife",
        "forecast_days": 7
    }

    resposta = requests.get(url, params=parametros)

    if resposta.status_code == 200:
        dados = resposta.json()
        print("Dados extraídos com sucesso!")
        return dados

    else:
        print("Erro na extração:", resposta.status_code)
        return None
