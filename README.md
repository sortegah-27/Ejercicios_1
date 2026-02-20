# Ejercicios_1

1. Interés Compuesto interes_compuesto.py
Calcula el monto final de una inversión usando la fórmula A = P(1 + r/n)^(nt). El usuario ingresa 4 valores: el capital inicial (P), la tasa de interés anual en decimal (r), el número de veces que se aplica el interés al año (n) y el número de años (t). El programa multiplica el capital por la tasa compuesta elevada al número total de períodos, lo que simula cómo crece el dinero cuando los intereses se reinvierten.

2. Máximo Común Divisor mcd.py
Encuentra el MCD de dos números usando el algoritmo de Euclides. El principio es que el MCD de dos números no cambia si el mayor se reemplaza por el residuo de dividirlo entre el menor. El programa repite esta operación en un bucle while hasta que el residuo es 0, momento en el que el otro número es el MCD. Es mucho más eficiente que revisar todos los divisores posibles.

3. Buscar elemento en arreglo buscar_elemento.py
El usuario llena manualmente un arreglo de 10 números y luego ingresa un número a buscar. El programa recorre el arreglo posición por posición comparando cada elemento con el número buscado, esto se conoce como búsqueda lineal. Si lo encuentra, muestra la posición donde está. Si no, informa que el número no existe en el arreglo.

4. Palindrome Number palindrome.py
Determina si un número es palíndromo, es decir, que se lee igual de izquierda a derecha que de derecha a izquierda (ejemplo: 121). El programa descarta de inmediato los números negativos y los que terminan en 0, ya que nunca pueden ser palíndromos. Luego invierte solo la mitad del número comparándola con la otra mitad, lo que lo hace más eficiente que invertir el número completo o convertirlo a string.

5. Two Sum two_sum.py
Dado un arreglo de números y un valor target, encuentra los índices de los dos números que sumados dan el target. En lugar de comparar todos los pares posibles (O(n²)), usa un diccionario que guarda cada número y su índice. Por cada número calcula su complemento target - num y lo busca en el diccionario. Si lo encuentra, retorna ambos índices. Esto lo hace mucho más eficiente con una complejidad de O(n).
