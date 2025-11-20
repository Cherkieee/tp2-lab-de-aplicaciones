#---
# trabajo practico n1 - python con menus
#---

import math

#---
# Parte A - Variables
#---

def part_a():
    while True:
        print("\n--- Parte A: Hola Mundo y Variables ---")
        print("1) Hola Python")
        print("2) Declaracion de variables")
        print("3) Mostrar tipo de variables")
        print("4) Volver al menu principal")
        opcion= input("Elegí una opcion:")

        if opcion == "1":
            print("Hola Python")

        elif opcion == "2":
            texto= "Hola"
            numero= 10
            decimal= 3.14
            booleano= True
            nada= None

            print("Variables creadas:")
            print(f"texto={texto}")
            print(f"numero={numero}")
            print(f"decimal={decimal}")
            print(f"booleano={booleano}")
            print(f"nada={nada}")

        elif opcion == "3":
                texto= "Hola"
                numero= 10
                decimal= 3.14
                booleano= True
                Nada= None

                print(type(texto))
                print(type(numero))
                print(type(decimal))
                print(type(booleano))
                print(type(nada))

        elif opcion == "4":
            break
        else:
            print("Opción invalida.")

#---
# Parte B - control de flujo
#---

def parte_b():
    while True:
        print("\n--- Parte B: Control de flujo ---")
        print("1) par o impar")
        print("2) clasificar edad")
        print("3) volver al menu principal")

        opcion= input("Elegí una opción: ")

        if opcion== "1":
            n=int(input("Ingresá un número: "))
            if n%2 == 0:
                print("Es par.")
                print("Es impar.")

        elif opcion == "2":
            edad=int(input("Ingresá edad: "))
            if 0<= edad <=11:
                print("Niño")
            elif 12<= edad <=17:
                print("Adolescente")
            elif edad >= 18:
                print("Edad inválida")

            elif opcion == "3":
                break
            else:
                print("Opción inválida.")

#---
# Parte C - Funciones
#---

def calcular_area(radio):
    return math.pi * radio ** 2
def sumar_lista(lista):
    return sum(lista)
def parte_c():
    while True:
        print("\n---Parte C: Funciones---")
        print("1) Área de un círculo")
        print("2) Sumar lista de números")
        print("3) Volver al menú principal")

        opcion=input("Elegí una opción: ")
        if opcion=="1":
            r=float(input("Ingresá el radio: "))
            print("Área:", calcular_area(r))
        elif opcion =="2":
            numeros=input("Ingresá números separados por coma: ")
            lista= [float(x) for x in numeros.split(",")]
            print("Suma:", sumar_lista(lista))
        elif opcion == "3":
            break
        else:
            print("Opción inválida.")

#---
# Parte D - Estructura de datos
#---

def parte_d():
    while True:
        print("\n--- Parte D: Estructuras de Datos ---")
        print("1) Lista de lenguajes")
        print("3) Volver al menú principal")

        opcion= input("Elegí una opción")

        if opcion =="1":
            lenguajes=["Python", "JavaScript", "C++", "Java"]
            print("Lrnguajes:")
            for 1 in lenguajes:
                print("-", 1)

        elif opcion =="2":
            usuario={"nombre": "Charlie", "edad": 17, "email": "Cherkieee@gmail.com"}
            print("Usuario:", usuario)
        elif opcion =="3":
            break
        else:
            print("Opción inválida.")
#---
# Parte E - P00
#---

class Persona:
    def __init__(self, nombre, edad):
        self.nombre=nombre
        self.edad=edad
    def saludar(self):
        print(f"Hola, soy {self.nombre} y tengo {self.edad} años.")
    def parte_e():
        while True:
            print("\n--- Parte E: Clases y P00---")
            print("1) Crear persona y saludar")
            print("2) Volver al menú principal")

            opcion=input("Elegí una opción: ")

            if opcion=="1":
                nombre=input("Nombre: ")
                edad= int(input("Edad: "))
                p= Persona(nombre, edad)
                p.saludar()
            elif opcion =="2":
                break
            else:
                print("Opción inválida.")

#---
# Menú principal
#---

def main():
    while True:
        print("\n===== Menú principal =====")
        print("1) Parte A")
        print("2) Parte B")
        print("3) Parte C")
        print("4) Parte D")
        print("5) Parte E")
        print("6) Salir")

        opcion= input("Elegí una opcón: ")
        if opcion=="1":
            parte_a()
        elif opcion =="2":
            parte_b()
        elif opcion =="3":
            parte_c()
        elif opcion =="4":
            parte_d()
        elif opcion =="5":
            parte_e()
        elif opcion =="6":
            print("¡Chau! :3")
            break
        else:
            print("Opción inválida.")
