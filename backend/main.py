from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
#classe que define a matéria 
class Materia(BaseModel):
    nome: str
    professor: str

#lista provisória na memória 
materias_salvas = [] 

#rota 1  - página inicial
@app.get("/")
def inicio():
    return {"mensagem": "StudyOS online"}
#nova rota: matérias 

@app.post("/materias")
def criar_materia(materia: Materia):
    materias_salvas.append(materia)
    return {"mensagem": "Matéria criada com sucesso", "materia": materia}

@app.get("/materias")
def listar_materias():
    return materias_salvas