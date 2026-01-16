import random
from clases.enemigo import Enemigo
from clases.jugador import Jugador


def main():
    nombre_jugador = input(
        "Por favor ingresa el nombre del jugador que matara al MONSTER: "
    )
    jugador = Jugador(nombre_jugador)

    superenemigo = [
        Enemigo("DPS", 36, 7),
        Enemigo("Arquero", 12, 11),
        Enemigo("Tanke", 78, 2),
    ]
    enemigos_muertos = []

    print("Comienza la aventura!!! ")

    while superenemigo:
        enemigo_actual = random.choice(superenemigo)
        if enemigo_actual in enemigos_muertos:
            continue
        print(f"Te has enocntrado con el {enemigo_actual.nombre}, intentaa derrotarlo! JAJAJA")

        while   enemigo_actual.salud > 0:
            accion = input("Que deseas hacer? (Atacar o Huir?): "). lower()
            if accion == "atacar":
                dano_jugador = jugador.atacar()
                print(f"Has atacado a {enemigo_actual.nombre} y le has hecho {dano_jugador} de puntos de daño") 
                enemigo_actual.recibir_dano (dano_jugador) 
                if enemigo_actual.salud > 0:
                    dano_enemigo = enemigo_actual.atacar()
                    print(f"El {enemigo_actual.nombre} ataco y te causo {dano_enemigo} puntos de daño!")
                    jugador.recibir_dano(dano_enemigo)
            elif accion == "huir":
                print(f"{jugador.nombre} ha decidido irse!")
                break






        if jugador.salud <= 0:
            print("Has perdido!")
            break
        if enemigo_actual.salud <= 0:
            enemigos_muertos.append(enemigo_actual)
            superenemigo.remove(enemigo_actual)
        jugador.ganar_exp(20)


        continuar = input("Quieres seguir explorando? Si/No: ").lower( )
        if continuar != "si":
            print("Gracias, vuelva pronto!")
            break

    if not superenemigo:
        print("Congratulations, you win!")
if __name__ == "__main__": #esto nos asegura que estoy podremos usar el programa solamente desde main.py
        main()














