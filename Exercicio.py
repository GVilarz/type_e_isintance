# EX1
# Use a função type() para verificar
# o tipo da variável "ano" com valor 2024.

ano = 2024
print(f"O tipo da variavel ano é: {type(ano)}")

# EX2
# Verifique se o número 3.14159
# é do tipo float usando isinstance().

number = 3.14159
resultado = isinstance(number, float)
print('\n', resultado)

# EX3
# Compare se o tipo de 100
# é igual ao tipo de True.

resultado2 = type(100) == type(True)
print('\n', resultado2)

# EX4
# Use isinstance() para verificar
# se True pode ser considerado int.

resultado3 = isinstance(True, int)
print('\n')

# EX5
# Verifique se o resultado de 5/2
# é do tipo float usando type() e isinstance().

calculo = 5 / 2
print('\n'f"Tipo: {type(calculo)} e isintance: {isinstance(calculo, float)}")

# EX6
# Crie uma função que recebe um valor
# e imprime "É número!" se for int, float ou complex.

def verifica_numero(valor):
    if verifica_numero(valor, (int, float, complex)):
        print("É numero!")
    else:
        print("Não é um numero")

# EX7
# Compare type() e isinstance()
# para verificar se um booleano
# é considerado inteiro.

booleano = True
comparacao = type(booleano) == int
insintanse = isinstance(booleano, int)
print('\n'f"comparacao: {type(comparacao)} e insintance {isinstance(booleano, int)}")

# EX8
# Descubra o tipo do número 3+4j
# usando type().

valor = 3+4J
print('\n'f"Tipo: {type(valor)}")

# EX9
# Verifique se o valor None
# é do tipo NoneType usando isinstance().

valor2 = None
resultado = type(valor)
print('\n'f"tipo: {resultado}")

# EX10
# Verifique se o número 3.0
# é int, float ou complex usando isinstance()
# e depois teste especificamente se é int.

numero = 3.0
teste = isinstance(numero, (int, float, complex))
teste_inteiro = isinstance(numero, int)
print(teste)
print('\n', teste_inteiro)