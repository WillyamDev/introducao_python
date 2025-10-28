# Aula 4 - Estruturas Condicionais (if/else)

numero_alunos = int(input("Digite a quantidade de alunos: "))
numero_monitores = int(input("Digite a quantidade de monitores: "))

if numero_alunos + numero_monitores <= 50:
    print("Pode ir")
else:
    print("Não pode ir")

# Desafio: capacidade do bondinho = 30 pessoas
capacidade = 30
professores = 8
total_pessoas = numero_alunos + numero_monitores + professores

if total_pessoas <= capacidade:
    print("Todos cabem em uma viagem!")
else:
    print("Será necessário mais de uma viagem.")

