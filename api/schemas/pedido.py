#Responsabilidade: definir e validar a estrutura dos dados.

from pydantic import BaseModel, Field
from decimal import Decimal


class Pedido(BaseModel):
    quantidade_p: int = Field(ge=0)
    quantidade_m: int = Field(ge=0)
    quantidade_g: int = Field(ge=0)
    distancia: Decimal = Field(ge=0)
