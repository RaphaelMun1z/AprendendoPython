from pydantic import BaseModel

# Schema Base (campos comuns)
class TarefaBase(BaseModel):
    titulo: str
    descricao: str | None = None # O pipe | significa "OU", ou seja, opcional
    concluida: bool = False

# Schema para Criação (Input)
class TarefaCreate(TarefaBase):
    pass 

# Schema para Resposta (Output - Inclui o ID)
class TarefaResponse(TarefaBase):
    id: int

    # Essa configuração permite que o Pydantic leia dados de objetos ORM (SQLAlchemy)
    # e não apenas de dicionários (JSON).
    class Config:
        from_attributes = True