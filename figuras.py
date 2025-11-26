"""
Aplicativo Magistral: Generador de Figuras con FOR
Autor: aNDRES
Descripción:
  Programa interactivo que usa únicamente el ciclo FOR
  para dibujar figuras con asteriscos.
"""

def separador():
    print("\n" + "-"*50 + "\n")

def menu():
    print("""
GENERADOR DE FIGURAS CON FOR
1) Triángulo normal
2) Cuadrado
3) Triángulo invertido
0) Salir
""")

def triangulo_normal():
    separador()
    print("🔺 TRIÁNGULO NORMAL\n")
    altura = int(input("Digita la altura del triángulo: "))

    # Ciclo for para construir el triángulo
    for i in range(1, altura + 1):
        print("*" * i)

def cuadrado():
    separador()
    print("🟦 CUADRADO\n")
    lado = int(input("Digita el tamaño del lado: "))

    # Doble for para dibujar el cuadrado
    for i in range(lado):
        print("* " * lado)

def triangulo_invertido():
    separador()
    print("🔻 TRIÁNGULO INVERTIDO\n")
    altura = int(input("Digita la altura del triángulo invertido: "))

    for i in range(altura, 0, -1):
        print("*" * i)

def main():
    while True:
        menu()
        opcion = input("Elige una opción: ")

        if opcion == "1":
            triangulo_normal()
        elif opcion == "2":
            cuadrado()
        elif opcion == "3":
            triangulo_invertido()
        elif opcion == "0":
            print("¡Gracias por usar el generador! 👋")
            break
        else:
            print("Opción no válida, intenta nuevamente.")

        separador()

main()