
# Marmitaria Express — Sistema de Gerenciamento de Pedidos

import requests
from datetime import date

def main():
    PRECOS_MARMITAS = {
        "P": 15,
        "M": 18,
        "G": 22
    }

    pedidos = []

    while True:
        print("\n===== MARMITARIA EXPRESS =====")
        print("1 - Área do comprador")
        print("2 - Área do funcionário")
        print("3 - Encerrar o sistema")

        opmenu = input("Escolha uma opção: ").strip()

        # match/case seleciona uma opção do menu.
        # Esse recurso está disponível a partir do Python 3.10.
        match opmenu:

            case "1":
                # ÁREA DO COMPRADOR
                while True:
                    print("\n===== ÁREA DO COMPRADOR =====")
                    print("1 - Fazer pedido")
                    print("2 - Voltar ao menu principal")

                    opcao_comprador = input(
                        "Escolha uma opção: "
                    ).strip()

                    match opcao_comprador:

                        case "1":
                            # Solicita a quantidade de cada tamanho.
                            while True:
                                quantidades = {}

                                for tamanho in ("P", "M", "G"):
                                    while True:
                                        entrada = input(
                                            f"Quantidade de marmitas "
                                            f"{tamanho}: "
                                        ).strip()

                                        if entrada.isdigit():
                                            quantidade = int(entrada)

                                            if quantidade >= 0:
                                                break

                                        print(
                                            "Quantidade inválida! "
                                            "Digite um inteiro não negativo."
                                        )

                                    quantidades[tamanho] = quantidade

                                qtd_marmita = sum(
                                    quantidades.values()
                                )

                                if 1 <= qtd_marmita <= 10:
                                    break

                                print(
                                    "\nO pedido deve conter de 1 a 10 "
                                    "marmitas. Informe as quantidades "
                                    "novamente."
                                )

                            # Monta a lista de tamanhos e calcula os preços.
                            tamanhos = []
                            total_marmitas = 0
                            quantidade_g = quantidades["G"]

                            for tamanho, quantidade in quantidades.items():
                                for i in range(quantidade):
                                    tamanhos.append(tamanho)

                                total_marmitas += (
                                    quantidade * PRECOS_MARMITAS[tamanho]
                                )

                            # Valida a distância, aceitando ponto ou vírgula.
                            while True:
                                entrada_dist = input(
                                    "Qual a distância em km? "
                                ).strip().replace(",", ".")

                                valido = True
                                encontrou_digito = False
                                quantidade_pontos = 0

                                if entrada_dist == "":
                                    valido = False

                                for caractere in entrada_dist:
                                    if "0" <= caractere <= "9":
                                        encontrou_digito = True

                                    elif caractere == ".":
                                        quantidade_pontos += 1

                                        if quantidade_pontos > 1:
                                            valido = False

                                    else:
                                        valido = False

                                if not encontrou_digito:
                                    valido = False

                                if valido:
                                    distancia = float(entrada_dist)

                                    if distancia >= 0:
                                        break

                                print(
                                    "Distância inválida! Digite um número "
                                    "maior ou igual a zero."
                                )

                            # Envia o pedido para a API.
                            resposta = requests.post(
                                "http://127.0.0.1:8000/pedidos",
                                json={
                                    "quantidade_p": quantidades["P"],
                                    "quantidade_m": quantidades["M"],
                                    "quantidade_g": quantidades["G"],
                                    "distancia": distancia
                                }
                            )

                            # Verifica se o pedido foi cadastrado com sucesso.
                            if resposta.status_code == 200:
                                resultado = resposta.json()

                                retirada = distancia > 8
                                entrega = float(resultado["entrega"])
                                modalidade = resultado["modalidade"]
                                total_marmitas = float(resultado["preco_marmitas"])
                                total = float(resultado["total"])

                                print("\nPedido enviado para a API com sucesso!")

                            else:
                                print("\nErro ao cadastrar pedido na API.")
                                print(resposta.text)
                                continue

                            # Armazena todas as informações do pedido.
                            indice_pedido = resultado["id_pedido"]

                            pedido = {
                                "id": indice_pedido,
                                "quantidade": qtd_marmita,
                                "quantidades": quantidades,
                                "tamanhos": tamanhos,
                                "quantidade_g": quantidade_g,
                                "preco_marmitas": total_marmitas,
                                "distancia": distancia,
                                "entrega": entrega,
                                "retirada": retirada,
                                "modalidade": modalidade,
                                "total": total
                            }

                            pedidos.append(pedido)

                            # Exibe o resumo para o comprador.
                            print(
                                f"\n===== RESUMO DO PEDIDO "
                                f"#{indice_pedido} ====="
                            )
                            print(
                                f"Quantidade de marmitas: {qtd_marmita}"
                            )

                            print("\nQuantidade por tamanho:")

                            for tamanho in ("P", "M", "G"):
                                print(
                                    f"{tamanho}: "
                                    f"{quantidades[tamanho]}"
                                )

                            print("\nMarmitas:")

                            for tamanho in tamanhos:
                                print(
                                    f"Tamanho: {tamanho} - "
                                    f"R$ {PRECOS_MARMITAS[tamanho]:.2f}"
                                )

                            print(
                                f"\nPreço das marmitas: "
                                f"R$ {total_marmitas:.2f}"
                            )
                            print(f"Distância: {distancia:.2f} km")
                            print(f"Modalidade: {modalidade}")
                            print(f"Taxa de entrega: R$ {entrega:.2f}")
                            print(f"Total do pedido: R$ {total:.2f}")

                        case "2":
                            print("Voltando ao menu principal...")
                            break

                        case _:
                            print(
                                "Opção inválida! Digite 1 ou 2."
                            )

            case "2":
                # ÁREA DO FUNCIONÁRIO
                while True:
                    print("\n===== ÁREA DO FUNCIONÁRIO =====")
                    print("1 - Consultar pedidos registrados")
                    print("2 - Fechar o dia")
                    print("3 - Voltar ao menu principal")

                    opcao_funcionario = input(
                        "Escolha uma opção: "
                    ).strip()

                    match opcao_funcionario:

                        case "1":
                            # Consulta TODOS os pedidos registrados na API.
                            resposta = requests.get(
                                "http://127.0.0.1:8000/pedidos"
                            )

                            if resposta.status_code == 200:
                                pedidos_banco = resposta.json()

                                if len(pedidos_banco) == 0:
                                    print("\nNenhum pedido foi registrado.")
                                else:
                                    print("\n===== PEDIDOS REGISTRADOS =====")

                                    for pedido in pedidos_banco:
                                        print(f"\nPedido #{pedido['id_pedido']}")
                                        print(f"Quantidade: {pedido['quantidade']}")
                                        print("Quantidades por tamanho:")
                                        print(f"P: {pedido['quantidade_p']}")
                                        print(f"M: {pedido['quantidade_m']}")
                                        print(f"G: {pedido['quantidade_g']}")
                                        print(f"Valor das marmitas: R$ {float(pedido['preco_marmitas']):.2f}")
                                        print(f"Distância: {float(pedido['distancia']):.2f} km")
                                        print(f"Modalidade: {pedido['modalidade']}")
                                        print(f"Taxa de entrega: R$ {float(pedido['entrega']):.2f}")
                                        print(f"Total: R$ {float(pedido['total']):.2f}")

                            else:
                                print("\nErro ao consultar os pedidos na API.")
                                print(resposta.text)

                        case "2":
                            # Fecha o dia e apresenta os indicadores.
                            # Consulta somente os pedidos da data atual.
                            resposta = requests.get(
                                "http://127.0.0.1:8000/pedidos",
                                params={"data_pedido": date.today()}
                            )

                            if resposta.status_code == 200:
                                pedidos_banco = resposta.json()

                                if len(pedidos_banco) == 0:
                                    print("\nNenhum pedido foi registrado.")
                                    print("Quantidade de pedidos: 0")
                                    print("Total de marmitas vendidas: 0")
                                    print("Quantidade de marmitas G: 0")
                                    print("Faturamento total: R$ 0.00")
                                    print("Média por pedido: R$ 0.00")
                                    print("Maior pedido: R$ 0.00")

                                else:
                                    quantidade_pedidos = len(pedidos_banco)
                                    total_marmitas_vendidas = 0
                                    total_marmitas_g = 0
                                    faturamento = 0
                                    maior_pedido = pedidos_banco[0]

                                    for pedido in pedidos_banco:
                                        total_marmitas_vendidas += pedido["quantidade"]

                                        total_marmitas_g += pedido["quantidade_g"]

                                        faturamento += float(pedido["total"])

                                        if float(pedido["total"]) > float(maior_pedido["total"]):
                                            maior_pedido = pedido

                                    media_pedido = faturamento / quantidade_pedidos

                                    print("\n===== FECHAMENTO DO DIA =====")
                                    print(
                                        f"Quantidade de pedidos: "
                                        f"{quantidade_pedidos}"
                                    )
                                    print(
                                        f"Total de marmitas vendidas: "
                                        f"{total_marmitas_vendidas}"
                                    )
                                    print(
                                        f"Quantidade de marmitas G: "
                                        f"{total_marmitas_g}"
                                    )
                                    print(
                                        f"Faturamento total: "
                                        f"R$ {faturamento:.2f}"
                                    )
                                    print(
                                        f"Média por pedido: "
                                        f"R$ {media_pedido:.2f}"
                                    )
                                    print(
                                        f"Maior pedido: #{maior_pedido['id_pedido']} "
                                        f"- R$ {float(maior_pedido['total']):.2f}"
                                    )

                            else:
                                print("\nErro ao consultar os pedidos na API.")
                                print(resposta.text)

                        case "3":
                            print("Voltando ao menu principal...")
                            break

                        case _:
                            print(
                                "Opção inválida! Digite 1, 2 ou 3."
                            )

            case "3":
                print("Encerrando o sistema. Até logo!")
                break

            case _:
                print("Opção inválida! Digite 1, 2 ou 3.")


if __name__ == "__main__":
    main()


#python -m uvicorn api.main:app --reload