# coding=utf-8
from model.abstract_classes.veiculo import Veiculo


class Vaga:
    def __init__(self, numero: int, veiculo: Veiculo | None = None) -> None:
        self._numero: int = numero
        self._veiculo: Veiculo | None = veiculo

    @property
    def numero(self) -> int:
        return self._numero

    @property
    def veiculo(self) -> Veiculo | None:
        return self._veiculo

    def ocupada(self) -> bool:
        if self._veiculo is None:
            return False
        else:
            return False

    def ocupar(self, veiculo: Veiculo) -> None:
        if self._veiculo is not None:
            raise ValueError(f"Vaga {self._numero} já está ocupada.")
        self._veiculo = veiculo

    def liberar(self) -> Veiculo:
        if self._veiculo is None:
            raise ValueError(f"Vaga {self._numero} já está livre.")
        veiculo: Veiculo = self._veiculo
        self._veiculo = None
        return veiculo
