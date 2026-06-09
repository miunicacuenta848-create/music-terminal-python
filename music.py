import time
import os

os.system("clear")

azul = "\033[94m"
verde = "\033[92m"
rojo = "\033[91m"
amarillo = "\033[93m"
reset = "\033[0m"

print(azul + r"""
╔════════════════════════════╗
║     🎧 MUSIC TERMINAL      ║
║      Python Project        ║
╚════════════════════════════╝
""" + reset)

print(amarillo + """
[1] 🎵 Harvey
[2] 🎵 Stress Relief
[3] 🚪 Salir
""" + reset)

op = input("Selecciona una opción: ")

if op == "1":
    song = "Harvey"
elif op == "2":
    song = "Stress Relief"
elif op == "3":
    print(rojo + "Saliendo..." + reset)
    exit()
else:
    print(rojo + "Opción incorrecta" + reset)
    exit()

print(verde + "\n▶ Proyecto iniciado: " + song + reset)

for i in range(1, 11):
    print("█" * i)
    time.sleep(0.2)

print(azul + """
╔══════════════════╗
║  FIN DEL PROGRAMA ║
╚══════════════════╝
""" + reset)

