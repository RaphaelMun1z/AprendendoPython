from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 1. Nova String de Conexão
# Formato: postgresql://USUARIO:SENHA@HOST:PORTA/NOME_DO_BANCO
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:password@127.0.0.1:5433/app_tarefas"

# 2. Engine Limpa
# Removemos o connect_args={"check_same_thread": False} pois o Postgres lida bem com threads
engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()