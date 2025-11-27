dias_semana = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
numero = int(input("Ingrese número 1-7: "))
if 1 <= numero <= 7:
    print(dias_semana[numero - 1]) 
else:
    print("Error: número fuera de rango")
