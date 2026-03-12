# Proyecto de Álgebra Lineal - Cifrado Hill

Este directorio contiene una implementación en Python del **Cifrado Hill**, un algoritmo criptográfico basado en álgebra lineal que utiliza matrices para encriptar y desencriptar mensajes. También se incluye un script adicional de prueba.

## Archivos

### 1. `hill.py`
Este archivo es el **módulo principal de utilidades**. Contiene todas las matemáticas del cifrado y funciones auxiliares para que el sistema de encriptación funcione en módulo 27.
- **`mapear_alfabeto()`**: Asigna un valor numérico a cada letra del abecedario más el espacio en blanco (0 a 26).
- **`llenar_matriz(mensaje)`** y **`convertir_matriz_a_numeros(matriz, dicc)`**: Dividen el mensaje en bloques de 3 caracteres y los convierten a matrices de valores numéricos para poder operar con ellos.
- **`matriz_mod_27(matriz)`**: Aplica la operación módulo 27 de reducción.
- **`multiplicar_matrices(A, B)`**: Algoritmo para multiplicar matrices fila por columna, controlando que sus tamaños sean compatibles.
- **Funciones de conversión inversa**: `obtener_clave(...)` y `mensaje_final(...)` para reconstruir la matriz numérica nuevamente en un texto cifrado o claro utilizando el diccionario del alfabeto.

### 2. `encripta_hill.py`
Script ejecutable para **encriptar** un mensaje.
- Importa las utilidades de `hill.py`.
- Su matriz clave principal es `[[35, 53, 12], [12, 21, 5], [2, 4, 1]]`.
- Tiene una función `ajustar_mensaje(mensaje)` que asegura que la longitud del mensaje sea forzosamente un múltiplo de 3 agregándole espacios vacíos al final (es decir, relleno / padding).
- Multiplica la matriz de la clave con la matriz del mensaje ajustado y luego le aplica un `matriz_mod_27()`. Emite en pantalla el mensaje cifrado en letras.

### 3. `desencriptar_hill.py`
Script ejecutable para **desencriptar** un mensaje cifrado.
- Importa las utilidades de `hill.py`.
- Contiene una matriz clave inversa en código duro: `[[1, -5, 13], [-2, 11, -31], [6, -34, 99]]`.
- Solicita el mensaje cifrado, convierte sus caracteres a números usando el diccionario de asignaciones.
- Realiza el producto de ambas matrices inversas, aplica la corrección modular y recupera la cadena original en formato de texto.

### 4. `prueba.py`
Un pequeño script independiente, aparentemente sin relación directa con el cifrado Hill.
- **`count_substring(string, sub_string)`**: Función hecha a medida con un ciclo `while` para buscar y contar cuántas veces se repite exactamente una subcadena `sub_string` dentro de un string principal (`string`).

## Cómo Ejecutar

Para utilizar los scripts, necesitas tener instalado Python en tu computadora (Python 3 recomendado).

1. Abre la terminal.
2. Navega (usando `cd`) al directorio donde están ubicados los archivos:
   ```bash
   cd "../algebra lineal"
   ```
3. Ejecuta el script deseado utilizando el comando `python` o `python3`:

**Para encriptar un mensaje:**
```bash
python3 encripta_hill.py
```
*(El programa te pedirá que escribas el mensaje a encriptar).*

**Para desencriptar un mensaje:**
```bash
python3 desencriptar_hill.py
```
*(El programa te pedirá que escribas el mensaje previamente cifrado).*
