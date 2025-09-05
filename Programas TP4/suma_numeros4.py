total = 0

num = int(input("Ingresa un número (0 para terminar): "))

while num != 0:
    total = total + num
    num = int(input("Ingresa un número (0 para terminar): "))


print("La suma total es:", total)