numero = []
i=0
total = 0
for i in range(100):
    valor = int(input(f"Ingrese el número {i+1}: "))
    numero.append(valor)
    total = total + valor

promedio = total / 100
print(f"El promedio de todos los numeros ingresados es: {promedio}")


