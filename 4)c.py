numeros = [2, 5, 8, 3, 9]
menor = numeros[0]

for num in numeros:
    if num < menor:
        menor = num

print("El numero mas pequeño es:", menor)