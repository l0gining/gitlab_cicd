import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home(client):
    """Test the home page"""
    rv = client.get('/')
    assert b'Welcome' in rv.data
    assert rv.status_code == 200

def test_add(client):
    """Test the addition endpoint"""
    rv = client.get('/add?a=5&b=3')
    assert rv.status_code == 200
    json_data = rv.get_json()
    assert json_data['sum'] == 8
