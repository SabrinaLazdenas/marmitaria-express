from fastapi import FastAPI
from api.controllers.pedido_controller import router as pedido_router
from api.database.conexao import conectar


app = FastAPI(
    title="Marmitaria Express API",
    description="API para gerenciamento de pedidos da Marmitaria Express",
    version="1.0.0"
)


@app.get("/")
def inicio():
    return {
        "mensagem": "API da Marmitaria Express funcionando!",
        "status": "online"
    }


@app.get("/teste-conexao")
def teste_conexao():
    conexao = conectar()
    conexao.close()

    return {
        "mensagem": "Conexão com o MySQL realizada com sucesso!"
    }


app.include_router(pedido_router)
