# ============================================================
# Passo 1: Dockerfile básico (PythOnRio 2026 - Docker para Devs)
# ============================================================
# Uma única etapa: instala dependências e copia o código.
# Cada instrução RUN/COPY cria uma nova camada na imagem.
# Use .dockerignore na raiz do build para evitar copiar venv/ e __pycache__.
# ============================================================

FROM python:3.12-slim

WORKDIR /app

# Instala dependências (camada separada para melhor cache)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Código da aplicação
COPY app.py .

# Porta exposta pela API
EXPOSE 8000

# Comando para subir o servidor
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
