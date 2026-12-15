from model.vaga import Vaga


class Estacionamento:
    def __init__(self, total_vagas: int =10) -> None:
        self.vagas = [Vaga(i+1) for i in range(total_vagas)]
        self.historico = []
        # print([vaga.ocupada for vaga in self.vagas])
        # for vaga in self.vagas:
        #     vaga._ocupada = False
        #     vaga._veiculo = None
        #     exit(0)


    def estacionar(self, veiculo, numero_vaga):
        vaga = self.vagas[numero_vaga - 1]
        vaga.ocupar(veiculo)
        self.historico.append({"acao": "entrada", "placa": veiculo.placa})

    def retirar(self, numero_vaga, horas):
        vaga = self.vagas[numero_vaga - 1]
        veiculo = vaga.liberar()
        tarifa = veiculo.calcular_tarifa(horas)
        self.historico.append({
            "acao": "saida",
            "placa": veiculo.placa,
            "valor": tarifa
        })
        return tarifa

    def relatorio(self):
        ocupadas = sum(1 for v in self.vagas if v.ocupada)
        livres = len(self.vagas) - ocupadas
        return {"ocupadas": ocupadas, "livres": livres}

    # "Outra coisa que devemos modificar é isso aqui. "
    # "Isto não é uma regra de negócio é um acesso a dados. Não deve ficar aqui"
    # def salvar_historico(self, arquivo="historico.json"):
    #     with open(arquivo, "w") as f:
    #         json.dump(self.historico, f, indent=4)
            
            
    def obter_status_vagas(self):
        return [vaga.ocupada for vaga in self.vagas]
    
    def atualiza_vagas(self):
        vagas_temp = []
        for vaga in self.vagas:
            if vaga.ocupada: vagas_temp.append(" 🚗")
            else: vagas_temp.append("   ")
        return vagas_temp
    
 
        
