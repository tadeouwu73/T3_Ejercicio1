laberinto = [
    ['F', 1, 1, 1, 0, 1, 1, 1, 1],
    [-2, 0, 0, -1, 0, 1, 0, 1, 0],
    [1, 1, 0, 1, 1, 1, 0, 1, 0],
    [0, 1, 0, -1, 0, 0, 0, -1, 0],
    [1, 1, 1, 1, 1, 1, 1, 1, 0],
    [-1, 0, 0, 0, 0, 0, 0, 1, 1],
    [1, 1, 1, 1, -1, 1, 1, 1, 0],
    [1, 0, 0, 1, 0, 1, 0, 1, 0],
    ['I', 1, -1, 1, 1, 1, 0, 1, 1]
]

FILAS = 9
COLUMNAS = 9


for i in range(FILAS):
    for j in range(COLUMNAS):
        if laberinto[i][j] == 'I':
            inicio = (i, j)
        elif laberinto[i][j] == 'F':
            fin = (i, j)


movimientos = [
    (1, 0),   
    (0, 1),  
    (-1, 0),  
    (0, -1)   
]

camino = []
encontrado = False

def backtracking(fila, columna, vidas, visitados):

    global encontrado

    if encontrado:
        return

    
    if (fila, columna) == fin:
        camino.append((fila, columna))
        encontrado = True
        return

    visitados.add((fila, columna))
    camino.append((fila, columna))

    print(f"Posición: ({fila},{columna}) | Vidas: {vidas}")

    for df, dc in movimientos:

        nf = fila + df
        nc = columna + dc

        if 0 <= nf < FILAS and 0 <= nc < COLUMNAS:

            if (nf, nc) not in visitados:

                valor = laberinto[nf][nc]

                if valor == 0:
                    continue

                nuevas_vidas = vidas

                if valor == -1:
                    nuevas_vidas -= 1

                elif valor == -2:
                    nuevas_vidas -= 2


                if nuevas_vidas > 0:

                    backtracking(
                        nf,
                        nc,
                        nuevas_vidas,
                        visitados
                    )

                    if encontrado:
                        return

    camino.pop()
    visitados.remove((fila, columna))


print("LABERINTO ORIGINAL:\n")
for fila in laberinto:
    print(fila)

print("\nBuscando salida...\n")

backtracking(
    inicio[0],
    inicio[1],
    3,       
    set()
)

if encontrado:

    print("\nCAMINO ENCONTRADO:\n")

    for paso in camino:
        print(paso)

    solucion = [[' ' for _ in range(COLUMNAS)] for _ in range(FILAS)]

    for f, c in camino:
        solucion[f][c] = '*'

    solucion[inicio[0]][inicio[1]] = 'I'
    solucion[fin[0]][fin[1]] = 'F'

    print("\nMATRIZ SOLUCIÓN:\n")

    for fila in solucion:
        print(fila)

else:
    print("\nNo existe un camino válido para salir del laberinto.")