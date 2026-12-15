# import json

# from model.caminhao import Caminhao
# from model.carro import Carro
# from model.moto import Moto


# class EstacionamentoRepository:
#     ARQUIVO = "data/estacionamento.json"

#     def salvar(self, estacionamento):

#         dados = {
#             "historico": estacionamento.historico,
#             "vagas": []
#         }

#         for vaga in estacionamento.vagas:

#             if vaga.ocupada: # and vaga.veiculo is not None:

#                 dados["vagas"].append({
#                     "numero": vaga.numero,
#                     "ocupada": True,
#                     "veiculo": {
#                         "tipo": vaga.veiculo.__class__.__name__,
#                         "placa": vaga.veiculo.placa,
#                         "modelo": vaga.veiculo.modelo
#                     }
#                 })

#             else:

#                 dados["vagas"].append({
#                     "numero": vaga.numero,
#                     "ocupada": False,
#                     "veiculo": None
#                 })

#         with open(self.ARQUIVO, "w", encoding="utf-8") as arquivo:
#             json.dump(
#                 dados,
#                 arquivo,
#                 indent=4,
#                 ensure_ascii=False
#             )

#     def carregar(self, estacionamento):

#         try:

#             with open(self.ARQUIVO, "r", encoding="utf-8") as arquivo:
#                 dados = json.load(arquivo)

#         except FileNotFoundError:
#             return

#         estacionamento.historico = dados["historico"]

#         for vaga_json in dados["vagas"]:

#             if not vaga_json["ocupada"]:
#                 continue

#             dados_veiculo = vaga_json["veiculo"]

#             tipo = dados_veiculo["tipo"]

#             if tipo == "Carro":

#                 veiculo = Carro(
#                     dados_veiculo["placa"],
#                     dados_veiculo["modelo"]
#                 )

#             elif tipo == "Moto":

#                 veiculo = Moto(
#                     dados_veiculo["placa"],
#                     dados_veiculo["modelo"]
#                 )

#             elif tipo == "Caminhao":

#                 veiculo = Caminhao(
#                     dados_veiculo["placa"],
#                     dados_veiculo["modelo"]
#                 )

#             else:
#                 continue

#             estacionamento.vagas[
#                 vaga_json["numero"] - 1
#             ].ocupar(veiculo)