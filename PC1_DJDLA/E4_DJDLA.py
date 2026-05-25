# PC1_DJDLA
# Tuplas en Python - DJDLA
# Diego José De León Alvarado
# Ejercicio4 - DJDLA

# Importamos la libreria - DJDLA
import pyfiglet

# Creamos una variable titulo que almacene lo que vamos a mostrar en pantalla - DJDLA
Titulo = pyfiglet.figlet_format("Diego De Leon")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTGREEN_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Definimos tuplas con los nombres de empleados presentes por dia - DJDLA
Lunes = ("Diego", "Byron", "Abigail")
Martes = ("Diego", "Alan", "Byron")
Miercoles = ("Abigail", "Byron", "Damian")
Jueves = ("Diego", "Abigail", "Alan")
Viernes = ("Byron", "Damian", "Alan")
# Solicitamos al usuario el nombre del empleado a revisar - DJDLA
Nombre = input("Ingrese el nombre del empleado para revisar su asistencia: ")
# Inicializamos el contador de dias presente - DJDLA
Presente = 0
# Verificamos si el empleado estuvo presente cada dia - DJDLA
if Nombre in Lunes:
    Presente += 1
if Nombre in Martes:
    Presente += 1
if Nombre in Miercoles:
    Presente += 1
if Nombre in Jueves:
    Presente += 1
if Nombre in Viernes:
    Presente += 1
# Mostramos cuantos dias asistio el empleado - DJDLA
print(f"{Nombre} Asistio {Presente} dias esta semana")
