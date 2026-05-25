# PC1_DJDLA
# Tuplas en Python - DJDLA
# Diego José De León Alvarado
# Ejercicio3 - DJDLA

# Importamos la libreria - DJDLA
import pyfiglet
# Creamos una variable titulo que almacene lo que vamos a mostrar en pantalla - DJDLA
Titulo = pyfiglet.figlet_format("Diego De Leon")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTGREEN_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Tupla que contiene los salarios de los empleados - DJDLA
Salarios = (5000, 6200, 4800, 7100, 5900)

# Inisializamos la suma total - DJDLA
Total = 0

# Recorremos la tupla y sumamos cada salario - DJDLA
for Salario in Salarios:
    Total += Salario

# Mostramos el total acumulado - DJDLA
print("Total de salarios a apagar este mes: Q", Total)