from fastapi import FastAPI
from pydantic import BaseModel

# 1. Inicializa o App (Equivalente ao @SpringBootApplication)
app = FastAPI()

# 2. Criação de um DTO (Equivalente a uma classe POJO/Record no Java)
# O Pydantic valida os tipos automaticamente (String, Float, etc)
class Produto(BaseModel):
    nome: str
    preco: float
    em_estoque: bool = True  # Valor default

# 3. Endpoint GET (Equivalente ao @GetMapping)
@app.get("/")
def home():
    return {"mensagem": "API está rodando!", "status": "OK"}

# 4. Endpoint POST com Request Body (Equivalente ao @PostMapping + @RequestBody)
@app.post("/calcular-imposto")
def calcular(produto: Produto):
    # Lógica simples
    imposto = produto.preco * 0.10
    total = produto.preco + imposto
    
    # O retorno é um Dicionário, que o FastAPI converte para JSON automaticamente
    return {
        "produto": produto.nome,
        "preco_original": produto.preco,
        "imposto": imposto,
        "preco_final": total
    }