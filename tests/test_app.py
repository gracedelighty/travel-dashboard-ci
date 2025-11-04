import sys
import os
import pytest

# Ensure parent directory (where app.py is) is in Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app

def test_home_page():
    tester = app.test_client()
    response = tester.get('/')
    assert response.status_code == 200
    assert b'Travel Dashboard Registration' in response.data

def test_registration_submission():
    tester = app.test_client()
    response = tester.post('/', data=dict(
        name='Grace',
        email='grace@example.com',
        destination='Goa'
    ))
    assert b'Thank you, Grace!' in response.data

