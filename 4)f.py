import random

secreto = random.randint(1, 100)
print("Adivina el numero del 1 al 100")

intento = int(input("Tu intento: "))
while intento != secreto:
    if intento < secreto:
        print("Mas grande")
    else:
        print("Mas chico")
    intento = int(input("Intenta otra vez: "))

print("¡Correcto!")