#Responsabilidade: receber e direcionar as requisições - request e response.

from fastapi import APIRouter, HTTPException
from datetime import date

from api.schemas.pedido import Pedido
from api.services.pedido_service import calcular_pedido
from api.repositories.pedido_repository import (
    listar_pedidos as buscar_pedidos,
    cadastrar_pedido as salvar_pedido
)

router = APIRouter()


@router.get("/pedidos")
def listar_pedidos(data_pedido: date = None):
    return buscar_pedidos(data_pedido)

@router.post("/pedidos")
def cadastrar_pedido(pedido: Pedido):
    try:
        resultado = calcular_pedido(pedido)

        id_pedido = salvar_pedido(pedido, resultado)

        resultado["id_pedido"] = id_pedido

        return resultado

    except ValueError as erro:
        raise HTTPException(
            status_code=400,
            detail=str(erro)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Erro interno ao cadastrar o pedido."
        )