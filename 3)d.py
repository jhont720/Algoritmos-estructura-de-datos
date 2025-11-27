import random

cor1 = 0
cor2 = 0
vueltas = 0

print("CARRERA DE CORREDORES")

while cor1 < 50 and cor2 < 50:
    cor1 = cor1 + random.randint(1, 5)
    cor2 = cor2 + random.randint(1, 5)
    vueltas = vueltas + 1
    print(f"Vuelta {vueltas}: Cor1={cor1}, Cor2={cor2}")

if cor1 > cor2:
    print("Ganó el corredor 1")
else:
    print("Ganó el corredor 2")