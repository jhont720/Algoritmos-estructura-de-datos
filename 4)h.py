import random

palabras = ["python", "java", "html", "css", "php"]
palabra = random.choice(palabras)
adivinada = "_" * len(palabra)
print("Adivina la palabra:", " ".join(adivinada))

while "_" in adivinada:
    letra = input("Letra: ").lower()
    nueva_palabra = ""
    
    for i in range(len(palabra)):
        if palabra[i] == letra:
            nueva_palabra += letra
        else:
            nueva_palabra += adivinada[i]
    
    adivinada = nueva_palabra
    print("Palabra:", " ".join(adivinada))

print("¡Adivinaste la palabra:", palabra, "!")