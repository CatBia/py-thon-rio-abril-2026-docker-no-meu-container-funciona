# Passo 1: Dockerfile Básico

Aqui você cria sua primeira imagem: camadas, `WORKDIR`, `COPY` e `.dockerignore`.

## Build e run

```bash
# Na pasta steps/01-basic-dockerfile/
docker build -t tutorial-step1 .
docker run --rm -p 8000:8000 \
  -e DATABASE_URL=postgresql://postgres:postgres@host.docker.internal:5432/tutorial \
  tutorial-step1
```

*Nota:* sem Postgres rodando, o `/health` retornará `database: disconnected`. No Passo 2 usamos Compose para subir app + banco juntos.
