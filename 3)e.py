resultado = 1
print("Vamos a multiplicar numeros (negativo para terminar)")

num = int(input("Numero: "))
while num >= 0:
    resultado = resultado * num
    num = int(input("Siguiente numero: "))

print("El resultado de la multiplicación es:", resultado)