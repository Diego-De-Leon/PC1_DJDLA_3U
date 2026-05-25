# PC1_DJDLA
# Tuplas en Python - DJDLA
# Diego José De León Alvarado
# Ejercicio2 - DJDLA

# Importamos la libreria - DJDLA
import pyfiglet
# Creamos una variable titulo que almacene lo que vamos a mostrar en pantalla - DJDLA
Titulo = pyfiglet.figlet_format("Diego De Leon")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTGREEN_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Creamos una tupla de Tuplas, cada una con nombre y precio de producto - DJDLA
Productos = (("Laptop", 6500), ("Monitor", 1800), ("Teclado", 250), ("Mouse", 120), ("Audifonos", 220), ("Celular Xiamoi", 950), ("Smartwatch", 420), ("Dron", 7550))

# Mostramos titulo del listado - DJDLA
print("Lista de productos tecnologicos disponibles: ")

# Recorremos la tupla principal con un ciclo - DJDLA
for Producto, Precio in Productos:
    # Imprimimos cada producto con su precio formateado - DJDLA
    print(f"- {Producto}: Q{Precio}")

