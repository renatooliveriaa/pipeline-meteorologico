
from src.database import testar_conexao, engine
from src.extract import extrair_dados
from src.transform import transformar_dados
from src.load import carregar_dados

def main():
    print("Iniciando pipeline meteorológico...")

    testar_conexao()

    dados = extrair_dados()

    if dados:
        df = transformar_dados(dados)

        print("\nDados transformados:")
        print(df.head())

        print("\nInformações da tabela:")
        df.info()

        # Carregar os dados no PostgreSQL
        carregar_dados(df, engine)

if __name__ == "__main__":
    main()
