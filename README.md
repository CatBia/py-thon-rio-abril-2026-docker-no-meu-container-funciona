# Docker para Devs: Do Local à Produção 🐳🐍

> **Descrição (197 caracteres):** Transforme seu ambiente Python em um ecossistema isolado e profissional. Aprenda Dockerfile otimizado, Docker Compose com Postgres e paridade entre Dev e Produção. Chega de "na minha máquina funciona"!

Este repositório é o material oficial do tutorial ministrado no **PythOnRio 2026 (Nave do Engenhão)**.

---

## 📍 Tabela de Conteúdo

1. [Preparação do Ambiente](#-preparação-do-ambiente)
2. [Passo 1: O Dockerfile Ideal](#-passo-1-o-dockerfile-ideal)
3. [Passo 2: Orquestração com Compose](#-passo-2-orquestração-com-compose)
4. [Passo 3: Otimização para Produção](#-passo-3-otimização-para-produção)
5. [Testes End-to-End (E2E)](#-testes-end-to-end-e2e)
6. [Referências e Estudos](#-referências-e-estudos)
7. [Sobre a Palestrante](#-sobre-a-palestrante)

---

## 🛠️ Preparação do Ambiente

Para acompanhar este tutorial, você precisará de:

- **Docker Engine** (20.10+) ou **Docker Desktop**
- **Python 3.10+** (opcional, pois rodaremos via container)
- **VS Code** (recomendado com extensão Docker)

### Passo a passo de instalação

1. **Docker Engine / Docker Desktop**
   - **Linux:** `curl -fsSL https://get.docker.com | sh` e adicione seu usuário ao grupo `docker`: `sudo usermod -aG docker $USER`
   - **macOS / Windows:** instale o [Docker Desktop](https://www.docker.com/products/docker-desktop/)
   - Valide: `docker --version` e `docker run hello-world`

2. **Docker Compose**
   - Geralmente já incluso no Docker Desktop. No Linux: `sudo apt install docker-compose-plugin` (ou `docker compose` como plugin do Docker).
   - Valide: `docker compose version`

3. **(Opcional) Python 3.10+** para rodar testes localmente: instale via [python.org](https://www.python.org/) ou `pyenv`.

---

## 📂 Estrutura dos Exercícios

| Passo | Pasta | Tópico | O que faremos? |
| :--- | :--- | :--- | :--- |
| **1** | [steps/01-basic-dockerfile/](steps/01-basic-dockerfile/) | Dockerfile | Criar imagem base, entender camadas e `.dockerignore`. |
| **2** | [steps/02-docker-compose-local/](steps/02-docker-compose-local/) | Compose | Subir App + Postgres. Configurar variáveis de ambiente e Hot Reload. |
| **3** | [steps/03-multi-stage-production/](steps/03-multi-stage-production/) | Produção | Multi-stage builds para reduzir imagens de ~900MB para ~80MB. |

---

## 📂 Passo 1: O Dockerfile Ideal

- **Pasta:** [steps/01-basic-dockerfile/](steps/01-basic-dockerfile/)
- Primeiro Dockerfile: imagem base, camadas e uso de `.dockerignore` para builds mais rápidos e seguros.

---

## 📂 Passo 2: Orquestração com Compose

- **Pasta:** [steps/02-docker-compose-local/](steps/02-docker-compose-local/)
- Subir a aplicação e o Postgres com `docker compose`. Variáveis de ambiente, redes isoladas, volumes e Hot Reload para desenvolvimento.

---

## 📂 Passo 3: Otimização para Produção

- **Pasta:** [steps/03-multi-stage-production/](steps/03-multi-stage-production/)
- Dockerfile em múltiplos estágios: build em um estágio e runtime em outro, reduzindo tamanho e superfície de ataque da imagem final.

---

## 🧪 Testes End-to-End (E2E)

Neste tutorial, não testamos apenas o código — testamos o **container**.

Na pasta [tests/](tests/), você encontrará scripts que:

1. Verificam se o container está UP.
2. Testam a persistência de dados no Postgres via API.
3. Validam a saúde da aplicação.

**Pré-requisito:** subir o ambiente com o Passo 2 (Compose) e garantir que a API está em `http://localhost:8000`.

```bash
# Na raiz do repositório, com os containers rodando:
docker compose -f steps/02-docker-compose-local/docker-compose.yml up -d
pytest tests/test_e2e.py -v
# Ou via container:
docker compose -f steps/02-docker-compose-local/docker-compose.yml exec app pytest /app/tests/test_e2e.py -v
```

---

## 📚 Referências e Estudos

Consulte [REFERENCES.md](REFERENCES.md) para livros, o manifesto **The Twelve-Factor App** e links sobre Docker e Cloud Native.

---

## 👩🏾‍💻 Sobre a Palestrante

**Bea Santos** é uma desenvolvedora preta carioca, Lead Developer na **Thoughtworks** e entusiasta de Cloud Architecture (AWS/Google). Atua na construção de sistemas resilientes e acredita que a conteinerização é a chave para a democratização do deploy. Moradora do Rio, frequenta comunidades locais para fortalecer o ecossistema tech da Zona Norte e Suldoeste.

---

*PythOnRio 2026 - Nave do Engenhão, Rio de Janeiro.*
