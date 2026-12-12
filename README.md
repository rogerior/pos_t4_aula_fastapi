# pos_t4_aula_fastapi

API de exemplo em FastAPI desenvolvida na disciplina de Construção de APIs para IA.

## Pré requisitos

* Python 3.12 ou superior
* [uv](https://docs.astral.sh/uv/getting-started/installation/) (gerenciador de pacotes e ambientes Python)

Para instalar o uv:

```bash
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# Linux e macOS
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## 1. Instalar as bibliotecas

Na raiz do projeto, execute:

```bash
uv sync
```

Esse comando cria o ambiente virtual `.venv` e instala as dependências definidas em `pyproject.toml`, nas versões travadas em `uv.lock`.

## 2. Arquivo .env

Não é necessário. A aplicação não lê variáveis de ambiente.

## 3. Executar a aplicação

```bash
uv run fastapi dev main.py
```

A API sobe em modo de desenvolvimento, com recarga automática ao salvar o código, no endereço http://127.0.0.1:8000.

## 4. Testar

Acesse a documentação interativa (Swagger) em http://127.0.0.1:8000/docs.

Todas as rotas exigem o parâmetro de consulta `api_token` com o valor `123`. Exemplo:

```bash
curl -X POST "http://127.0.0.1:8000/soma/v2?numero1=3&numero2=4&api_token=123"
```

Resposta esperada:

```json
{"resultado": 7.0}
```
