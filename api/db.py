import os
from pathlib import Path
from dotenv import load_dotenv
from sqlmodel import Field, Session, SQLModel, create_engine
from datetime import datetime, timezone

PASTA= Path(__file__).resolve().parent
load_dotenv(PASTA / '.env')
DATABASE_URL = os.getenv('DATABASE_URL', f'sqlite:///{(PASTA / "caderno.db").as_posix()}')
engine = create_engine(DATABASE_URL)

class MateriaCriar(SQLModel):
    nome: str = Field(min_length=1, max_length=60)


class Materia(MateriaCriar, table=True):
    id: int | None = Field(default=None, primary_key=True)
    nome: str = Field(max_length=60, unique=True)

class NotaBase(SQLModel):
    titulo: str = Field(min_length=1, max_length=120)
    texto: str = Field(min_length=1, max_length=20000)
    materia_id: int | None = Field(default=None, foreign_key='materia.id')

class Nota(NotaBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    criada_em: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    fixada: bool = Field(default=False, sa_column_kwargs={'server_default': '0'})

class NotaCriar(NotaBase):
    pass


class NotaAtualizar(SQLModel):
    titulo: str | None = Field(default=None, min_length=1, max_length=120)
    texto: str | None = Field(default=None, min_length=1, max_length=20000)
    materia_id: int | None = None


class NotaPublica(NotaBase):
    id: int
    criada_em: datetime

def criar_tabelas():
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session