
import random


numero_secreto = random.randint(1,101)
cantIntentos = 0
cantMaxIntentos = 5
adivinado = False

print("¡Bienvenido al juego de adivinar el numero secreto!")

while not adivinado:
    if not cantIntentos < cantMaxIntentos:
         print("perdisteeee no pudiste adivinar en 5 intentos")    
         break

    entrada = input("introduce un numero entre el 1 al 100: ") 
    numero = int(entrada)

    if numero == numero_secreto:
        print ("felicitaciones adivinaste el numero secreto")
        adivinado = True
    elif numero < numero_secreto:
        print("el numero es mayor al ingresado")    
    else:
        print("el numero es menor al ingresado")       

    cantIntentos += 1

