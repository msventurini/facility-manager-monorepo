from .abstract_classes.veiculo import Veiculo

class Vaga:
    def __init__(self, numero: int):
        self._numero: int  = numero
        self._ocupada: bool = False
        self._veiculo: Veiculo | None = None

    @property
    def numero(self) -> int:
        return self._numero
    
    @property
    def ocupada(self) -> bool:
        return self._ocupada
    
    @property
    def veiculo(self) -> Veiculo | None:
        return self._veiculo
    
    def ocupar(self, veiculo: Veiculo) -> None:
        if self.ocupada:
            raise ValueError(f"Vaga {self._numero} já está ocupada.")
        self._veiculo = veiculo
        self._ocupada = True

    def liberar(self) -> Veiculo | None:
        if not self._ocupada:
            raise ValueError(f"Vaga {self._numero} já está livre.")
        veiculo: Veiculo | None = self._veiculo
        self._veiculo = None
        self._ocupada = False
        return veiculo
