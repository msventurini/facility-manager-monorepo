
from model import Caminhao, Carro, Estacionamento, Moto
from model.state_data.parking_fullness_report import ParkingFullnessReport
from repository.estacionamento_repository import EstacionamentoRepository


class Controller:
    # "Isto também modifica porque agora temos o repository. "
    # def __init__(self):
    #     self.estacionamento = Estacionamento()

    def __init__(self):
        self.repository = EstacionamentoRepository()
        self.estacionamento = Estacionamento()
        self.repository.carregar(self.estacionamento)

    def estacionar_veiculo(
            self,
            tipo: str,
            placa: str,
            modelo: str,
            vaga: int
        ) -> None:
        if tipo == "carro":
            veiculo = Carro(placa, modelo)
        elif tipo == "moto":
            veiculo = Moto(placa, modelo)
        elif tipo == "caminhao":
            veiculo = Caminhao(placa, modelo)
        else:
            raise ValueError("Tipo inválido")
        self.estacionamento.estacionar(veiculo, vaga)

    def retirar_veiculo(self, vaga: int, horas: int) -> float:
        return self.estacionamento.retirar(vaga, horas)

    def relatorio(self) -> ParkingFullnessReport:
        return self.estacionamento.relatorio()

    def salvar(self) -> None:
        self.repository.salvar(self.estacionamento)
        # self.estacionamento.salvar_historico()    # isso sai fora

    # def mostra_estacionamento(self) -> None:
    #     self.estacionamento.estacionado()

    def obter_status_vagas(self) -> list[str]:
        return self.estacionamento.atualiza_vagas()
