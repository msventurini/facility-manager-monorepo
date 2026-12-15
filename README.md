# facility-manager-monorepo

# Objetivo

O objetivo deste trabalho é evoluir o sistema de estacionamento desenvolvido em aula, aplicando novamente os conceitos de Programação Orientada a Objetos (POO) e os princípios SOLID estudados ao longo da disciplina.

Além da implementação, o aluno deverá demonstrar sua compreensão dos conceitos através de um vídeo explicativo.

# Contexto

O sistema atual já possui:
- Classes abstratas
- Herança
- Polimorfismo
- Encapsulamento
- Organização em camadas (Model, View, Controller e Repository)
- Persistência em JSON

Seu desafio será expandir o sistema sem comprometer sua arquitetura, buscando produzir um código organizado, reutilizável e de fácil manutenção.

## PARTE 1 – Implementação
### Requisito – Adicionar um Sistema de Clientes

Atualmente o sistema trabalha apenas com veículos.

Todos os alunos deverão implementar o sistema de clientes descrito neste trabalho.
Além disso, cada aluno deverá incluir uma funcionalidade adicional própria relacionada ao estacionamento.
Exemplos:
Reserva de vagas
Vagas VIP
Vagas para motos
Relatório financeiro
Busca por placa
Histórico de clientes
Ranking de utilização
Qualquer uma delas. A escolha é livre.

Você deverá criar um sistema de clientes contendo os seguintes tipos:
Cliente Comum
Paga o valor integral do estacionamento.
Cliente VIP
Recebe 50% de desconto sobre o valor calculado.
Cliente Mensalista
Não paga por utilização.
O valor da tarifa deve ser R$ 0,00.

Exemplo
Um carro que permaneceu 3 horas:
Carro: R$ 10/h 
    -Valor normal: 3 × 10 = R$ 30 
    -Cliente VIP: R$ 15
    -Cliente Mensalista: R$ 0

A solução deve utilizar:
Encapsulamento
Utilizar atributos protegidos/privados e acesso por métodos apropriados.

Herança
Criar ao menos uma nova hierarquia de classes.

Exemplo:
Cliente
├─ ClienteComum
├─ ClienteVip
└─ ClienteMensalista

Classe Abstrata
Criar pelo menos uma nova classe abstrata.
Exemplo: Cliente

Polimorfismo
O sistema deve executar comportamentos diferentes por meio de chamadas para objetos da mesma hierarquia.
Exemplo: cliente.calcular_desconto(valor)
  
PARTE 2 – Vídeo Explicativo
Gravar um vídeo de 5 a 10 minutos compartilhando a tela.
O vídeo deve mostrar:

1. Funcionamento do sistema
Demonstrar:
Cadastro dos clientes
Entrada e saída de veículos
Cálculo das tarifas
Processamento do pagamento
2. Encapsulamento
Mostrar:
Uma classe que utiliza encapsulamento.
Justificar sua utilização.
3. Herança
Mostrar a hierarquia criada.
Exemplo:
Cliente
├─ ClienteComum
├─ ClienteVip
└─ ClienteMensalista
4. Classe Abstrata
Mostrar:
Qual classe é abstrata.
Por que ela foi criada.
5. Polimorfismo
Mostrar um trecho de execução onde ocorre polimorfismo.
Explicar o comportamento.

6. Principio da Responsabilidade Única
Mostrar uma classe do projeto que respeita o princípio da responsabilidade única.
Explicar a justificativa.

7. Princípio Aberto e Fechado
Mostrar como o sistema permite a inclusão de novos tipos de clientes sem modificar as classes já existentes.

8. Reflexão Arquitetural
Responder à seguinte pergunta:
Qual foi a principal decisão de projeto que você tomou durante a implementação e por quê?

Entrega
O aluno deverá entregar:
Código-fonte completo.
Vídeo explicativo de 5 a 10 minutos.

"""
Enunciado do Exercício
Título: Sistema de Estacionamento Inteligente
=======
Descrição: 
========== 
Utilizando os conceitos de Orientação a Objetos, implemente um sistema para gerenciar um 
    estacionamento. 

O sistema deve permitir cadastrar veículos, controlar vagas, calcular tarifas de acordo 
    com o tipo de veículo e manter um histórico de entradas e saídas.

Requisitos obrigatórios:
========================
Criar classes para Veiculo, Carro, Moto, Caminhao, Vaga e Estacionamento.
Implementar herança entre Veiculo e suas subclasses.
Implementar polimorfismo no método calcular_tarifa().
Garantir encapsulamento em atributos.
Usar composição: Estacionamento contém várias Vagas.
Lançar exceções ao tentar estacionar em vaga ocupada.
Implementar persistência simples (salvar histórico em arquivo JSON).

Requisitos opcionais (desafio):
Criar vagas especiais (deficientes, elétricos, VIP).
Implementar relatórios de ocupação e faturamento.

Criar interface de texto para interação com o usuário.
"""

Casos de Uso
=============

Cadastrar veículo: Usuário informa placa e modelo, sistema cria objeto 
    Carro, Moto ou Caminhao.
Estacionar veículo: Usuário informa placa e vaga, sistema ocupa a vaga 
    se disponível.
Retirar veículo: Usuário informa placa, sistema libera a vaga e 
    calcula tarifa.
Gerar relatório: Sistema mostra vagas ocupadas, vagas livres e 
    faturamento total.


Regras de Negócio
==================

Cada vaga só pode conter um veículo por vez.
Tarifas variam por tipo de veículo:
Carro: R$ 10/hora
Moto: R$ 5/hora
Caminhão: R$ 20/hora
Se tentar estacionar em vaga ocupada, lançar exceção.
Histórico deve registrar placa, tipo de veículo, horário de entrada e saída, valor pago.

Diagrama de Classes 

+-------------------+
|      Veiculo      |
+-------------------+
| - placa: str      |
| - modelo: str     |
+-------------------+
| + calcular_tarifa()|
+-------------------+
        ^
        |
+-------------------+    +-------------------+    +-------------------+
|      Carro        |    |       Moto        |    |     Caminhao      |
+-------------------+    +-------------------+    +-------------------+
| + calcular_tarifa()|   | + calcular_tarifa()|   | + calcular_tarifa()|
+-------------------+    +-------------------+    +-------------------+

+-------------------+
|       Vaga        |
+-------------------+
| - numero: int     |
| - ocupada: bool   |
| - veiculo: Veiculo|
+-------------------+
| + ocupar()        |
| + liberar()       |
+-------------------+

+-------------------+
|   Estacionamento  |
+-------------------+
| - vagas: list     |
| - historico: list |
+-------------------+
| + estacionar()    |
| + retirar()       |
| + relatorio()     |
+-------------------+

