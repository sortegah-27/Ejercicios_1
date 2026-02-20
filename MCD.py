
a = int(input("Ingresa el primer número: "))
b = int(input("Ingresa el segundo número: "))


num1, num2 = a, b

while b != 0:
    a, b = b, a % b

print(f"\nEl MCD de {num1} y {num2} es: {a}")