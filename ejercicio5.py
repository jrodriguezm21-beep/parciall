# Jeisson Camilo Rodriguez Muñoz - - Aplicaciones web II

def T_productos(lista):
    return len(lista)

def precio_promedio(lista):
    if len(lista) == 0:
        return 0
    return sum([p["precio"] for p in lista]) / len(lista)

def producto_mas_caro(lista):
    if not lista:
        return None
    return max(lista, key=lambda p: p["precio"])

def producto_mas_barato(lista):
    if not lista:
        return None
    return min(lista, key=lambda p: p["precio"])


productos = []

while True:
    nombre = input("Ingrese el nombre del producto o escribe 'fin' para terminar): ")
    if nombre.lower() == "fin":
        break
    try:
        precio = float(input(f"Ingrese el precio de '{nombre}': "))
        productos.append({"nombre": nombre, "precio": precio})
    except ValueError:
        print("Error: El precio debe ser un número.")

print("Reporte final")
print("Lista de productos:")
for p in productos:
    print(f"- {p['nombre']}: ${p['precio']:.2f}")

print(f"Total de productos: {T_productos(productos)}")
print(f"Precio promedio: ${precio_promedio(productos):.2f}")

caro = producto_mas_caro(productos)
if caro:
    print(f"Producto más caro: {caro['nombre']} (${caro['precio']:.2f})")

barato = producto_mas_barato(productos)
if barato:
    print(f"Producto más barato: {barato['nombre']} (${barato['precio']:.2f})")
