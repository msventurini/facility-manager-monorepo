# coding=utf-8
from time import sleep

from controller import Controller
from model import ParkingFullnessReport


def menu() -> None:
    ctrl: Controller = Controller()

    while True:
        mostrar_estacionamento(ctrl)
        print("\n--- Sistema de Estacionamento ---")
        print("1. Estacionar veículo")
        print("2. Retirar veículo")
        print("3. Relatório")
        print("4. Sair")
        opcao: str = input("Escolha: ")

        if opcao == "1":
            tipo: str = input("Tipo (carro/moto/caminhao): ").lower()
            placa: str = input("Placa: ")
            modelo: str = input("Modelo: ")
            vaga = int(input("Número da vaga: "))
            try:
                animacao_entrada(ctrl, vaga)
                ctrl.estacionar_veiculo(tipo, placa, modelo, vaga)
                print(f"Veículo {placa} estacionado na vaga {vaga}.")
            except ValueError as e:
                print(e)

        elif opcao == "2":
            vaga = int(input("Número da vaga: "))
            horas = int(input("Horas estacionado: "))
            try:
                tarifa = ctrl.retirar_veiculo(vaga, horas)
                animacao_saida(ctrl, vaga)
                print(f"Veículo retirado. Tarifa: R$ {tarifa}")
            except ValueError as e:
                print(e)
            _: str = input("Enter p/ Menu")

        elif opcao == "3":
            rel: ParkingFullnessReport = ctrl.relatorio()
            vagas_ocupadas_template: str = f"Vagas ocupadas: {rel.occupied}"
            print(f"{vagas_ocupadas_template}, Vagas livres: {rel.available}")
            _ = input("Enter p/ Menu")

        elif opcao == "4":
            ctrl.salvar()
            print("Saindo... Histórico salvo.")
            break
        else:
            print("Opção inválida.")


def mostrar_estacionamento(ctrl: Controller) -> None:
    v = ctrl.obter_status_vagas()

    print(f"""\n\n\n\n\n\n\n\n\n\n
            01     02     03     04     05
            ┌───┐  ┌───┐  ┌───┐  ┌───┐  ┌───┐
            │{v[0]}│  │{v[1]}│  │{v[2]}│  │{v[3]}│  │{v[4]}│            Entrada
          ┌─┘   └──┘   └──┘   └──┘   └──┘   └──────────────────────
          │                                          
          └─┐   ┌──┐   ┌──┐   ┌──┐   ┌──┐   ┌──────┐
            │{v[5]}│  │{v[6]}│  │{v[7]}│  │{v[8]}│  │{v[9]}│      └───────────────
            └───┘  └───┘  └───┘  └───┘  └───┘             Saída
            06     07      08     09     10
            
        """)  # noqa: E501, W291, W293


def animacao_entrada(ctrl: Controller, numero_vaga: int) -> None:
    v = ctrl.estacionamento.atualiza_vagas()

    for pos in range(50, -1, -1):
        if pos == 1 and numero_vaga in [1, 6]:
            break
        if pos == 8 and numero_vaga in [2, 7]:
            break
        if pos == 15 and numero_vaga in [3, 8]:
            break
        if pos == 23 and numero_vaga in [4, 9]:
            break
        if pos == 28 and numero_vaga in [5, 10]:
            break
        print(f"""\n\n\n\n\n\n\n\n\n\n
            01     02     03     04     05
            ┌───┐  ┌───┐  ┌───┐  ┌───┐  ┌───┐
            │{v[0]}│  │{v[1]}│  │{v[2]}│  │{v[3]}│  │{v[4]}│            Entrada
          ┌─┘   └──┘   └──┘   └──┘   └──┘   └──────────────────────
          │  {" " * pos}🚗                                        
          └─┐   ┌──┐   ┌──┐   ┌──┐   ┌──┐   ┌──────┐
            │{v[5]}│  │{v[6]}│  │{v[7]}│  │{v[8]}│  │{v[9]}│      └───────────────
            └───┘  └───┘  └───┘  └───┘  └───┘             Saída
            06     07      08     09     10
            
        """)  # noqa: E501, W291, W293
        sleep(0.1)


def animacao_saida(ctrl: Controller, numero_vaga: int) -> None:
    v: list[str] = ctrl.estacionamento.atualiza_vagas()

    posicoes: dict[int, int] = {
        1: 1,
        2: 8,
        3: 15,
        4: 23,
        5: 28,
        6: 1,
        7: 8,
        8: 15,
        9: 23,
        10: 28,
    }

    inicio: int = posicoes[numero_vaga]

    for pos in range(inicio, 55):
        if pos < 42:
            print(f"""\n\n\n\n\n\n\n\n\n\n
            01     02     03     04     05
            ┌───┐  ┌───┐  ┌───┐  ┌───┐  ┌───┐
            │{v[0]}│  │{v[1]}│  │{v[2]}│  │{v[3]}│  │{v[4]}│            Entrada
          ┌─┘   └──┘   └──┘   └──┘   └──┘   └──────────────────────
          │  {" " * pos}🚗
          └─┐   ┌──┐   ┌──┐   ┌──┐   ┌──┐   ┌──────┐
            │{v[5]}│  │{v[6]}│  │{v[7]}│  │{v[8]}│  │{v[9]}│      └───────────────
            └───┘  └───┘  └───┘  └───┘  └───┘             Saída
            06     07      08     09     10

        """)  # noqa: E501
        else:
            print(f"""\n\n\n\n\n\n\n\n\n\n
            01     02     03     04     05
            ┌───┐  ┌───┐  ┌───┐  ┌───┐  ┌───┐
            │{v[0]}│  │{v[1]}│  │{v[2]}│  │{v[3]}│  │{v[4]}│            Entrada
          ┌─┘   └──┘   └──┘   └──┘   └──┘   └──────────────────────
          │  
          └─┐   ┌──┐   ┌──┐   ┌──┐   ┌──┐   ┌──────┐ {" " * (pos - 40)}🚗
            │{v[5]}│  │{v[6]}│  │{v[7]}│  │{v[8]}│  │{v[9]}│      └───────────────
            └───┘  └───┘  └───┘  └───┘  └───┘             Saída
            06     07      08     09     10

        """)  # noqa: E501, W291

        sleep(0.1)
