# Passo 3: Multi-stage Build (Produção)

Dois estágios: um para instalar dependências e outro só com o necessário para rodar a aplicação. A imagem final fica muito menor e com menor superfície de ataque.

## Comparação de tamanho

```bash
# Build do Passo 1 (single-stage):
docker build -t step1 -f steps/01-basic-dockerfile/Dockerfile steps/01-basic-dockerfile/
docker images step1

# Build do Passo 3 (multi-stage):
docker build -t step3 -f steps/03-multi-stage-production/Dockerfile steps/03-multi-stage-production/
docker images step3
```

A imagem do Passo 3 tende a ficar na faixa de ~80–120MB; a do Passo 1, considerando a base `python:3.12-slim` + dependências, pode ficar bem maior. O multi-stage descarta ferramentas de build e arquivos desnecessários do estágio anterior.

## Rodar em produção

Use esta imagem em seu orquestrador (Kubernetes, ECS, etc.) injetando `DATABASE_URL` (ou equivalente) via secrets/config.
