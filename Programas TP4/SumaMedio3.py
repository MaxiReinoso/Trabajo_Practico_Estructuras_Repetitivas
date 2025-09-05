num1 = int(input("Ingrese un numero: "))
num2 = int(input("Ingrese otro numero: "))

print (f"Los numeros ingresados son {num1} y {num2}")

numero_medio = 0
suma =0
for numero_medio in range(num1 +1 , num2):
    print(numero_medio)
    suma = suma + numero_medio

print(f"La suma de los numeros que estan entre {num1} y {num2} = {suma}")