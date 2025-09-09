# Jeisson Camilo Rodriguez Muñoz - - Aplicaciones web II

def calcular_impuesto(valor, impuesto=19):


    return valor + (valor * impuesto / 100)
T=0

print("ingresar precio al menos 3 productos")

for i in range (1,4):
    precio_p = float(input(f"producto {i} $:"))
    precio_f = calcular_impuesto(precio_p)
    print(f"precio con impuesto {precio_f:.2f}")
    T += precio_f
print(f"total con impuesto {T:.2f}")
