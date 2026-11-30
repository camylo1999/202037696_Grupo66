"""Punto de entrada de los módulos integrados de las tareas 2, 3 y 4."""

import math

from control_bombeo import consultar_bombeo
from control_presion_gas import ejecutar_simulacion_gas
from diccionario_modbus import consultar_modbus
from diccionario_sdm630 import consultar_mapa_sdm630
from medir_rendimiento import comparar_rendimiento
from monitoreo_presion import (
    HISTORIAL_INICIAL,
    verificar_presion_optimizada,
)


def main():
    """Mostrar un menú de consulta y monitoreo simulado."""
    historial = list(HISTORIAL_INICIAL)
    while True:
        print("\nSISTEMA DE MONITOREO INDUSTRIAL - GRUPO 66")
        print("1. Simular control de bombeo")
        print("2. Consultar registro Modbus")
        print("3. Registrar presión (bar)")
        print("4. Comparar rendimiento")
        print("5. Simular control de presión de gas")
        print("6. Consultar registro SDM630")
        print("0. Salir")
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            consultar_bombeo()
        elif opcion == "2":
            consultar_modbus()
        elif opcion == "3":
            try:
                lectura = float(input("Presión en bar: ").replace(",", "."))
                if not math.isfinite(lectura) or lectura < 0:
                    raise ValueError
            except ValueError:
                print("Ingrese una presión finita y no negativa.")
                continue
            historial, alerta = verificar_presion_optimizada(
                historial, lectura
            )
            print(alerta)
            print(f"Registros acumulados: {len(historial)}")
        elif opcion == "4":
            comparar_rendimiento()
        elif opcion == "5":
            ejecutar_simulacion_gas()
        elif opcion == "6":
            consultar_mapa_sdm630()
        elif opcion == "0":
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()
