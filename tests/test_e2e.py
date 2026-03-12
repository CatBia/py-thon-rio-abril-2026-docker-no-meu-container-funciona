"""
Testes End-to-End: validam o container e a API em execução.
Execute com o ambiente do Passo 2 rodando (docker compose up).
- Verifica se a API está saudável após o boot.
- Verifica persistência de dados no Postgres via API.
"""
import time

import pytest
import requests

BASE_URL = "http://localhost:8000"
HEALTH_URL = f"{BASE_URL}/health"
ADD_URL = f"{BASE_URL}/add"
ITEMS_URL = f"{BASE_URL}/items"


def test_container_is_healthy():
    """Verifica se a API está respondendo após o boot do container."""
    for _ in range(10):
        try:
            response = requests.get(HEALTH_URL, timeout=2)
            if response.status_code == 200:
                data = response.json()
                assert data.get("status") == "alive"
                return
        except (requests.RequestException, AssertionError):
            time.sleep(2)
    pytest.fail("O container não respondeu a tempo no endpoint /health.")


def test_db_persistence():
    """Verifica se o volume do Postgres está funcionando (persistência via API)."""
    payload = {"item": "Docker Tutorial"}
    response_add = requests.post(ADD_URL, json=payload, timeout=5)
    assert response_add.status_code == 200, f"POST /add falhou: {response_add.text}"

    response_items = requests.get(ITEMS_URL, timeout=5)
    assert response_items.status_code == 200
    assert "Docker Tutorial" in response_items.text
