import json
import pytest
from fastapi.testclient import TestClient
from os.path import dirname, abspath, join
import sys

# Add parent directory to path to import main module
sys.path.insert(0, dirname(dirname(abspath(__file__))))

from main import app, data


@pytest.fixture
def client():
    """
    Fixture providing a FastAPI test client for making requests.
    
    Returns:
    TestClient: A test client instance for the FastAPI app.
    """
    return TestClient(app)


def test_get_cities_for_spain(client):
    """
    Test retrieving cities for Spain from the /countries/Spain endpoint.
    
    Verifies that the endpoint returns a successful response with a list
    of cities available in the weather data for Spain.
    
    Parameters:
    client (TestClient): The FastAPI test client fixture.
    """
    response = client.get("/countries/Spain")
    
    assert response.status_code == 200
    cities = response.json()
    
    # Verify response is a list
    assert isinstance(cities, list)
    
    # Verify it matches the data in weather.json
    expected_cities = list(data["Spain"].keys())
    assert cities == expected_cities
    assert len(cities) > 0


def test_monthly_average_spain(client):
    """
    Test retrieving monthly weather data for a specific Spanish city.
    
    Parameters:
    client (TestClient): The FastAPI test client fixture.
    """
    spain_cities = list(data["Spain"].keys())
    if spain_cities:
        city = spain_cities[0]
        months = list(data["Spain"][city].keys())
        if months:
            month = months[0]
            response = client.get(f"/countries/Spain/{city}/{month}")
            
            assert response.status_code == 200
            result = response.json()
            assert result == data["Spain"][city][month]
