#Responsabilidade: Executar as regras do sistema de marmitas.

from decimal import Decimal
from api.schemas.pedido import Pedido


# Valida a quantidade de marmitas
def validar_quantidade(pedido: Pedido):
    quantidade_total = (
        pedido.quantidade_p +
        pedido.quantidade_m +
        pedido.quantidade_g
    )

    if quantidade_total < 1 or quantidade_total > 10:
        raise ValueError(
            "O pedido deve conter de 1 a 10 marmitas."
        )

    return quantidade_total


# Calcula os valores do pedido
def calcular_pedido(pedido: Pedido):
    quantidade_total = validar_quantidade(pedido)

    precos = {
        "P": Decimal("15.00"),
        "M": Decimal("18.00"),
        "G": Decimal("22.00")
    }

    preco_marmitas = (
        pedido.quantidade_p * precos["P"] +
        pedido.quantidade_m * precos["M"] +
        pedido.quantidade_g * precos["G"]
    )

    if pedido.distancia > 8:
        entrega = Decimal("0.00")
        modalidade = "Retirada no local"

    elif preco_marmitas >= Decimal("80.00"):
        entrega = Decimal("0.00")
        modalidade = "Entrega com frete grátis"

    elif pedido.distancia <= 2:
        entrega = Decimal("0.00")
        modalidade = "Entrega grátis"

    elif pedido.distancia <= 5:
        entrega = Decimal("5.00")
        modalidade = "Entrega"

    else:
        entrega = Decimal("8.00")
        modalidade = "Entrega"

    total = preco_marmitas + entrega

    return {
        "quantidade": quantidade_total,
        "preco_marmitas": preco_marmitas,
        "distancia": pedido.distancia,
        "entrega": entrega,
        "modalidade": modalidade,
        "total": total
    }
