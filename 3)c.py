suma = 0
print("Ingrese números positivos para sumar (ingrese negativo para terminar):")

while True:
    num = int(input("Número: "))
    if num < 0:
        break
    suma += num

print(f"La suma total es: {suma}")