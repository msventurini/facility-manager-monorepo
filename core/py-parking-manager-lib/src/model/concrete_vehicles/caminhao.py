# coding=utf-8
from model.abstract_classes.veiculo import Veiculo


class Caminhao(Veiculo):
    def calcular_tarifa(self, horas: int) -> float:
        return 20 * float(horas)
