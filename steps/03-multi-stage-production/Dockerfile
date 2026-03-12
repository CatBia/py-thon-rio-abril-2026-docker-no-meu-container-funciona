# ============================================================
# Passo 3: Multi-stage build para PRODUÇÃO (PythOnRio 2026)
# ============================================================
# Estágio 1 (builder): instala dependências e pode rodar testes.
# Estágio 2 (runtime): só o necessário para rodar a app.
# Resultado: imagem final ~80–120MB em vez de ~900MB+.
# Compare: docker images após build deste Dockerfile vs. do Passo 1.
# ============================================================

# ---- Estágio 1: build ----
FROM python:3.12-slim AS builder

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

# ---- Estágio 2: runtime (imagem final) ----
FROM python:3.12-slim AS runtime

WORKDIR /app
# Copia apenas as dependências instaladas (não o compilador, dev libs, etc.)
COPY --from=builder /root/.local /root/.local
ENV PATH=/root/.local/bin:$PATH
# Copia só o código da aplicação
COPY app.py .

EXPOSE 8000
# Em produção, considere rodar como usuário não-root (ex.: USER 1000:1000)
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
