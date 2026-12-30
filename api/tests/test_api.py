import os
os.environ['DATABASE_URL'] = 'sqlite://'

import pytest
from fastapi.testclient import TestClient
from sqlmodel import SQLModel, Session, create_engine
from sqlalchemy.pool import StaticPool
from api.main import app
from api.db import get_session


@pytest.fixture
def client():
    engine = create_engine(
        'sqlite://',
        connect_args={'check_same_thread': False},
        poolclass=StaticPool
    )
    SQLModel.metadata.create_all(engine)

    def sessao_teste():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = sessao_teste
    try:
        with TestClient(app) as c:
            yield c
    finally:
        app.dependency_overrides.clear()
        engine.dispose()


def test_saude(client):
    resposta = client.get('/saude')
    assert resposta.status_code == 200
    assert resposta.json() == {'status': 'ok'}


def test_nota_inexistente(client):
    resposta = client.get('/notas/999')
    assert resposta.status_code == 404

def criar_nota_teste(client):
    resposta = client.post('/notas', json={
        'titulo': 'Biologia',
        'texto': 'Fotossíntese'
    })
    assert resposta.status_code == 201
    return resposta.json()


def test_criar_nota(client):
    nota = criar_nota_teste(client)
    assert nota['titulo'] == 'Biologia'


def test_criar_nota_sem_titulo(client):
    resposta = client.post('/notas', json={'texto': 'Teste'})
    assert resposta.status_code == 422


def test_listar_notas(client):
    nota = criar_nota_teste(client)
    resposta = client.get('/notas')
    assert resposta.status_code == 200
    assert resposta.json()[0]['id'] == nota['id']


def test_listar_limite_invalido(client):
    assert client.get('/notas?limite=abc').status_code == 422


def test_buscar_nota(client):
    nota = criar_nota_teste(client)
    resposta = client.get(f"/notas/{nota['id']}")
    assert resposta.status_code == 200
    assert resposta.json()['texto'] == 'Fotossíntese'


def test_editar_nota(client):
    nota = criar_nota_teste(client)
    resposta = client.patch(f"/notas/{nota['id']}", json={'titulo': 'Ciências'})
    assert resposta.status_code == 200
    assert resposta.json()['titulo'] == 'Ciências'


def test_editar_nota_inexistente(client):
    assert client.patch('/notas/999', json={'titulo': 'Teste'}).status_code == 404


def test_excluir_nota(client):
    nota = criar_nota_teste(client)
    url = f"/notas/{nota['id']}"
    assert client.delete(url).status_code == 204
    assert client.get(url).status_code == 404


def test_excluir_nota_inexistente(client):
    assert client.delete('/notas/999').status_code == 404

def test_titulo_so_espacos(client):
    resposta = client.post('/notas', json={
        'titulo': '   ',
        'texto': 'Teste'
    })
    assert resposta.status_code == 422