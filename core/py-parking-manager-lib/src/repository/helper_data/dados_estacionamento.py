# coding=utf-8
from typing import TypedDict

from model.state_data.history_log import HistoryLog
from repository.helper_data.serializable_parking_spot import (
    SerializableParkingSpot,
)


class DadosEstacionamento(TypedDict):
    historico: list[HistoryLog]
    vagas: list[SerializableParkingSpot]
