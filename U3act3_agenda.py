lunes1 = lunes2 = lunes3 = lunes4 = ""
martes1 = martes2 = martes3 = ""

# nombre operador
operador = input("Nombre del operador: ")

while not operador.replace(" ", "").isalpha() or operador.strip() == "":
    operador = input("Error: solo letras: ")

operador = operador.lower()
print("Bienvenido", operador)

#menu
while True:
    print("\n1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Salir")

    op = input("Opción: ")

    while not op.isdigit() or int(op) < 1 or int(op) > 5:
        op = input("Error (1-5): ")

    op = int(op)

    #reservar
    if op == 1:
        dia = input("1=Lunes 2=Martes: ")

        while dia not in ["1", "2"]:
            dia = input("Error (1 o 2): ")

        nombre = input("Nombre del paciente: ")

        while not nombre.replace(" ", "").isalpha() or nombre.strip() == "":
            nombre = input("Error: solo letras: ")

        nombre = nombre.lower()

        if dia == "1":
            if nombre in [lunes1, lunes2, lunes3, lunes4]:
                print("Ya existe en Lunes")
            elif lunes1 == "":
                lunes1 = nombre
            elif lunes2 == "":
                lunes2 = nombre
            elif lunes3 == "":
                lunes3 = nombre
            elif lunes4 == "":
                lunes4 = nombre
            else:
                print("Lunes completo")

        else:
            if nombre in [martes1, martes2, martes3]:
                print("Ya existe en Martes")
            elif martes1 == "":
                martes1 = nombre
            elif martes2 == "":
                martes2 = nombre
            elif martes3 == "":
                martes3 = nombre
            else:
                print("Martes completo")

#cancelaar el turno
    elif op == 2:
        dia = input("1=Lunes 2=Martes: ")

        while dia not in ["1", "2"]:
            dia = input("Error (1 o 2): ")

        nombre = input("Nombre a cancelar: ")

        while not nombre.replace(" ", "").isalpha() or nombre.strip() == "":
            nombre = input("Error: solo letras: ")

        nombre = nombre.lower()

        if dia == "1":
            if nombre == lunes1:
                lunes1 = ""
            elif nombre == lunes2:
                lunes2 = ""
            elif nombre == lunes3:
                lunes3 = ""
            elif nombre == lunes4:
                lunes4 = ""
            else:
                print("No encontrado")

        else:
            if nombre == martes1:
                martes1 = ""
            elif nombre == martes2:
                martes2 = ""
            elif nombre == martes3:
                martes3 = ""
            else:
                print("No encontrado")

#agenda completa
    elif op == 3:
        dia = input("1=Lunes 2=Martes: ")

        while dia not in ["1", "2"]:
            dia = input("Error (1 o 2): ")

        if dia == "1":
            print("\nLunes:")
            print("1:", lunes1 or "(libre)")
            print("2:", lunes2 or "(libre)")
            print("3:", lunes3 or "(libre)")
            print("4:", lunes4 or "(libre)")
        else:
            print("\nMartes:")
            print("1:", martes1 or "(libre)")
            print("2:", martes2 or "(libre)")
            print("3:", martes3 or "(libre)")

#resumen
    elif op == 4:
        ocup_lunes = sum([lunes1 != "", lunes2 != "", lunes3 != "", lunes4 != ""])
        ocup_martes = sum([martes1 != "", martes2 != "", martes3 != ""])

        print("\nResumen:")
        print("Lunes - Ocupados:", ocup_lunes, "| Libres:", 4 - ocup_lunes)
        print("Martes - Ocupados:", ocup_martes, "| Libres:", 3 - ocup_martes)

        if ocup_lunes > ocup_martes:
            print("Más turnos: Lunes")
        elif ocup_martes > ocup_lunes:
            print("Más turnos: Martes")
        else:
            print("Empate")
    elif op == 5:
        print("Sistema cerrado.")
        break