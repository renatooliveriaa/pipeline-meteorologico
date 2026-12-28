# pipeline-meteorologico
# Pipeline Meteorológico — ETL com Python e PostgreSQL

Projeto de Engenharia de Dados desenvolvido para automatizar a coleta, transformação e armazenamento de dados meteorológicos da cidade de Recife, Pernambuco.

## Objetivo

Construir um pipeline ETL capaz de extrair dados meteorológicos de uma API pública, realizar o tratamento das informações com Python e Pandas e armazená-las em um banco de dados PostgreSQL.

## Tecnologias utilizadas

- **Python** — desenvolvimento do pipeline.
- **Pandas** — transformação e tratamento dos dados.
- **Requests** — consumo da API meteorológica.
- **PostgreSQL** — armazenamento dos dados.
- **SQLAlchemy** — conexão e interação com o banco de dados.
- **Supabase** — hospedagem do banco PostgreSQL.
- **Git e GitHub** — versionamento do projeto.

## Arquitetura do pipeline

1. **Extract:** coleta dados meteorológicos da API Open-Meteo.
2. **Transform:** organiza os dados em um DataFrame com Pandas, converte datas e remove valores ausentes.
3. **Load:** armazena os registros no PostgreSQL, evitando duplicações por meio de uma restrição de unicidade na data.

## Dados coletados

- Data e hora;
- Temperatura;
- Umidade relativa do ar;
- Precipitação.

A coleta utiliza coordenadas de Recife e obtém dados horários para os próximos sete dias.

## Como executar

Clone o repositório:

```bash
git clone https://github.com/renatooliveriaa/pipeline-meteorologico.git
cd pipeline-meteorologico
```

Crie e ative um ambiente virtual:

```bash
python -m venv .venv
```

No Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Configure as variáveis de ambiente em um arquivo `.env`:

```env
DB_USER=seu_usuario
DB_PASSWORD=sua_senha
DB_HOST=seu_host
DB_PORT=5432
DB_NAME=postgres
```

Execute o pipeline:

```bash
python main.py
```
## Status do projeto

Em desenvolvimento. Novas funcionalidades e melhorias serão adicionadas gradualmente.

