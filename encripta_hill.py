from hill import *

def ajustar_mensaje(mensaje):
    tam_mensaje_entre_tres = len(mensaje) // 3
    espacios_faltantes = " " * (3 * (tam_mensaje_entre_tres + 1) - len(mensaje))
    ajustar_espacios = "" if len(mensaje) % 3 == 0 else espacios_faltantes
    ajustar_mensaje = mensaje + ajustar_espacios
    return ajustar_mensaje

def principal():
    clave = [[35, 53, 12], [12, 21, 5],[2, 4, 1]]
    mensaje = input("Escribe tu mensaje a encriptar: ")
    diccionario = mapear_alfabeto()
    mensaje_ajustado = ajustar_mensaje(mensaje)
    matriz_letras = llenar_matriz(mensaje_ajustado)
    matriz_numeros = convertir_matriz_a_numeros(matriz_letras,diccionario)
    producto_matrices = multiplicar_matrices(clave, matriz_numeros)
    matriz_ajustada = matriz_mod_27(producto_matrices)
    print(mensaje_final(matriz_ajustada,diccionario))

principal()