"""Versiones de la Tarea 4: registro de presión simulada en bar."""

HISTORIAL_INICIAL = (1.2, 3.4, 5.6, 2.1, 4.5) * 3000
UMBRAL_PRESION_BAR = 5.0


def presion_original(historial, lectura_actual):
    """Copiar el historial y devolver la nueva lista y su alerta."""
    copia_memoria = historial.copy()
    copia_memoria.append(lectura_actual)
    if lectura_actual > UMBRAL_PRESION_BAR:
        alerta = "Presion alta"
    else:
        alerta = "Presion estable"
    return copia_memoria, alerta


def verificar_presion_optimizada(historial, lectura_actual):
    """Actualizar la lista existente y devolver el historial y la alerta."""
    historial.append(lectura_actual)
    if lectura_actual > UMBRAL_PRESION_BAR:
        alerta = "Presion alta"
    else:
        alerta = "Presion estable"
    return historial, alerta
