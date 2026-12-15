import json

from model import (
    Caminhao,
    Carro,
    Estacionamento,
    Moto,
)

from core.repository.src.repository.serializable_parking_spot import (
    SerializableParkingSpot,
)
from core.repository.src.repository.serializable_vehicle import (
    SerializableVehicle,
)
from repository.dados_estacionamento import DadosEstacionamento


class EstacionamentoRepository:
    ARQUIVO = "data/estacionamento.json"

    def salvar(self, estacionamento: Estacionamento) -> None:


        dados: DadosEstacionamento = DadosEstacionamento(
            historico=estacionamento.historico,
            vagas=[]
        )

        for vaga in estacionamento.vagas:

            current_vehicle: SerializableVehicle | None = None
            if vaga.veiculo is not None:
                current_vehicle = SerializableVehicle(
                tipo=vaga.veiculo.__class__.__name__,
                placa=vaga.veiculo.placa,
                modelo=vaga.veiculo.modelo
            )
            current_spot: SerializableParkingSpot = SerializableParkingSpot(
                numero= vaga.numero,
                ocupada= vaga.ocupada(),
                veiculo= current_vehicle
            )

            dados["vagas"].append(current_spot)



        with open(self.ARQUIVO, "w", encoding="utf-8") as arquivo:
            json.dump(
                dados,
                arquivo,
                indent=4,
                ensure_ascii=False
            )

    def carregar(self, estacionamento: Estacionamento) -> None:

        try:

            with open(self.ARQUIVO, "r", encoding="utf-8") as arquivo:
                dados: DadosEstacionamento = json.load(arquivo)

        except FileNotFoundError:
            return

        estacionamento.historico = dados["historico"]

        for vaga_json in dados["vagas"]:

            if vaga_json["veiculo"] is None:
                continue
            # if not vaga_json["ocupada"]:
            #     continue

            dados_veiculo: SerializableVehicle = vaga_json["veiculo"]

            tipo: str = dados_veiculo["tipo"]

            if tipo == "Carro":

                veiculo = Carro(
                    dados_veiculo["placa"],
                    dados_veiculo["modelo"]
                )

            elif tipo == "Moto":

                veiculo = Moto(
                    dados_veiculo["placa"],
                    dados_veiculo["modelo"]
                )

            elif tipo == "Caminhao":

                veiculo = Caminhao(
                    dados_veiculo["placa"],
                    dados_veiculo["modelo"]
                )

            else:
                continue

            estacionamento.vagas[
                vaga_json["numero"] - 1
            ].ocupar(veiculo)
