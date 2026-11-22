from sqlalchemy import text
from database import engine, SessionLocal

def test_connection():
    print("Попытка подключения к БД...")
    try:
        # Проверка на уровне движка (Engine)
        with engine.connect() as conn:
            result = conn.execute(text("SELECT version()"))
            print("✅ Движок (Engine) подключен успешно!")
            print(f"Версия БД: {result.scalar()}")

        # Проверка на уровне сессии (Session)
        with SessionLocal() as session:
            session.execute(text("SELECT 1"))
            print("✅ Сессия (Session) работает корректно!")
            
    except Exception as e:
        print(f"❌ Ошибка подключения: {e}")

if __name__ == "__main__":
    test_connection()