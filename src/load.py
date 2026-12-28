
from sqlalchemy import MetaData, Table
from sqlalchemy.dialects.postgresql import insert

def carregar_dados(df, engine):
    metadata = MetaData()

    tabela = Table(
        "dados_meteorologicos",
        metadata,
        autoload_with=engine
    )

    registros = df.to_dict(orient="records")

    comando = insert(tabela).values(registros)

    comando = comando.on_conflict_do_nothing(
        index_elements=["data"]
    )

    with engine.begin() as conexao:
        resultado = conexao.execute(comando)

    print(f"Novos registros inseridos: {resultado.rowcount}")
