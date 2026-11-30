"""Mapa de registros y consulta del analizador Eastron SDM630."""

MAPA_SDM630 = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250.0,
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100.0,
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52.0,
    },
}

INTENTOS_MAXIMOS = 3


def buscar_registro_sdm630(direccion):
    """Buscar una dirección hexadecimal en el mapa del Eastron SDM630."""
    if not isinstance(direccion, str):
        raise TypeError("La dirección debe ser una cadena de texto.")
    clave = direccion.strip()
    return MAPA_SDM630.get(clave)


def consultar_mapa_sdm630():
    """Permitir hasta tres intentos para consultar registros del SDM630."""
    contador_intentos = 0
    print("SISTEMA DE CONSULTA SDM630 (ESCENARIO 4)")

    while contador_intentos < INTENTOS_MAXIMOS:
        reg = input(
            "Ingrese la dirección hexadecimal (ej. 0x00, 0x06, 0x46): "
        ).strip()
        datos_registro = buscar_registro_sdm630(reg)

        if datos_registro is not None:
            print(f"\n[ÉXITO] Registro encontrado en {reg}:")
            for clave, valor in datos_registro.items():
                print(f"  - {clave}: {valor}")
            print("-" * 40)
            return datos_registro

        contador_intentos += 1
        restantes = INTENTOS_MAXIMOS - contador_intentos
        print(f"[ADVERTENCIA] La dirección '{reg}' no existe en el mapa.")
        print(f"Intentos restantes: {restantes}\n")

    print("\nSe ha alcanzado el límite de intentos permitidos.")
    return None


if __name__ == "__main__":
    consultar_mapa_sdm630()
