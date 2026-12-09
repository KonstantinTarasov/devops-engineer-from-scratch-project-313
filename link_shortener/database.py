import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# URL для подключения к PostgreSQL, перенесли в .env

# загружаем переменные из .env
load_dotenv()

db_url = os.getenv("DATABASE_URL")

# Создаем движок SQLAlchemy
engine = create_engine(db_url)

# делаем через sql

# Создаем фабрику сессий для взаимодействия с БД
# SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Базовый класс для моделей
# Base = declarative_base()

# def get_db():
#    db = SessionLocal()
#    try:
#        yield db
#    finally:
#        db.close()