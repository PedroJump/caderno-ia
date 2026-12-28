from fastapi import FastAPI, HTTPException
from pathlib import Path
from caderno.armazenamento import carregar, salvar
from pydantic import BaseModel, Field
from caderno.notas import adicionar, remover
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)
ARQUIVO = Path(__file__).resolve().parent.parent / "notas.json"
class NotaNova(BaseModel):
    titulo: str = Field(min_length=1, max_length=120)
    texto: str = Field(min_length=1, max_length=20000)
    materia: str | None = None
    tags: list[str] = Field(default_factory=list)
class NotaEdicao(BaseModel):
    titulo: str | None = Field(default=None, min_length=1, max_length=120)
    texto: str | None = None
    materia: str | None = None
    tags: list[str] | None = None

@app.get("/saude")
def status():
  return {"status": "ok"}

@app.get("/notas")
def listas_notas(materia: str | None = None, limite: int = 50):
    notas = carregar(ARQUIVO)
    if materia is not None:
        notas = [nota for nota in notas if nota.get("materia") == materia]
    return notas[:limite]

@app.get("/notas/{id}")
def buscar_nota(id: int):
  for nota in carregar(ARQUIVO):
    if nota["id"] == id:
      return nota
  raise HTTPException(status_code=404, detail="Nota não encontrada")
        
@app.post("/notas", status_code=201)
def criar_nota(dados: NotaNova):
    notas = carregar(ARQUIVO)
    nova = adicionar(notas, dados.texto, ", ".join(dados.tags))
    if nova is None:
        raise HTTPException(status_code=422, detail="O texto é obrigatório")
    nova["titulo"] = dados.titulo
    nova["materia"] = dados.materia
    salvar(ARQUIVO, notas)
    return nova

@app.patch("/notas/{id}")
def editar_nota(id: int, dados: NotaEdicao):
    notas = carregar(ARQUIVO)
    for nota in notas:
        if nota["id"] == id:
            if dados.texto is not None:
                nota["texto"] = dados.texto
            if dados.tags is not None:
                nota["tags"] = dados.tags
            if dados.titulo is not None:
                nota["titulo"] = dados.titulo
            if dados.materia is not None:
                nota["materia"] = dados.materia
            salvar(ARQUIVO, notas)
            return nota
    raise HTTPException(status_code=404, detail="Nota não encontrada")
@app.delete("/notas/{id}", status_code=204)
def excluir_nota(id: int):
  notas = carregar(ARQUIVO)
  if not remover(notas, id):
    raise HTTPException(status_code=404, detail="Nota não encontrada")
  salvar(ARQUIVO, notas)