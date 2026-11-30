"""Simulación de lógica de control del tanque, basada en la Tarea 2."""


def evaluar_nivel(nivel):
    """Retornar nivel siguiente, mensaje y estado de monitoreo."""
    if nivel == 0 or nivel == 100:
        return nivel, "ERROR: Falla de lectura del sensor", False
    if nivel < 15:
        return nivel + 5, "Control: Bomba encendida - Nivel bajo", True
    if 15 <= nivel <= 85:
        return nivel + 2, "Control: Operación hidráulica normal", True
    return nivel - 4, "Control: Bomba apagada - Tanque lleno", True


def simular_bombeo(nivel, max_muestras):
    """Simular hasta el límite de muestras o la detección de una falla."""
    if (
        isinstance(nivel, bool)
        or not isinstance(nivel, int)
        or not 0 <= nivel <= 100
    ):
        raise ValueError("El nivel debe ser un entero entre 0 y 100.")
    if (
        isinstance(max_muestras, bool)
        or not isinstance(max_muestras, int)
        or max_muestras < 1
    ):
        raise ValueError(
            "El número de muestras debe ser un entero positivo."
        )
    monitoreo = True
    contador = 0
    registros = []
    while monitoreo and contador < max_muestras:
        nivel, mensaje, monitoreo = evaluar_nivel(nivel)
        contador += 1
        registros.append((contador, nivel, mensaje))
    return nivel, registros, monitoreo


def consultar_bombeo():
    """Solicitar entradas y mostrar las acciones de la simulación."""
    try:
        nivel = int(input("Ingrese el nivel inicial del tanque (0-100): "))
        muestras = int(input("Ingrese el número máximo de muestras: "))
        nivel, registros, _ = simular_bombeo(nivel, muestras)
    except ValueError:
        print("Ingrese un nivel entero de 0 a 100 y muestras positivas.")
        return
    for contador, nivel_muestra, mensaje in registros:
        print(f"Muestra {contador}: {mensaje} | Nivel: {nivel_muestra}%")
    print("Monitoreo finalizado.")
    print("Número de muestras realizadas:", len(registros))
    print("Nivel final del tanque:", nivel)


if __name__ == "__main__":
    consultar_bombeo()
