nombre = input("Cliente: ")
while not nombre.isalpha() or nombre == "":
    nombre = input("error... Ingrese solo letras: ")

cantidad = input("Cantidad de productos: ")
while not cantidad.isdigit() or int(cantidad) <= 0:
    cantidad = input("error... Ingrese un número mayor a 0: ")
cantidad = int(cantidad)

total = 0
total_desc = 0

for i in range(1, cantidad + 1):
    precio = input(f"Producto {i} - Precio: ")
    while not precio.isdigit():
        precio = input("error... ingrese número:")
    
    precio = int(precio)

    desc = input("Descuento (S/N): ").lower()
    while desc != "s" and desc != "n":
        desc = input("error... ingrese S o N:").lower()

    total += precio

    if desc == "s":
        total_desc += precio * 0.9
    else:
        total_desc += precio

ahorro = total - total_desc
promedio = total_desc / cantidad

print("\nRESULTADO")
print("Total sin descuento:", total)
print("Total con descuento:", round(total_desc, 2))
print("Ahorras:", round(ahorro, 2))
print("Promedio:", round(promedio, 2))