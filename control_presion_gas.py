"""Simulación de control de presión en red de gas natural XMLP010BC71"""

LIMITE_LECTURAS = 10
UMBRAL_BAJO_BAR = 2.0
UMBRAL_ALTO_BAR = 4.5
LIMITE_CRITICO_BAR = 6.0


def evaluar_presion_gas(presion_bar):
    """Evaluar una lectura de presión en bar y devolver acción y ajuste."""
    if isinstance(presion_bar, bool) or not isinstance(
        presion_bar, (int, float)
    ):
        raise TypeError("La presión debe ser un valor numérico.")

    if presion_bar > LIMITE_CRITICO_BAR:
        return (
            "CRÍTICO: Ruptura inminente (Presión > 6.0 Bar). Abortar.",
            0.0,
            True,
        )
    if presion_bar < UMBRAL_BAJO_BAR:
        return (
            "Acción: Inyectando presión a la red (inyectar_gas)",
            0.5,
            False,
        )
    if presion_bar <= UMBRAL_ALTO_BAR:
        return (
            "Acción: Flujo nominal estabilizado (flujo_normal)",
            0.1,
            False,
        )
    return (
        "Acción: Purga de emergencia abierta (abrir_escape)",
        -0.8,
        False,
    )


def simular_presion_gas(presion_inicial=1.5, lecturas=LIMITE_LECTURAS):
    """Ejecutar la simulación por un máximo de lecturas consecutivas."""
    if isinstance(lecturas, bool) or not isinstance(lecturas, int):
        raise TypeError("El número de lecturas debe ser un entero.")
    if lecturas <= 0:
        raise ValueError("El número de lecturas debe ser mayor que cero.")

    presion = float(presion_inicial)
    registros = []
    max_ciclos = min(lecturas, LIMITE_LECTURAS)

    for paso in range(max_ciclos):
        mensaje, delta, abortar = evaluar_presion_gas(presion)
        registros.append((paso + 1, round(presion, 2), mensaje))
        if abortar:
            break
        presion += delta

    return registros


def ejecutar_simulacion_gas():
    """Solicitar lecturas en consola hasta el límite configurado."""
    print("SIMULACIÓN DE CONTROL DE PRESIÓN - XMLP010BC71F")
    for lectura in range(LIMITE_LECTURAS):
        print(f"\n--- Lectura {lectura + 1} de {LIMITE_LECTURAS} ---")
        try:
            presion = float(
                input("Ingrese la presión actual en Bar: ").replace(",", ".")
            )
        except ValueError:
            print("Entrada inválida. Ingrese un número decimal.")
            continue

        mensaje, _delta, abortar = evaluar_presion_gas(presion)
        print(mensaje)
        if abortar:
            break


if __name__ == "__main__":
    ejecutar_simulacion_gas()
