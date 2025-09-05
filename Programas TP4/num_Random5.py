intentos =0
import random
while True:
    num = random.randint(0, 9)
    num_ingre = int(input("Adivine el numero aleatorio del 0 al 9: "))
    intentos = intentos +1 
    if num == num_ingre:
        break

print(f"El numero de intentos que tuviste fue {intentos}")
