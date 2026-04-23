from fastapi import FastAPI

from .db import create_db_and_tables

from .config import CURR_VER

from .routes import bebida

app = FastAPI(title="API do Bar", version=CURR_VER)

app.include_router(
    bebida.router,
    prefix="/bebidas",
    tags=["Bebidas"]
)

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

@app.get("/")
def root():
    return {
        "healthy": True
    }
