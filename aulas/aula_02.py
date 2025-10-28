# Aula 2 - Variáveis e Operações Simples

# Cada tipo de livro possui uma pontuação diferente
livro_ficcao = 10
livro_nficcao = 8
livro_infantil = 6

# Rodrigo leu um livro de cada tipo
pontos_rodrigo = livro_ficcao + livro_nficcao + livro_infantil
print(f"Os pontos totais do Rodrigo são: {pontos_rodrigo}")

# Desafio: Ana leu 2 livros de ficção e 5 livros infantis
pontos_ana = (2 * livro_ficcao) + (5 * livro_infantil)
print(f"Os pontos totais da Ana são: {pontos_ana}")

# Soma total de pontos
pontos_totais = pontos_rodrigo + pontos_ana
print(f"A soma dos pontos de Rodrigo e Ana é: {pontos_totais}")
