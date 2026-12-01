from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get('/api/health')
    assert response.status_code == 200
    assert response.json()['status'] == 'online'

def test_invalid_dataset_does_not_load_models():
    response = client.post('/api/predict', data={'dataset': 'unknown'}, files={'file': ('test.wav', b'dummy', 'audio/wav')})
    assert response.status_code == 422

def test_invalid_extension_does_not_load_models():
    response = client.post('/api/predict', data={'dataset': 'urban'}, files={'file': ('test.exe', b'dummy', 'application/octet-stream')})
    assert response.status_code == 415
