from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# URL для подключения к PostgreSQL
DATABASE_URL = "postgresql://konst:MyStrongPass123@localhost:5432/link_shortener"

# Создаем движок SQLAlchemy
engine = create_engine(DATABASE_URL)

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