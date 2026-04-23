from fastapi import APIRouter
from sqlmodel import Session, select
from ..models import Bebida

from ..db import engine

router = APIRouter()

@router.get("/")
def listar_bebidas():
    with Session(engine) as session:
        bebidas = session.exec(select(Bebida)).all()
        return bebidas

@router.post("/")
def criar_bebida(bebida: Bebida):
    with Session(engine) as session:
        session.add(bebida)
        session.commit()
        session.refresh(bebida)
        return bebida
