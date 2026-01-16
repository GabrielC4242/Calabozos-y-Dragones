
import random


class Jugador:
    def __init__(self, nombre):
        self.nombre = nombre
        self.salud = 200
        self.nivel = 7
        self.experiencia = 0

    def atacar(self):
        return random.randint(10,20) * self.nivel
    
    def recibir_dano(self, dano):
        self.salud -= dano
        if (self.salud) <= 0:
            print(f"{self.nombre} ha muerto")
        else:
            print(f"{self.nombre} tiene {self.salud} de vida remanente") 

    def ganar_exp(self, cantidad):
        self.experiencia += cantidad 
        print(f"{self.nombre} ha ganado {cantidad} puntos de experiencia culiao!")
        if self.experiencia >= 100:
            self.nivel += 1
            self.experiencia = 0
            print(f"{self.nombre} ha subido a {self.nivel} !!")




















