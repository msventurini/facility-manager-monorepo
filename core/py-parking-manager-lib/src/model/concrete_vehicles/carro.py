# coding=utf-8
from model.abstract_classes.veiculo import Veiculo


class Carro(Veiculo):
    def calcular_tarifa(self, horas: int) -> float:
        return 10 * horas
