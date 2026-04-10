from fastapi import FastAPI
from app.api.auth import router as auth_router
from app.database import engine, Base

# Создаем таблицы в БД (на этапе разработки, позже заменим на Alembic)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Ally API")

app.include_router(auth_router)

@app.get("/")
def root():
     return {"message": "Welcome to Ally API"}
