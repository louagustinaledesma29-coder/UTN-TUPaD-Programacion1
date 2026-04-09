print(" BIENVENIDO A LA ARENA ")

nombre = input("Nombre del Gladiador: ")
while not nombre.isalpha():
    nombre = input("ERROR: Solo se permiten letras. ")

vida_jugador = 100
vida_enemigo = 100
pociones = 3
danio_pesado = 15
danio_enemigo = 12
turno_jugador = True  

print("\n=== INICIO DEL COMBATE ===")

while vida_jugador > 0 and vida_enemigo > 0:

    print(f"\n{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")

    if turno_jugador:

        print("Elige acción:")
        print("1. Ataque Pesado")
        print("2. Ráfaga Veloz")
        print("3. Curar")

        opcion = input("Opción: ")
        while not opcion.isdigit() or int(opcion) not in [1, 2, 3]:
            opcion = input("error: Ingrese un número válido (1, 2 o 3): ")

        opcion = int(opcion)

        # opcion 1
        if opcion == 1:
            danio = danio_pesado

            if vida_enemigo < 20:
                danio = int(danio * 1.5)
                print("¡Golpe crítico!")

            vida_enemigo -= danio
            print(f"¡Atacaste al enemigo por {danio} puntos de daño!")

        #opcion 2
        elif opcion == 2:
            print(">> ¡Inicias una ráfaga de golpes!")
            for i in range(3):
                vida_enemigo -= 5
                print("> Golpe conectado por 5 de daño")

        #opcion 3
        elif opcion == 3:
            if pociones > 0:
                vida_jugador += 30
                pociones = pociones-1
                print("Te curaste 30 puntos de vida.")
            else:
                print("¡No quedan pociones!")

        if vida_enemigo < 0:
            vida_enemigo = 0

        #verificar muerte
        if vida_enemigo > 0:
            turno_jugador = False

    # turno enemigo
    else:
        print("\nTurno del enemigo...")
        vida_jugador -= danio_enemigo
        print(f"¡El enemigo te atacó por {danio_enemigo} puntos de daño!")

        if vida_jugador < 0:
            vida_jugador = 0

        turno_jugador = True
#result
print("\nFIN DEL COMBATE ")
if vida_jugador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")