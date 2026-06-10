import random

def adivina_el_numero(x):
    
    print("==================")
    print("Bienvenido al juego")
    print("==================")
    print("tu meta es adivinar el número generado por la computadora")

    numero_aleatorio = random.randint(1, x) #numero aleatorio entre 1 y x.

    prediccion = 0

    while prediccion != numero_aleatorio:
        try:
            prediccion = int(input(f"adivina un número entre 1 y {x}: "))
        except ValueError:
            print("Por favor introduce un número válido.")
            continue

        if prediccion < numero_aleatorio:
            print("este número es muy pequeño, intenta de nuevo")
        elif prediccion > numero_aleatorio:
            print("este número es muy grande, intenta de nuevo")     
    
    print(f"adivinaste el número {numero_aleatorio} correctamente")

if __name__ == "__main__":
    adivina_el_numero(10)