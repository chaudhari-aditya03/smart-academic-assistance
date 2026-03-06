import pytest
import json
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
import app as flask_app


@pytest.fixture
def client():
    flask_app.app.config['TESTING'] = True
    with flask_app.app.test_client() as client:
        yield client


def test_index(client):
    response = client.get('/')
    assert response.status_code == 200


def test_syllabus(client):
    response = client.get('/syllabus')
    assert response.status_code == 200


def test_syllabus_filter(client):
    response = client.get('/syllabus?subject=cs301')
    assert response.status_code == 200


def test_books(client):
    response = client.get('/books')
    assert response.status_code == 200


def test_papers(client):
    response = client.get('/papers')
    assert response.status_code == 200


def test_ai_assistant(client):
    response = client.get('/ai-assistant')
    assert response.status_code == 200


def test_ai_analysis(client):
    response = client.get('/ai-analysis')
    assert response.status_code == 200


def test_chat_hello(client):
    response = client.post('/api/chat',
                           data=json.dumps({'message': 'hello'}),
                           content_type='application/json')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'response' in data
    # Greeting should produce a welcome message
    assert len(data['response']) > 0
    assert any(word in data['response'].lower() for word in ['welcome', 'hello', 'help', 'assist'])


def test_chat_data_structure(client):
    response = client.post('/api/chat',
                           data=json.dumps({'message': 'data structure'}),
                           content_type='application/json')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'response' in data
    # DSA message should contain DSA-related content
    assert any(word in data['response'].lower() for word in ['data', 'algorithm', 'complexity', 'dsa'])


def test_chat_exam_papers(client):
    response = client.post('/api/chat',
                           data=json.dumps({'message': 'exam papers'}),
                           content_type='application/json')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'response' in data
    # Paper/exam message should reference past papers or exam preparation
    assert any(word in data['response'].lower() for word in ['paper', 'exam', 'question', 'past'])


def test_chat_books(client):
    response = client.post('/api/chat',
                           data=json.dumps({'message': 'recommend a textbook'}),
                           content_type='application/json')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'response' in data
    assert any(word in data['response'].lower() for word in ['book', 'reference', 'textbook'])


def test_chat_analysis(client):
    response = client.post('/api/chat',
                           data=json.dumps({'message': 'show me topic analysis'}),
                           content_type='application/json')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'response' in data
    assert any(word in data['response'].lower() for word in ['topic', 'important', 'analysis', 'high'])


def test_chat_os(client):
    response = client.post('/api/chat',
                           data=json.dumps({'message': 'operating system scheduling'}),
                           content_type='application/json')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'response' in data
    assert any(word in data['response'].lower() for word in ['operating', 'process', 'memory', 'cpu', 'scheduling'])


def test_chat_unknown(client):
    response = client.post('/api/chat',
                           data=json.dumps({'message': 'xyzzy random unknown query 12345'}),
                           content_type='application/json')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'response' in data
    # Default response should still be helpful
    assert len(data['response']) > 0
