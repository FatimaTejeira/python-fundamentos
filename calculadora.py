def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "No se puede dividir entre cero"
    return a / b

print("=== CALCULADORA BÁSICA ===")

while True:
    num1 = float(input("Ingresa el primer número: "))
    num2 = float(input("Ingresa el segundo número: "))

    operacion = input("Elige operación (+, -, *, /) o 'salir': ")

    if operacion == "salir":
        print("Programa finalizado.")
        break

    if operacion == "+":
        print("Resultado:", sumar(num1, num2))
    elif operacion == "-":
        print("Resultado:", restar(num1, num2))
    elif operacion == "*":
        print("Resultado:", multiplicar(num1, num2))
    elif operacion == "/":
        print("Resultado:", dividir(num1, num2))
    else:
        print("Operación no válida")

    print("---------------------")