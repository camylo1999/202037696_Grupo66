"""Comparar tiempo transcurrido y tiempo de CPU del proceso."""

import statistics
import time

from monitoreo_presion import (
    HISTORIAL_INICIAL,
    presion_original,
    verificar_presion_optimizada,
)


def medir(funcion, reloj, repeticiones=200):
    """Mediana en microsegundos; preparación fuera del intervalo medido."""
    muestras = []
    for _ in range(repeticiones):
        historial = list(HISTORIAL_INICIAL)
        inicio = reloj()
        resultado = funcion(historial, 5.6)
        fin = reloj()
        muestras.append((fin - inicio) / 1000)
        del resultado
    return statistics.median(muestras)


def medir_lote_cpu(funcion, repeticiones):
    """Medir un lote con historial de tamaño constante entre llamadas."""
    historial = list(HISTORIAL_INICIAL)
    inicio = time.process_time_ns()
    for _ in range(repeticiones):
        actualizado, _alerta = funcion(historial, 5.6)
        actualizado.pop()
        del actualizado
    return time.process_time_ns() - inicio


def medir_cpu_por_lotes(funcion):
    """Calibrar el tamaño del lote y medir cinco lotes independientes."""
    repeticiones = 1024
    minimo_ns = 100_000_000
    limite = 4_194_304
    while repeticiones < limite:
        if medir_lote_cpu(funcion, repeticiones) >= 2 * minimo_ns:
            break
        repeticiones *= 2
    duraciones = [
        medir_lote_cpu(funcion, repeticiones) for _ in range(5)
    ]
    mediana = statistics.median(duraciones) / repeticiones / 1000
    suficiente = min(duraciones) >= minimo_ns
    return mediana, repeticiones, suficiente


def mostrar_resultados(original, optimizado, suficiente=True):
    """Mostrar los tiempos y la reducción cuando la resolución lo permite."""
    print(f"Original: {original:.3f} µs")
    print(f"Optimizado: {optimizado:.3f} µs")
    if suficiente and original > 0 and optimizado > 0:
        reduccion = 100 * (original - optimizado) / original
        print(f"Reducción: {reduccion:.2f} %")
    else:
        print("Resolución insuficiente para calcular reducción.")


def comparar_rendimiento():
    """Medir tiempo transcurrido y CPU con métodos independientes."""
    original = medir(presion_original, time.perf_counter_ns)
    optimizado = medir(verificar_presion_optimizada, time.perf_counter_ns)
    print("\nTiempo transcurrido (mediana de 200 ejecuciones)")
    mostrar_resultados(original, optimizado)

    original, n_original, ok_original = medir_cpu_por_lotes(presion_original)
    optimizado, n_optimizado, ok_optimizado = medir_cpu_por_lotes(
        verificar_presion_optimizada
    )
    print("\nTiempo CPU por operación (mediana de 5 lotes)")
    print(f"Operaciones por lote original: {n_original}")
    print(f"Operaciones por lote optimizado: {n_optimizado}")
    print("Incluye el bucle, la liberación y la restauración del tamaño.")
    mostrar_resultados(original, optimizado, ok_original and ok_optimizado)


if __name__ == "__main__":
    comparar_rendimiento()
