from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_country_cities_spain():
    response = client.get("/countries/Spain/cities")
    assert response.status_code == 200
    assert response.json() == ["Seville"]
