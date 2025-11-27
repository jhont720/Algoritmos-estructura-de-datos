import string
l = (input("ingrese una letra por favor:"))
if l in "aeiouAEIOU" and len(l) == 1:
    print("es vocal")
elif l in string.ascii_letters and len(l) == 1:
    print("es consonante:")
else:
    print("solo se permiten letras y solo 1 gracias:")