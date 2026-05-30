import random

def crear_matriz(n):
    matriz = []
    for i in range(n):
        fila = []
        for j in range(n):
            fila.append(random.randint(99, 999))
        matriz.append(fila)
    return matriz

def mostrar_matriz(matriz):
    n = len(matriz)
    ancho = 5 

    print("┌" + ("─" * ancho + "┬") * (n - 1) + "─" * ancho + "┐")

    for i, fila in enumerate(matriz):
        fila_str = "│"
        for num in fila:
            fila_str += f"{num:^{ancho}}│"
        print(fila_str)
        if i < n - 1:
            print("├" + ("─" * ancho + "┼") * (n - 1) + "─" * ancho + "┤")
        else:
            print("└" + ("─" * ancho + "┴") * (n - 1) + "─" * ancho + "┘")

def es_multiplo(numero):
    if numero % 5 == 0 or numero % 7 == 0:
        return 1
    return 0

def contar_en_fila(fila, inicio, fin):
    if inicio == fin:
        return es_multiplo(fila[inicio])
    medio = (inicio + fin) // 2

    izquierda = contar_en_fila(fila, inicio, medio)
    derecha   = contar_en_fila(fila, medio + 1, fin)

    return izquierda + derecha

def contar_en_matriz(matriz, fila_inicio, fila_fin):
    n_columnas = len(matriz[0])

    if fila_inicio == fila_fin:
        return contar_en_fila(matriz[fila_inicio], 0, n_columnas - 1)

    medio = (fila_inicio + fila_fin) // 2

    arriba = contar_en_matriz(matriz, fila_inicio, medio)
    abajo  = contar_en_matriz(matriz, medio + 1, fila_fin)

    return arriba + abajo

def main():
    print("   MATRIZ N×N  –  DIVIDE Y VENCERÁS")

    while True:
        try:
            n = int(input("¿Cuántos elementos por lado debe tener la matriz? "))
            if n < 1:
                print("El número debe ser mayor o igual a 1.")
            else:
                break
        except ValueError:
            print("Por favor ingresa un número entero válido.")

    print(f"Matriz {n}×{n} con números aleatorios entre 99 y 999:")
    matriz = crear_matriz(n)
    mostrar_matriz(matriz)

    total = contar_en_matriz(matriz, 0, n - 1)

    print(f"Cantidad de números múltiplos de 5 o 7: {total}")
    print(f"   (de un total de {n * n} elementos en la matriz)")

if __name__ == "__main__":
    main()
