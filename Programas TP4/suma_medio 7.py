num1 = int(input("Ingrese un numero: "))

numero_medio = 0
suma =0
for numero_medio in range(0 , num1):
    print(numero_medio)
    suma = suma + numero_medio

print(f"La suma de los numeros que estan entre 0 y {num1} = {suma}")