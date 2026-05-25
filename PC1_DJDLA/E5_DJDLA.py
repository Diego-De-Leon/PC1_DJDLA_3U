# PC1_DJDLA
# Tuplas en Python - DJDLA
# Diego José De León Alvarado
# Ejercicio5 - DJDLA

# Importamos la libreria - DJDLA
import pyfiglet

# Creamos una variable titulo que almacene lo que vamos a mostrar en pantalla - DJDLA
Titulo = pyfiglet.figlet_format("Diego De Leon")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTGREEN_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Tupla que contiene las opciones del menu como pares(codigo, descripcion) - DJDLA
Menu_Soporte = (
    ("1", "Ver tickets abiertos 📂"),
    ("2", "Registrar nuevo ticket 📄"),
    ("3", "Cerrar ticket 🔒"),
    ("4", "Salir del sistema 👋💨")
)
# Titulo del sistema - DJDLA
print("🛠️ Menú de soporte técnico ⚒️")

# Mostramos cada opcion usando un ciclo - DJDLA
for Codigo, Descripcion in Menu_Soporte:
    print(f"{Codigo}, {Descripcion}")

# Iniciamos un bucle para que el usuario interactue - DJDLA
while True:
    # Solicitamos una opcion - DJDLA
    Opcion = input("Seleccione una opcion (1-4): ")

    # Evaluamos cada opcion usando condicionales - DJDLA
    if Opcion == "1":
        print(" 📁 Mostrando tickets abiertos...")
    elif Opcion == "2":
        print("💾 Inciando registro de nuevo ticket...")
    elif Opcion == "3":
        print("✅ Ticket cerrado correctamente.")
    elif Opcion == "4":
        print("Saliendo del sistema ¡¡Gracias!!")
        break # Rompemos el bucle while True - DJDLA
    else:
        print("❌ Opcion invalida. Intentelo de nuevo")