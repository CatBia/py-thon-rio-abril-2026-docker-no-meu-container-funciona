# Passo 2: Docker Compose (App + Postgres + Hot Reload)

Orquestração local: rede isolada, healthchecks, volume de dados no Postgres e volume de código para Hot Reload.

## Subir o ambiente

```bash
# Na pasta steps/02-docker-compose-local/
docker compose up -d
# ou com logs no terminal:
docker compose up
```

- API: http://localhost:8000  
- Docs: http://localhost:8000/docs  
- Health: http://localhost:8000/health  

Edite `app.py` e salve — o uvicorn com `--reload` reinicia a aplicação automaticamente (Hot Reload).

## Parar

```bash
docker compose down
# Remover também o volume do Postgres:
docker compose down -v
```
