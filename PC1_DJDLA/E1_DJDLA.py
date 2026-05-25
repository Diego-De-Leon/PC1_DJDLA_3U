# PC1_DJDLA
# Tuplas en Python - DJDLA
# Diego José De León Alvarado
# Ejercicio1 - DJDLA

# Importamos la libreria - DJDLA
import pyfiglet
# Creamos una variable titulo que almacene lo que vamos a mostrar en pantalla - DJDLA
Titulo = pyfiglet.figlet_format("Diego De Leon")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTGREEN_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)


# Creamos una tupla con los nombres de empleados autorizados - DJDLA
Empleados_Autorizados = ("Diego", "Cesar", "Mateo", "Roberto", "Hector", "Mario", "Erick", "José", "Gabriel", "Marlon" )

# Mensaje de bienvenida al sistema - DJDLA
print("✅ Verificacion de acceso al sistema ")

# Solicitamos el nombre del usuario - DJDLA
Nombre = input("Ingrese su nombre: ")

# Verificamos si el nombre esta dentro de la tupla - DJDLA
if Nombre in Empleados_Autorizados:
    # Si esta, damos acceso - DJDLA
    print(f"Acceso concedido a {Nombre} ✅")
else:
    # Si no esta, denegamos acceso - DJDLA
    print("Acceso denegado. Usuario no autorizado. ❌")