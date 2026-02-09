import requests
from datetime import datetime, timezone, timedelta
from config.settings import API_KEY

def obter_clima_data_hora(cidade):
    url = (
        "https://api.openweathermap.org/data/2.5/weather"
        f"?q={cidade}&appid={API_KEY}&units=metric&lang=pt_br"
    )

    resposta = requests.get(url)

    if resposta.status_code != 200:
        return None

    dados = resposta.json()

    descricao = dados["weather"][0]["description"].capitalize()
    temperatura = dados["main"]["temp"]

    # Cálculo da data e hora da cidade
    timestamp_utc = dados["dt"]
    timezone_segundos = dados["timezone"]

    horario_cidade = datetime.fromtimestamp(
        timestamp_utc,
        tz=timezone.utc
    ) + timedelta(seconds=timezone_segundos)

    data_hora_formatada = horario_cidade.strftime("%d/%m/%Y - %H:%M")

    return descricao, temperatura, data_hora_formatada 
