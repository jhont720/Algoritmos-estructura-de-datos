i = 0
import random
secret_n = random.randint(1,100)
print("adivina el numero secreto que esta en el rango 1 al 100:")
while i != secret_n:
    i = int(input("Que numero es?"))
    if i > secret_n:
        print("Menos:")
    elif i < secret_n:
        print("mas:")
    else:
        print("felicidades lo lograste:")

