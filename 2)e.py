s = 0
print("suma de numeros impares hasta un numero:")
n  =int(input("ingrese un numero por favor:"))
for l in range (1,n+1,1):
    if l % 2 == 1:
        s = s + l
print(f"la suma total es {s}:")