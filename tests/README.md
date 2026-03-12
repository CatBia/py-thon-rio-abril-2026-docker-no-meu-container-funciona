# Testes E2E

Estes testes validam o **container** e a API em execução (não apenas o código em si).

## Pré-requisito

Subir o ambiente do Passo 2:

```bash
docker compose -f steps/02-docker-compose-local/docker-compose.yml up -d
```

## Executar

Na **raiz do repositório**, com a API em `http://localhost:8000`:

```bash
pip install -r tests/requirements.txt
pytest tests/test_e2e.py -v
```

Os testes fazem retry no `/health` até o container responder e em seguida validam a persistência no Postgres via `POST /add` e `GET /items`.
