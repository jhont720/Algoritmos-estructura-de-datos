numeros = [2, 5, 8, 3, 9, 4, 6]
pares = 0

for num in numeros:
    if num % 2 == 0:
        pares = pares + 1

print("Hay", pares, "numeros pares")