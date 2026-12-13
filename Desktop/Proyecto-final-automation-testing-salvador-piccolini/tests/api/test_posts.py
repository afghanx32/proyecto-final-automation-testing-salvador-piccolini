import json
from pathlib import Path

import pytest
import requests

from utils.logger import get_logger

BASE_URL = "https://jsonplaceholder.typicode.com"
DATA_FILE = Path(__file__).resolve().parents[2] / "data" / "api_payloads.json"

with DATA_FILE.open(encoding="utf-8") as file:
    POST_DATA = json.load(file)["new_post"]

logger = get_logger(__name__)


@pytest.mark.api
def test_get_post() -> None:
    logger.info("Enviando GET a /posts/1")
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
    logger.info("GET /posts/1 respondió con estado %s", response.status_code)

    assert response.status_code == 200
    post = response.json()
    assert post["id"] == 1
    assert isinstance(post["userId"], int)
    assert isinstance(post["title"], str) and post["title"] != ""
    assert isinstance(post["body"], str) and post["body"] != ""


@pytest.mark.api
def test_create_post() -> None:
    logger.info("Enviando POST a /posts")
    response = requests.post(f"{BASE_URL}/posts", json=POST_DATA, timeout=10)
    logger.info("POST /posts respondió con estado %s", response.status_code)

    assert response.status_code == 201
    created = response.json()
    assert created["title"] == POST_DATA["title"]
    assert created["body"] == POST_DATA["body"]
    assert created["userId"] == POST_DATA["userId"]
    assert isinstance(created["id"], int)


@pytest.mark.api
def test_delete_post() -> None:
    logger.info("Enviando DELETE a /posts/1")
    response = requests.delete(f"{BASE_URL}/posts/1", timeout=10)
    logger.info("DELETE /posts/1 respondió con estado %s", response.status_code)

    assert response.status_code == 200
    assert response.json() == {}


@pytest.mark.api
def test_unknown_route_returns_404() -> None:
    logger.info("Enviando GET a /not-a-resource")
    response = requests.get(f"{BASE_URL}/not-a-resource", timeout=10)
    logger.info("GET /not-a-resource respondió con estado %s", response.status_code)

    assert response.status_code == 404