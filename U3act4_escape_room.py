energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

racha_forzar = 0

nombre = input("ingrese nombre del agente: ")
while not nombre.isalpha():
    nombre = input("error... ingrese solo letras: ")

print(f"\nBienvenido agente {nombre}\n")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:

    #bloqueo por alarma
    if alarma and tiempo <= 3:
        print("Sistema bloqueado por alarma. PERDISTE.")
        break

    print("\n--- ESTADO ---")
    print(f"Energía: {energia}")
    print(f"Tiempo: {tiempo}")
    print(f"Cerraduras abiertas: {cerraduras_abiertas}")
    print(f"Alarma: {alarma}")
    print(f"Código parcial: {codigo_parcial}")


    print("\n1. Forzar cerradura (-20 energía, -2 tiempo)")
    print("2. Hackear panel (-10 energía, -3 tiempo)")
    print("3. Descansar (+15 energía, -1 tiempo)")

    opcion = input("Elegí una opción: ")
    while not opcion.isdigit() or int(opcion) not in [1, 2, 3]:
        opcion = input("Error. Elegí 1, 2 o 3: ")

    opcion = int(opcion)

    #forzar
    if opcion == 1:
        racha_forzar += 1

        #spam
        if racha_forzar == 3:
            energia -= 20
            tiempo -= 2
            alarma = True
            print("Forzaste 3 veces seguidas. La cerradura se trabó y se activó la alarma.")
            racha_forzar = 0
            continue

        #alarma
        if energia <= 40:
            num = input("riesgo de alarma. elegi un número del 1 al 3: ")
            while not num.isdigit() or int(num) not in [1, 2, 3]:
                num = input("error. Elegí 1, 2 o 3: ")
            if int(num) == 3:
                alarma = True
                print("Se activó la alarma")
            else:
                alarma = False
                print("Te salvaste por poco.")

        energia -= 20
        tiempo -= 2

        if not alarma:
            cerraduras_abiertas += 1
            print("Abriste una cerradura.")

    #hackeo
    elif opcion == 2:
        energia -= 10
        tiempo -= 3
        racha_forzar = 0

        print("Hackeando...")
        for i in range(4):
            print(f"Progreso {i+1}/4")
            codigo_parcial += "A"

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("Código completo. Se abrió una cerradura.")
            codigo_parcial = ""

    #descanso
    elif opcion == 3:
        tiempo -= 1
        racha_forzar = 0

        if alarma:
            energia -= 10
            print("Descansar con alarma activa consume 10 de energía extra")

        energia += 15
        if energia > 100:
            energia = 100

    if energia < 0:
        energia = 0
    if tiempo < 0:
        tiempo = 0
print("\nRESULTADO")
if cerraduras_abiertas == 3:
    print("VICTORIA: abriste la boveda.")
elif energia <= 0 or tiempo <= 0:
    print("DERROTA:te quedaste sin energía o tiempo.")
elif alarma and tiempo <= 3:
    print("DERROTA:sistema bloqueado por alarma.")