from enum import Enum
from sqlalchemy import Numeric, Enum as SAEnum
from sqlmodel import Field, SQLModel, Column
from uuid import UUID, uuid4
from decimal import Decimal

class Nivel(str, Enum):
    HOMEM: str = "Homem"
    CUIUDO: str = "Cuiudo"
    CUIUDO_MASTER: str = "Cuiudo Master"
    MACIO: str = "Macio"
    VELHO_DA_CORONA: str = "Velho da Corona"
    HOMEM_MOCA: str = "Homem mais moça que muita moça"
    GAROTO: str = "Garoto"

class Bebida(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)
    rotulo: str
    preco: Decimal = Field(
        sa_column=Numeric(10, 2),
        description="Preço de produto com duas casas decimais"
    )
    nivel: Nivel = Field(
        sa_column=SAEnum(Nivel, native_enum=False)
    )
