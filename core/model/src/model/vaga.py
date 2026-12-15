

class Vaga:
    def __init__(self, numero):
        self._numero  = numero
        self._ocupada = False
        self._veiculo = None

    @property
    def numero(self):
        return self._numero
    
    @property
    def ocupada(self):
        return self._ocupada
    
    @property
    def veiculo(self):
        return self._veiculo
    
    def ocupar(self, veiculo):
        if self.ocupada:
            raise ValueError(f"Vaga {self._numero} já está ocupada.")
        self._veiculo = veiculo
        self._ocupada = True

    def liberar(self):
        if not self._ocupada:
            raise ValueError(f"Vaga {self._numero} já está livre.")
        veiculo = self._veiculo
        self._veiculo = None
        self._ocupada = False
        return veiculo
