
import pandas as pd

def transformar_dados(dados):

    dados_horarios = dados["hourly"]

    df = pd.DataFrame({
        "data": dados_horarios["time"],
        "temperatura": dados_horarios["temperature_2m"],
        "umidade": dados_horarios["relative_humidity_2m"],
        "precipitacao": dados_horarios["precipitation"]
    })

    df["data"] = pd.to_datetime(df["data"])

    df = df.dropna()

    return df
