# coding=utf-8
from abc import ABC, abstractmethod


class Veiculo(ABC):
    def __init__(self, placa: str, modelo: str) -> None:
        self._placa: str = placa
        self._modelo: str = modelo

    @property
    def placa(self) -> str:
        return self._placa

    @property
    def modelo(self) -> str:
        return self._modelo

    @abstractmethod
    def calcular_tarifa(self, horas: int) -> float:
        pass
