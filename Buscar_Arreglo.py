# Buscar un elemento en un arreglo de 10 elementos

print("Ingresa 10 números para el arreglo:")
arreglo = []

for i in range(10):
    numero = int(input(f"  Elemento {i+1}: "))
    arreglo.append(numero)


print(f"\nArreglo: {arreglo}")


buscar = int(input("\n¿Qué número deseas buscar? "))


encontrado = False
for i in range(len(arreglo)):
    if arreglo[i] == buscar:
        encontrado = True
        posicion = i
        break

if encontrado:
    print(f"✔ El número {buscar} SÍ está en el arreglo (posición {posicion}).")
else:
    print(f"✘ El número {buscar} NO está en el arreglo.")