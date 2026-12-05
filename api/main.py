
from fastapi import FastAPI
import mysql.connector
import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from decimal import Decimal
from datetime import date

# Carrega as configurações do arquivo .env
load_dotenv()


# Modelo dos dados de um pedido
class Pedido(BaseModel):
    quantidade_p: int = Field(ge=0)
    quantidade_m: int = Field(ge=0)
    quantidade_g: int = Field(ge=0)
    distancia: Decimal = Field(ge=0)


# Função para validar a quantidade de marmitas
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


# Função para calcular os valores do pedido
def calcular_pedido(pedido: Pedido):
    quantidade_total = validar_quantidade(pedido)

    precos = {
        "P": Decimal("15.00"),
        "M": Decimal("18.00"),
        "G": Decimal("22.00")
    }

    # Calcula o preço das marmitas
    preco_marmitas = (
        pedido.quantidade_p * precos["P"] +
        pedido.quantidade_m * precos["M"] +
        pedido.quantidade_g * precos["G"]
    )

    # Calcula o frete conforme as regras do projeto original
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

    # Calcula o valor total do pedido
    total = preco_marmitas + entrega

    return {
        "quantidade": quantidade_total,
        "preco_marmitas": preco_marmitas,
        "distancia": pedido.distancia,
        "entrega": entrega,
        "modalidade": modalidade,
        "total": total
    }


# Função para conectar ao MySQL
def conectar():
    conexao = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    return conexao


# Criando a aplicação da API
app = FastAPI(
    title="Marmitaria Express API",
    description="API para gerenciamento de pedidos da Marmitaria Express",
    version="1.0.0"
)


# Rota inicial
@app.get("/")
def inicio():
    return {
        "mensagem": "API da Marmitaria Express funcionando!",
        "status": "online"
    }


# Rota para testar a conexão com o MySQL
@app.get("/teste-conexao")
def teste_conexao():
    conexao = conectar()

    conexao.close()

    return {
        "mensagem": "Conexão com o MySQL realizada com sucesso!"
    }


# Rota para listar os pedidos cadastrados
@app.get("/pedidos")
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



# Rota para cadastrar um novo pedido
@app.post("/pedidos")
def cadastrar_pedido(pedido: Pedido):
    # Calcula os valores do pedido
    resultado = calcular_pedido(pedido)

    # Abre a conexão com o MySQL
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        # Insere os dados do pedido no banco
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

        # Confirma a gravação no banco de dados
        conexao.commit()

        # Recupera o ID gerado pelo MySQL
        id_pedido = cursor.lastrowid

        # Adiciona o ID ao resultado
        resultado["id_pedido"] = id_pedido

        return resultado

    finally:
        # Fecha o cursor e a conexão
        cursor.close()
        conexao.close()
