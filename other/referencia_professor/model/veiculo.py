
from abc import ABC, abstractmethod


class Veiculo(ABC):
    def __init__(self, placa, modelo):
        self._placa = placa
        self._modelo = modelo

    @property
    def placa(self):
        return self._placa
    
    @property
    def modelo(self):
        return self._modelo
    
    @abstractmethod
    def calcular_tarifa(self, horas):
        pass
