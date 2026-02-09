from services.clima_data_hora import obter_clima_data_hora

def main():
    cidade = input("Digite o nome da cidade: ").strip().title()

    resultado = obter_clima_data_hora(cidade)

    if resultado:
        descricao, temperatura, data_hora_formatada = resultado

        print(f"\n📍 Cidade: {cidade}")
        print(f"📅 Data e hora local: {data_hora_formatada}")
        print(f"🌤 Clima: {descricao}")
        print(f"🌡 Temperatura: {temperatura}°C")
    else:
        print("❌ Cidade não encontrada ou erro na API.")

if __name__ == "__main__":
    main()