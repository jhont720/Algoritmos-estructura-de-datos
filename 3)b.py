cont = 0 
p = 0
t = input("ingrese una cadena de texto por favor: ")
l = input("ingrese la letra a buscar: ")

while p < len(t):
    if t[p] == l:
        cont = cont + 1
    p = p + 1  

print(f"la letra '{l}' aparece {cont} veces")  