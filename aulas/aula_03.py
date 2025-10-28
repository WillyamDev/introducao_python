# Aula 3 - Entrada de Dados e Cálculo

# João vai dividir figurinhas com seus amigos
total_figurinhas = int(input("Digite o total de figurinhas: "))
numero_amigos = int(input("Digite o número de amigos: "))

# João sempre recebe o dobro do que cada amigo
figurinhas_amigos = total_figurinhas // (numero_amigos + 2)
figurinhas_joao = 2 * figurinhas_amigos

print(f"Cada amigo recebeu {figurinhas_amigos} figurinhas.")
print(f"João recebeu {figurinhas_joao} figurinhas.")

# Desafio: adicionar figurinhas extras
extras = int(input("Digite o número de figurinhas extras: "))
total_figurinhas += extras

figurinhas_amigos = total_figurinhas // (numero_amigos + 2)
figurinhas_joao = 2 * figurinhas_amigos
print(f"Após as extras, João recebeu {figurinhas_joao} e cada amigo {figurinhas_amigos}.")
