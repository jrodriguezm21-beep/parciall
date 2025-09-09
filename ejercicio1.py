# Jeisson Camilo Rodriguez Muñoz - - Aplicaciones web II

def tabla():

    numero = int(input("Ingrese un numero positivo"))

    if numero <= 0:
        print("ingresa numero positivo")
    else:

        for i in range(1, numero + 1):
            print(f"Tabla del {i}")

            for tn in range(1, numero + 1):  
                print(f"{i} x {tn} = {i * tn}")

    print(f"La tabla más larga fue la del {numero}")


tabla()