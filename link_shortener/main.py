from contextlib import asynccontextmanager
from fastapi import FastAPI
from sqlmodel import SQLModel

from link_shortener.database import engine
from link_shortener.links import Link

@asynccontextmanager
async def lifespan(app: FastAPI):
    # проверка создания таблицы
    print("Создаем таблицы")
    SQLModel.metadata.create_all(bind=engine)
    print("Таблицы созданы")
    # здесь так же вероятно!, можно проверить подключение приложенияк БД
    # как до этого запускал с помощью скрипта test.db
    yield
    engine.dispose()

app = FastAPI(lifespan=lifespan)
