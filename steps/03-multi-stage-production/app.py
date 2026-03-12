"""
App minimalista FastAPI + Postgres para o tutorial Docker (PythOnRio 2026).
Conecta ao banco via variáveis de ambiente: DATABASE_URL ou POSTGRES_*.
"""
import os
from contextlib import asynccontextmanager

import psycopg2
from fastapi import FastAPI
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@localhost:5432/tutorial",
)


def get_connection():
    return psycopg2.connect(DATABASE_URL)


def ensure_table(conn):
    with conn.cursor() as cur:
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS items (
                id SERIAL PRIMARY KEY,
                item TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            """
        )
    conn.commit()


@asynccontextmanager
async def lifespan(app: FastAPI):
    conn = get_connection()
    ensure_table(conn)
    conn.close()
    yield


app = FastAPI(
    title="Docker Tutorial API",
    description="API de exemplo para o tutorial Docker para Devs - PythOnRio 2026",
    lifespan=lifespan,
)


class ItemPayload(BaseModel):
    item: str


@app.get("/health")
def health():
    try:
        conn = get_connection()
        conn.close()
        db_status = "connected"
    except Exception:
        db_status = "disconnected"
    return {"status": "alive", "database": db_status}


@app.post("/add", response_class=PlainTextResponse)
def add_item(payload: ItemPayload):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("INSERT INTO items (item) VALUES (%s)", (payload.item,))
        conn.commit()
        return "ok"
    finally:
        conn.close()


@app.get("/items", response_class=PlainTextResponse)
def list_items():
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT item FROM items ORDER BY created_at")
            rows = cur.fetchall()
        return "\n".join(r[0] for r in rows) if rows else ""
    finally:
        conn.close()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
