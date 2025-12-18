from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

import models, schemas
from database import engine, SessionLocal

# Cria as tabelas no banco automaticamente ao iniciar
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# --- Injeção de Dependência ---
# Função que cria uma sessão do banco para a requisição e fecha depois
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- Rotas (Endpoints) ---

# 1. CREATE (POST)
@app.post("/tarefas/", response_model=schemas.TarefaResponse, status_code=status.HTTP_201_CREATED)
def criar_tarefa(tarefa: schemas.TarefaCreate, db: Session = Depends(get_db)):
    # Converte o DTO (schema) para Entity (model)
    nova_tarefa = models.Tarefa(**tarefa.model_dump()) 
    
    db.add(nova_tarefa)
    db.commit()
    db.refresh(nova_tarefa) # Recarrega o objeto com o ID gerado pelo banco
    return nova_tarefa

# 2. READ ALL (GET)
@app.get("/tarefas/", response_model=List[schemas.TarefaResponse])
def listar_tarefas(db: Session = Depends(get_db)):
    return db.query(models.Tarefa).all()

# 3. READ ONE (GET)
@app.get("/tarefas/{tarefa_id}", response_model=schemas.TarefaResponse)
def ler_tarefa(tarefa_id: int, db: Session = Depends(get_db)):
    tarefa = db.query(models.Tarefa).filter(models.Tarefa.id == tarefa_id).first()
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return tarefa

# 4. UPDATE (PUT)
@app.put("/tarefas/{tarefa_id}", response_model=schemas.TarefaResponse)
def atualizar_tarefa(tarefa_id: int, tarefa_atualizada: schemas.TarefaCreate, db: Session = Depends(get_db)):
    tarefa_existente = db.query(models.Tarefa).filter(models.Tarefa.id == tarefa_id).first()
    
    if tarefa_existente is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")

    # Atualiza os campos
    tarefa_existente.titulo = tarefa_atualizada.titulo
    tarefa_existente.descricao = tarefa_atualizada.descricao
    tarefa_existente.concluida = tarefa_atualizada.concluida
    
    db.commit()
    db.refresh(tarefa_existente)
    return tarefa_existente

# 5. DELETE (DELETE)
@app.delete("/tarefas/{tarefa_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_tarefa(tarefa_id: int, db: Session = Depends(get_db)):
    tarefa = db.query(models.Tarefa).filter(models.Tarefa.id == tarefa_id).first()
    
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    
    db.delete(tarefa)
    db.commit()
    return None # 204 não retorna corpo