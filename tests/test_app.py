import pytest
from src.main import app

@pytest.fixture
def client():
    # Testing kosam application ni prepare chestundi
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home_page(client):
    """Home page correct ga load avthunda leda ani test"""
    response = client.get('/')
    assert response.status_code == 200
    assert b"DevSecOps-Practice-API" in response.data

def test_api_check_missing_param(client):
    """IP parameter lekunda request pampithe error ravali"""
    # Scan endpoint ni IP lekunda call chesthunnam
    response = client.get('/api/check')
    # Mana app lo error handling lekapothe idi fail avvochu (Good for practice!)
    assert response.status_code == 500