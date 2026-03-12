from hill import *

def principal():
    inversa_clave = [[1, -5, 13], [-2, 11, -31], [6, -34, 99]]
    mensaje_encriptado = input("Escribe el mensaje a desencriptar: ")
    diccionario = mapear_alfabeto()
    matriz_letras = llenar_matriz(mensaje_encriptado)
    matriz_numeros = convertir_matriz_a_numeros(matriz_letras,diccionario)
    inversa_ajustada = matriz_mod_27(inversa_clave)
    producto_matrices = multiplicar_matrices(inversa_ajustada, matriz_numeros)
    matriz_ajustada = matriz_mod_27(producto_matrices)
    print(mensaje_final(matriz_ajustada,diccionario))

principal()