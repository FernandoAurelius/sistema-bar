from sqlmodel import SQLModel

from .config import SQLITE_FILE_NAME, CONNECT_ARGS
from sqlalchemy import create_engine

from . import models

SQLITE_FILE_URL = f"sqlite:///{SQLITE_FILE_NAME}"

engine = create_engine(SQLITE_FILE_URL, echo=True, connect_args=CONNECT_ARGS)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)
