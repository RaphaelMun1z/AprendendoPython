# 📋 Gerenciador de Tarefas API

Uma API RESTful simples para gerenciamento de tarefas (CRUD), desenvolvida para estudo de **FastAPI** e integração com **PostgreSQL**.

Este projeto demonstra a estrutura de microsserviços em Python utilizando boas práticas de separação de responsabilidades (Controller, Service, Repository, DTOs).

## 🚀 Tecnologias Utilizadas

* **Linguagem:** Python 3.10+
* **Framework Web:** FastAPI (Alta performance, validação automática)
* **ORM:** SQLAlchemy (Abstração do banco de dados)
* **Validação/DTOs:** Pydantic
* **Banco de Dados:** PostgreSQL (via Docker)
* **Servidor:** Uvicorn (ASGI)
* **Driver:** Psycopg2-binary

---

## ⚙️ Pré-requisitos

* Python instalado.
* Docker e Docker Compose instalados.

## 🛠️ Como Rodar o Projeto

### 1. Configurar o Banco de Dados (Docker)
O projeto utiliza PostgreSQL em container. Devido a possíveis conflitos de porta no Windows, este projeto mapeia o banco para a porta **5433**.

No terminal, na raiz do projeto:

```bash
docker-compose up -d