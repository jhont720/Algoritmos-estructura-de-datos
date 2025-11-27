import random
import time

numeros = [random.randint(1, 9) for _ in range(4)]
print("Memoriza estos numeros:", numeros)
time.sleep(3)

print("\n" * 50)  
print("Ahora escribe los numeros en orden:")
acerto = True
for i in range(4):
    num = int(input(f"Numero {i+1}: "))
    if num != numeros[i]:
        print("Error :(")
        acerto = False
        break

if acerto:
    print("¡Bien hecho! Todos correctos")
else:
    print("La secuencia era:", numeros)