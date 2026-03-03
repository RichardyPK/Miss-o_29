soma = 0

numero = int(input("Digite um número inteiro (0 para parar): "))

while numero != 0:
    soma = soma + numero
    print("Soma atual:", soma)
    numero = int(input("Digite outro número (0 para parar): "))

print("Programa finalizado.")