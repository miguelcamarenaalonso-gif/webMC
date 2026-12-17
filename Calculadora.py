while True:
    operacion = input("Escribe una multiplicación (o 'salir'): ")

    if operacion == "salir":
        break

    try:
        a, b = operacion.split("*")
        print(f"{operacion} = {float(a) * float(b)}")
    except ValueError:
        print("Formato no válido. Ejemplo: 6*7")

    operacion = input("Operación (o 'salir'): ")
    if operacion == "salir":
        break
    try:
        print(eval(operacion))
    except Exception:
        print("Operación no válida")