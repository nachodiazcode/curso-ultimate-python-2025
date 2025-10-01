comando = ""

print("Bienvenido a la Calculadora")
print("Para salir, escribe salir")
print("Las operaciones son suma, resta, multi y div")

while comando.lower() != 'salir':

    operacion = input("Elije operación (suma, resta, multi, dividir) ")

    n1 = int(input("ingrese un primer numero"))
    n2 = int(input("ingrese un segundo numero"))

    if operacion.lower() == "salir":
        break

    if operacion == "suma":
        resultado = n1 + n2
        print(f"La suma de {n1} + {n2} es {resultado}")
    elif operacion == "resta":
        resultado = n1 - n2
        print(f"La resta de {n1} + {n2} es {resultado}")
    elif operacion == "multi":
        resultado = n1 * n2
        print(f"La multiplicación de {n1} * {n2} es {resultado}")
    elif operacion == "div":
        if n2 == 0:
            print(f"no se puede dividir enter 0")
        else:
            resultado = n1 / n2
            print(f"La división entre {n1} / {n2} es {resultado}")
    else:
        print("operación no valida ")

    print("----")
