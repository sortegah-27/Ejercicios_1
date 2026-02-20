P = float(input("Capital Principal (P): "))
r = float(input("Tasa de interes anual en decimal (r): "))
n = float(input("Número de veces que se apilca el interes al año (n): "))
t = float(input("Número de años (t): "))

A = P*(1+r/n)**(n*t)

print(f"\nEl monto final es: ${A:.2f}")