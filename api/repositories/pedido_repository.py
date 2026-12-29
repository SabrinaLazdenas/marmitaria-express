#Responsabilidade: Realiza as operações no banco de dados.

from datetime import date

from api.database.conexao import conectar
from api.schemas.pedido import Pedido


# Consulta os pedidos cadastrados
def listar_pedidos(data_pedido: date = None):
    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)

    try:
        if data_pedido:
            cursor.execute(
                "SELECT * FROM pedidos WHERE DATE(data_pedido) = %s",
                (data_pedido,)
            )
        else:
            cursor.execute("SELECT * FROM pedidos")

        pedidos = cursor.fetchall()

        return pedidos

    finally:
        cursor.close()
        conexao.close()


# Cadastra um novo pedido no banco de dados
def cadastrar_pedido(pedido: Pedido, resultado: dict):
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO pedidos (
                quantidade,
                quantidade_p,
                quantidade_m,
                quantidade_g,
                preco_marmitas,
                distancia,
                entrega,
                modalidade,
                total
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """,
            (
                resultado["quantidade"],
                pedido.quantidade_p,
                pedido.quantidade_m,
                pedido.quantidade_g,
                resultado["preco_marmitas"],
                resultado["distancia"],
                resultado["entrega"],
                resultado["modalidade"],
                resultado["total"]
            )
        )

        conexao.commit()

        return cursor.lastrowid

    finally:
        cursor.close()
        conexao.close()
