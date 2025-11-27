# # square matrix - matriz cuadrada (n × n)
# square = [[1, 2], [3, 4]]

# # rectangular matrix - matriz rectangular (n × m, n ≠ m)
# rectangular = [[1, 2, 3], [4, 5, 6]]

# # identity matrix - matriz identidad
# identity = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]

# # zero matrix - matriz de ceros
# zeros = [[0, 0], [0, 0]]

# # diagonal matrix - matriz diagonal
# diagonal = [[5, 0, 0], [0, 3, 0], [0, 0, 7]]

# # sparse matrix - matriz dispersa (muchos ceros)
# sparse = [[0, 0, 5], [0, 0, 0], [3, 0, 0]]

# # dense matrix - matriz densa (pocos ceros)
# dense = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

# # upper triangular - triangular superior
# upper = [[1, 2, 3], [0, 4, 5], [0, 0, 6]]

# # lower triangular - triangular inferior
# lower = [[1, 0, 0], [2, 3, 0], [4, 5, 6]]

# # symmetric matrix - matriz simétrica (matrix[i][j] == matrix[j][i])
# symmetric = [[1, 2, 3], [2, 4, 5], [3, 5, 6]]

# ############

# #Creación - LITERAL
# mtx = [
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]

# #Creación 2 - Con list comprehension (CORRECTO)
# rows,cols=5,3
# mtx2=[[0 for j in range(cols)] for i in range(rows)]

# ##ACCESO

# #Modificación
# mtx2[0][1] = 9
# mtx2[2]=[1,2,3]

# #Dimensiones
# row=len(mtx2)
# cols=len(mtx[0])

# ##ITERACIÓN
# mtx=[[1,2,3],
#      [4,5,6],
#      [7,8,9]]

# for fila in mtx:
#     print(fila)
#     for elemento in fila:
#         print(elemento)

# #Con indices
# for i in range(len(mtx)):
#     for j in range(len(mtx[0])):
#         print(f"[{i}][{j}] = {mtx[i][j]}")

# #Con enumerate
# for i,fila in enumerate(mtx):
#     for j, elemento in enumerate(fila):
#         print(f"[{i}][{j}] = {elemento}")

mtx = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
rows,cols = len(mtx), len(mtx[0])

# #Patrones comunes de recorrido

# #Recorrido por columnas: arriba -> abajo | izq -> der
# for j in range(cols):
#     for i in range(rows):
#         print(mtx[i][j])

# # Diagonal Principal
# for i in range(len(mtx)):
#     print(mtx[i][i])

# Diagonal Secundaria
for i in range(cols):
    print(mtx[i][cols-1-i])

# Bordes (perimetro)
# Primera y ultima fila
for j in range(cols):
    print(mtx[0][j], mtx[rows-1][j])
    for i in range(1,rows-1):
        print(mtx[i][0], mtx[i][cols-1])

#Vecinos       (arriba)(abajo)(izq)(der)

def get_neighbors (mtx,i,j):
    rows,cols = len(mtx), len(mtx[0])
    directions = [(-1,0), (1,0), (0,-1), (0,1)]

    return [
        mtx[i+di][j+dj]
        for di, dj in directions
        if (0 <= i+di < rows) and (0 <= j+dj < cols)
    ]

neighbors = get_neighbors(mtx,2,2)
print(neighbors)


#Operaciones Básicas

mtx = [
    [1, 2, 3],
    [4, 5, 6]
]

def transponer(mtx):
    return [[mtx[i][j] for i in range(len(mtx))]
            for j in range (len(mtx[0]))]

print(transponer(mtx))
transpuesta = transponer(mtx)



#CONFUSION

matrix = [[j for j in range(8)] for i in range(2)]
print(transponer(matrix))