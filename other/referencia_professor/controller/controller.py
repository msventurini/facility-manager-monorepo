
from model.caminhao import Caminhao
from model.carro import Carro
from model.estacionamento import Estacionamento
from model.moto import Moto
from repository.estacionamento_repository import EstacionamentoRepository


class Controller:
    # "Isto também modifica porque agora temos o repository. "
    # def __init__(self):
    #     self.estacionamento = Estacionamento()

    def __init__(self):
        self.repository = EstacionamentoRepository()
        self.estacionamento = Estacionamento()
        self.repository.carregar(self.estacionamento)
        
    def estacionar_veiculo(self, tipo, placa, modelo, vaga):
        if tipo == "carro":
            veiculo = Carro(placa, modelo)
        elif tipo == "moto":
            veiculo = Moto(placa, modelo)
        elif tipo == "caminhao":
            veiculo = Caminhao(placa, modelo)
        else:
            raise ValueError("Tipo inválido")
        self.estacionamento.estacionar(veiculo, vaga)
 
    def retirar_veiculo(self, vaga, horas):
        return self.estacionamento.retirar(vaga, horas)

    def relatorio(self):
        return self.estacionamento.relatorio()

    def salvar(self):
        self.repository.salvar(self.estacionamento)
        # self.estacionamento.salvar_historico()    # isso sai fora

    def mostra_estacionamento(self):
        self.estacionamento.estacionado()
        
    def obter_status_vagas(self):
        return self.estacionamento.atualiza_vagas()
    