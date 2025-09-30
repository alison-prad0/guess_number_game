import random

def adivinar_numero():
    # Genera un número aleatorio entre 1 y 100
    numero_secreto = random.randint(1, 100)
    intentos = 0

    print("Bienvenido al juego de adivinar el numero!")
    print("Estoy pensando en un numero entre 1 y 100. Tienes 10 intentos.")

    while intentos < 10:
        try:
            adivinanza = int(input("Introduce tu adivinanza: "))
            intentos += 1
        except ValueError:
            print("Por favor, introduce un número válido.")
            continue

        if adivinanza == numero_secreto:
            print(f"¡Felicidades! Adivinaste el número {numero_secreto} en {intentos} intentos.")
            return
        elif adivinanza < numero_secreto:
            print("Demasiado bajo. Intenta con un número mayor.")
        else:
            print("Demasiado alto. Intenta con un número menor.")

    print(f"¡Se acabaron tus intentos! El número secreto era {numero_secreto}.")

if __name__ == "__main__":
    adivinar_numero()