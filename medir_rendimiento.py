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


def comparar_rendimiento():
    """Ejecutar mediciones independientes con dos relojes."""
    relojes = (
        ("Tiempo transcurrido", time.perf_counter_ns),
        ("Tiempo CPU del proceso", time.process_time_ns),
    )
    for nombre, reloj in relojes:
        original = medir(presion_original, reloj)
        optimizado = medir(verificar_presion_optimizada, reloj)
        print(f"\n{nombre} (mediana de 200 ejecuciones)")
        print(f"Original: {original:.3f} µs")
        print(f"Optimizado: {optimizado:.3f} µs")
        if original > 0:
            reduccion = 100 * (original - optimizado) / original
            print(f"Reducción: {reduccion:.2f} %")
        else:
            print("Resolución insuficiente para calcular reducción.")


if __name__ == "__main__":
    comparar_rendimiento()
