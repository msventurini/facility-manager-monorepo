

from model.abstract_classes.veiculo import Veiculo
from model.facility_components.vaga import Vaga
from model.state_data.history_log import HistoryLog
from model.state_data.parking_fullness_report import (
    ParkingFullnessReport,
)


class Estacionamento:
    def __init__(self, total_vagas: int =10) -> None:
        self.vagas: list[Vaga] = [Vaga(i+1) for i in range(total_vagas)]

        self.historico: list[HistoryLog] = []
        # print([vaga.ocupada for vaga in self.vagas])
        # for vaga in self.vagas:
        #     vaga._ocupada = False
        #     vaga._veiculo = None
        #     exit(0)


    # def historico(self)-> list[HistoryLog]:
    #     return self.historico

    def estacionar(self, veiculo: Veiculo, numero_vaga: int) -> None:
        vaga: Vaga = self.vagas[numero_vaga - 1]
        vaga.ocupar(veiculo)
        log: HistoryLog = HistoryLog(
            action="entrada",
            car_plate=veiculo.placa
        )
        self.historico.append(log)

    def retirar(self, numero_vaga: int, horas: int) -> float:
        vaga: Vaga = self.vagas[numero_vaga - 1]
        veiculo: Veiculo = vaga.liberar()
        tarifa: float = veiculo.calcular_tarifa(horas)
        log: HistoryLog = HistoryLog(
            action="saida",
            car_plate=veiculo.placa,
            parking_fee=tarifa
        )
        self.historico.append(log)
        return tarifa

    def relatorio(self) -> ParkingFullnessReport:
        ocupadas: int = sum(1 for v in self.vagas if v.ocupada())
        livres: int = len(self.vagas) - ocupadas
        report: ParkingFullnessReport = ParkingFullnessReport(
            available=livres,
            occupied=ocupadas
        )
        return report

    # "Outra coisa que devemos modificar é isso aqui. "
    # "Isto não é uma regra de negócio é um acesso a dados.
    # Não deve ficar aqui"
    # def salvar_historico(self, arquivo="historico.json"):
    #     with open(arquivo, "w") as f:
    #         json.dump(self.historico, f, indent=4)


    def obter_status_vagas(self) -> list[bool]:
        return [vaga.ocupada() for vaga in self.vagas]

    def atualiza_vagas(self) -> list[str]:
        vagas_temp: list[str] = []
        for vaga in self.vagas:
            if vaga.ocupada():
                vagas_temp.append(" 🚗")
            else:
                vagas_temp.append("   ")
        return vagas_temp



