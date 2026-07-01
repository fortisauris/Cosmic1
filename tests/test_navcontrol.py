"""
Unit tests for the navcontrol module.
"""
import pytest
import sys
import os

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from navcontrol.pos.pos import app, POSITIONS


class TestPOS:
    """Test position functionality."""
    
    def test_positions_data(self):
        """Test that positions data is correctly defined."""
        assert isinstance(POSITIONS, dict)
        assert 'Zem' in POSITIONS
        assert 'Slnko' in POSITIONS
        assert 'Mesiac' in POSITIONS
        assert 'Mars' in POSITIONS
        assert POSITIONS['Zem'] == 420
        assert POSITIONS['Slnko'] == 152000000
        assert POSITIONS['Mesiac'] == 384000
        assert POSITIONS['Mars'] == 67000000
    
    def test_flask_app_creation(self):
        """Test that Flask app can be created."""
        assert app is not None
        assert hasattr(app, 'route')
    
    def test_position_endpoint(self):
        """Test the /pos endpoint."""
        with app.test_client() as client:
            response = client.get('/pos')
            assert response.status_code == 200
            assert response.is_json
            data = response.get_json()
            assert 'status' in data
            assert data['status'] == 'success'
            assert 'positions' in data
            assert isinstance(data['positions'], dict)
    
    def test_specific_position_endpoint_valid(self):
        """Test the /pos/<body> endpoint with valid body."""
        with app.test_client() as client:
            response = client.get('/pos/Zem')
            assert response.status_code == 200
            assert response.is_json
            data = response.get_json()
            assert 'body' in data
            assert data['body'] == 'Zem'
            assert 'distance_km' in data
            assert data['distance_km'] == 420
            assert 'distance_miles' in data
            assert abs(data['distance_miles'] - 260.98) < 0.01  # 420 * 0.621371
    
    def test_specific_position_endpoint_invalid(self):
        """Test the /pos/<body> endpoint with invalid body."""
        with app.test_client() as client:
            response = client.get('/pos/InvalidBody')
            assert response.status_code == 404
            assert response.is_json
            data = response.get_json()
            assert 'error' in data
            assert data['error'] == 'Body not found'
            assert 'available' in data
            assert isinstance(data['available'], list)
    
    def test_all_positions_endpoint(self):
        """Test that all positions are returned correctly."""
        with app.test_client() as client:
            response = client.get('/pos')
            data = response.get_json()
            positions = data['positions']
            
            # Check that all expected positions are present
            for body, distance in POSITIONS.items():
                assert body in positions
                assert f"{distance} km" in positions[body]