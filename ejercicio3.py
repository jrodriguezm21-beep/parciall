# Jeisson Camilo Rodriguez Muñoz - - Aplicaciones web II

def analizar_numeros(*args, **kwargs):

    mostrar_pares = kwargs.get("imprimir_pares", False)
    mostrar_impares = kwargs.get("mostrar_impares", False)

    pares= [numero for numero in args if numero % 2 == 0]
    impares= [numero for numero in args if numero % 2 != 0]

    if mostrar_pares or mostrar_impares:
        if mostrar_pares:
            print(f"pares {pares}(Total: {len(pares)})")
        if mostrar_impares:
            print(f"Números impares: {impares} (Total: {len(impares)})")
    else:
        print("No se seleccionó ninguna opción para mostrar.")

analizar_numeros(1, 2, 3, 4, 5, 6, mostrar_pares=True)

analizar_numeros(1, 2, 3, 4, 5, 6, mostrar_impares=True)

analizar_numeros(10, 11, 12, 13, mostrar_pares=True, mostrar_impares=True)
