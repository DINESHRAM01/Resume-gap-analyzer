"""
Flask app and route tests (optional: requires MongoDB for full flow).
"""
import pytest
from app import create_app


@pytest.fixture
def client():
    app = create_app('testing')
    app.config['TESTING'] = True
    with app.test_client() as c:
        yield c


def test_health(client):
    r = client.get('/health')
    assert r.status_code == 200
    assert r.get_json() == {'status': 'ok'}


def test_index(client):
    r = client.get('/')
    assert r.status_code in (200, 302)


def test_login_page(client):
    r = client.get('/auth/login')
    assert r.status_code == 200
