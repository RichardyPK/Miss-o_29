
contador = 0
soma = 0

print("Digite 5 números:")

for i in range(5):
    numero = int(input(f"Digite o {i+1}º número: "))
    
    if numero > 10:
        contador += 1
        soma += numero
        print("Número maior que 10:", numero)

print("\nQuantidade de números maiores que 10:", contador)
print("Soma dos números maiores que 10:", soma)