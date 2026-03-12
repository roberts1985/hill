import string

def mapear_alfabeto():
    abcedario = string.ascii_lowercase + " "
    return {c: ind for ind, c in enumerate(abcedario)}

def llenar_matriz(mensaje):
    matriz = [list(mensaje[i:i+3]) for i in range(0,len(mensaje),3)]
    return [[matriz[i][j] for i in range(len(matriz))] for j in range(3)]

def convertir_matriz_a_numeros(matriz, dicc):
    return [[dicc[dato] for dato in fila] for fila in matriz]

def matriz_mod_27(matriz):
    return [[dato % 27 for dato in fila] for fila in matriz]

def multiplicar_matrices(A, B):
    # Número de filas de A
    filas_A = len(A)
    # Número de columnas de A
    columnas_A = len(A[0])
    
    # Número de filas de B
    filas_B = len(B)
    # Número de columnas de B
    columnas_B = len(B[0])
    
    # Verificamos si la multiplicación es posible
    if columnas_A != filas_B:
        raise ValueError("No se pueden multiplicar las matrices: dimensiones incompatibles")
    
    # Creamos la matriz resultado llena de ceros
    resultado = [[0 for _ in range(columnas_B)] for _ in range(filas_A)]
    
    # Multiplicación de matrices
    for i in range(filas_A):
        for j in range(columnas_B):
            for k in range(columnas_A):
                resultado[i][j] += A[i][k] * B[k][j]
    
    return resultado

def obtener_clave(dic, valor):
    for clave, val in dic.items():
        if val == valor:
            return clave
    return None

def mensaje_final(matriz,diccionario):
    frase_desifrada = ""
    for j in range(len(matriz[0])):
        for i in range(3):
            clave = obtener_clave(diccionario, matriz[i][j])
            frase_desifrada = frase_desifrada + clave
    return frase_desifrada