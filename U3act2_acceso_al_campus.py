usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 0

while intentos < 3:
    print(f"Intento {intentos+1}/3 - Usuario: ", end="")
    usuario = input()
    clave = input("Clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso concedido.")
        break
    else:
        print("Error: credenciales inválidas.")
        intentos += 1

if intentos == 3:
    print("Cuenta bloqueada.")
else:
    while True:
        print("1) Estado  2) Cambiar clave  3) Mensaje  4) Salir")
        op = input("Opción: ")

        if not op.isdigit():
            print("Error: ingrese un número válido.")
            continue

        op = int(op)

        if op < 1 or op > 4:
            print("Error: opción fuera de rango.")
            continue

        if op == 1:
            print("Inscripto")

        elif op == 2:
            nueva = input("Nueva clave: ")

            if len(nueva) < 6:
                print("Error: mínimo 6 caracteres.")
            else:
                repetir = input("Confirmar clave: ")
                if nueva == repetir:
                    clave_correcta = nueva
                    print("Clave cambiada correctamente.")
                else:
                    print("Error: las claves no coinciden.")

        elif op == 3:
            print("Seguí así, vas muy bien.")

        elif op == 4:
            print("Salir")
            break