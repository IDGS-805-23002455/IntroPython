'''
crea un programa que tenga un menu con las siguientes opciones:
    1. Suma
    2.Resta
    3 Multipicacion
    4 Divisio
    5 Salir
    Cada opcion debe ser una funcion diferente
'''

import os

def limpiar():
    os.system('cls' if os.name == 'nt' else 'clear')

def suma():
    num1 = int(input("Ingresa el primer número: "))
    num2 = int(input("Ingresa el segundo número: "))
    resp = num1 + num2
    print("La suma de {} + {} = {}".format(num1, num2, resp))
    input("Da click para continuar")

def resta():
    num1 = int(input("Ingresa el primer número: "))
    num2 = int(input("Ingresa el segundo número: "))
    resp = num1 - num2
    print("La resta de {} - {} = {}".format(num1, num2, resp))
    input("Da click para continuar")

def multiplicacion():
    num1 = int(input("Ingresa el primer número: "))
    num2 = int(input("Ingresa el segundo número: "))
    resp = num1 * num2
    print("La multiplicación de {} * {} = {}".format(num1, num2, resp))
    input("Da click para continuar")

def division():
    num1 = int(input("Ingresa el primer número: "))
    num2 = int(input("Ingresa el segundo número: "))

    if num2 == 0:
        print("No se puede dividir entre cero")
    else:
        resp = num1 / num2
        print("La división de {} / {} = {}".format(num1, num2, resp))

    input("Da click para continuar...")

def menu():
    while True:
        limpiar()
        print("Ingresa el número de la operación a realizar")
        print("1. Suma")
        print("2. Resta")
        print("3. Multiplicación")
        print("4. División")
        print("5. Salir")

        opcion = input("Opción: ")

        limpiar()

        if opcion == "1":
            suma()
        elif opcion == "2":
            resta()
        elif opcion == "3":
            multiplicacion()
        elif opcion == "4":
            division()
        elif opcion == "5":
            break
        else:
            print("Opción no válida")
            input("Da click para continuar...")

menu()
