# Aula 5 - Estrutura de Decisão com Múltiplos Caminhos

# O jogo Flíper tem duas portinhas: P e R
# P = 0 (esquerda) ou 1 (direita)
# R = 0 (esquerda) ou 1 (direita)

P = int(input("Digite o valor de P (0 ou 1): "))
R = int(input("Digite o valor de R (0 ou 1): "))

if P == 0:
    print("A bolinha caiu no caminho C")
elif R == 0:
    print("A bolinha caiu no caminho B")
else:
    print("A bolinha caiu no caminho A")
