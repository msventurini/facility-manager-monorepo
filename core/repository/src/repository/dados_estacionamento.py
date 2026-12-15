from typing import TypedDict

from model.state_data.history_log import HistoryLog

from repository.serializable_parking_spot import SerializableParkingSpot


class DadosEstacionamento(TypedDict):
    historico: list[HistoryLog]
    vagas: list[SerializableParkingSpot]
