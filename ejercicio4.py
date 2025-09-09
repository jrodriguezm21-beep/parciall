# Jeisson Camilo Rodriguez Muñoz - - Aplicaciones web II

while True:

    try:
        saldo =int(input("ingrese su dinero"))
        monto_re = input("Ingrese monto a retirar")

        if not monto_re.isdigit():
            raise ValueError("Error debe ingresa un numero valido")
        
        monto_re = int(monto_re)


        if monto_re < 0:
            print("error no se permiten valore negativos")
        elif monto_re >saldo:
            print("saldo insuficiente")
        else:
            saldo_actualizado = saldo - monto_re
            print(f"retiro exitoso su saldo actual es {saldo_actualizado}")

    except ValueError as er:
        print(er)
    except Exception as er:
        print(f"error {er}")
