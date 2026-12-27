"""
Bucles: for y while.

for recorre una secuencia (lista, texto, range...).
while repite mientras la condición sea verdadera.
break sale del bucle; continue salta a la siguiente vuelta.
"""

def main():
    # for con range(inicio, fin, paso) — el fin NO se incluye
    for i in range(5):
        print(i, end=" ")              # 0 1 2 3 4
    print()
    print(list(range(2, 11, 2)))       # [2, 4, 6, 8, 10]

    # enumerate: índice + valor a la vez
    frutas = ["manzana", "pera", "uva"]
    for indice, fruta in enumerate(frutas, start=1):
        print(indice, fruta)

    # zip: recorrer dos listas en paralelo
    nombres = ["Ana", "Luis"]
    edades = [30, 25]
    for nombre, edad in zip(nombres, edades):
        print(f"{nombre} tiene {edad} años")

    # while con contador
    cuenta = 3
    while cuenta > 0:
        print("Cuenta atrás:", cuenta)
        cuenta -= 1

    # break y continue
    for n in range(1, 11):
        if n % 2 == 0:
            continue                   # salta los pares
        if n > 7:
            break                      # se detiene en el 9
        print("Impar:", n)             # 1, 3, 5, 7

    # else en un bucle: se ejecuta si NO hubo break
    for n in [2, 4, 6]:
        if n % 2 == 1:
            print("Hay un impar")
            break
    else:
        print("Todos pares")

    # Error común: olvidar actualizar la condición del while -> bucle infinito

if __name__ == "__main__":
    main()
