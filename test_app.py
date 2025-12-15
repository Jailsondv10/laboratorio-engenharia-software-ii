import pytest
from app import app, db, Tarefa

@pytest.fixture
def client():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            yield client
            db.drop_all()

def test_pagina_inicial_abre(client):
    response = client.get('/')
    assert response.status_code == 200

def test_adicionar_tarefa(client):
    response = client.post('/adicionar', data={'titulo': 'Estudar Flask'}, follow_redirects=True)
    assert response.status_code == 200

    tarefa = Tarefa.query.first()
    assert tarefa.titulo == 'Estudar Flask'
    assert tarefa.concluida is False
