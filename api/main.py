from contextlib import asynccontextmanager
from typing import Annotated
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session, select
from api.db import (
    Materia, MateriaCriar, Nota, NotaCriar, NotaAtualizar,
    NotaPublica, criar_tabelas, get_session
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    yield

app = FastAPI(lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=['http://localhost:5173'],
    allow_methods=['*'],
    allow_headers=['*'],
)

SessaoDep = Annotated[Session, Depends(get_session)]

@app.get('/saude')
def status():
    return {'status': 'ok'}


@app.post('/materias', status_code=201)
def criar_materia(dados: MateriaCriar, session: SessaoDep):
    if session.exec(select(Materia).where(Materia.nome == dados.nome)).first():
        raise HTTPException(status_code=409, detail='Matéria já existe')
    materia = Materia.model_validate(dados)
    session.add(materia)
    session.commit()
    session.refresh(materia)
    return materia

@app.get('/materias')
def listar_materias(session: SessaoDep):
    return list(session.exec(select(Materia).order_by(Materia.nome)).all())

def conferir_materia(session: Session, materia_id: int | None):
    if materia_id is not None and session.get(Materia, materia_id) is None:
        raise HTTPException(status_code=422, detail='Matéria não existe')

@app.post('/notas', status_code=201)
def criar_nota(dados: NotaCriar, session: SessaoDep) -> NotaPublica:
    if not dados.titulo.strip():
      raise HTTPException(status_code=422, detail='O título é obrigatório')
    conferir_materia(session, dados.materia_id)
    nota = Nota.model_validate(dados)
    session.add(nota)
    session.commit()
    session.refresh(nota)
    return nota

@app.get('/notas')
def listar_notas(session: SessaoDep, materia_id: int | None = None, limite: int = 50) -> list[NotaPublica]:
    consulta = select(Nota).order_by(Nota.criada_em.desc()).limit(limite)
    if materia_id is not None:
        consulta = consulta.where(Nota.materia_id == materia_id)
    return list(session.exec(consulta).all())

def buscar_ou_404(session: Session, nota_id: int) -> Nota:
    nota = session.get(Nota, nota_id)
    if nota is None:
        raise HTTPException(status_code=404, detail='Nota não encontrada')
    return nota


@app.get('/notas/{nota_id}')
def obter_nota(nota_id: int, session: SessaoDep) -> NotaPublica:
    return buscar_ou_404(session, nota_id)

@app.patch('/notas/{nota_id}')
def editar_nota(nota_id: int, dados: NotaAtualizar, session: SessaoDep) -> NotaPublica:
    nota = buscar_ou_404(session, nota_id)
    mudancas = dados.model_dump(exclude_unset=True, exclude_none=True)
    conferir_materia(session, mudancas.get('materia_id'))
    nota.sqlmodel_update(mudancas)
    session.add(nota)
    session.commit()
    session.refresh(nota)
    return nota

@app.delete('/notas/{nota_id}', status_code=204)
def excluir_nota(nota_id: int, session: SessaoDep):
    nota = buscar_ou_404(session, nota_id)
    session.delete(nota)
    session.commit()