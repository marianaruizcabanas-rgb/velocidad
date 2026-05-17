# Convertimos la entrada a un número entero
velocidad = int(input("¿Cuál es tu velocidad? "))

# Evaluamos de mayor a menor usando if-elif-else
if velocidad > 120:
    print("EXCESO GRAVE! Multa automática")
elif velocidad >= 91:
    print("Exceso leve - reduce tu velocidad")
elif velocidad >= 31:
    print("Velocidad permitida")
elif velocidad >= 1:
    print("Zona escolar - cuidado")
else:
    print("Detenido")
