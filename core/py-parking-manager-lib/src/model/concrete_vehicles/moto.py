# coding=utf-8
from model.abstract_classes.veiculo import Veiculo


class Moto(Veiculo):
    def calcular_tarifa(self, horas: int) -> float:
        return 5 * horas
