"""Consulta simulada del mapa simplificado TUF-2000M de la Tarea 3."""

modbus_tuf = {
    "0x01": {"unit": "m3/h", "multiplier": 0.1, "modbus_type": "Holding"},
    "0x03": {"unit": "m/s", "multiplier": 0.01, "modbus_type": "Input"},
    "0x09": {"unit": "m3", "multiplier": 1.0, "modbus_type": "Holding"},
}

mapa_nombres = {
    "caudal instantaneo": "0x01",
    "velocidad del fluido": "0x03",
    "totalizador positivo": "0x09",
}


def normalizar_texto(texto):
    """Normalizar espacios, mayúsculas y vocales con tilde."""
    limpio = " ".join(texto.strip().lower().split())
    reemplazos = (
        ("á", "a"),
        ("é", "e"),
        ("í", "i"),
        ("ó", "o"),
        ("ú", "u"),
    )
    for con_tilde, sin_tilde in reemplazos:
        limpio = limpio.replace(con_tilde, sin_tilde)
    return limpio


def buscar_registro(consulta):
    """Consultar por dirección hexadecimal o nombre de registro."""
    entrada = normalizar_texto(consulta)
    datos = modbus_tuf.get(entrada)
    if datos is not None:
        return entrada, datos
    direccion = mapa_nombres.get(entrada)
    if direccion is not None:
        return direccion, modbus_tuf.get(direccion)
    return None, None


def consultar_modbus():
    """Permitir hasta tres intentos de consulta."""
    max_intentos = 3
    print("SISTEMA DE CONSULTA MODBUS TUF-2000M")
    for intento in range(1, max_intentos + 1):
        consulta = input("Dirección hexadecimal o nombre del registro: ")
        direccion, datos = buscar_registro(consulta)
        if datos is not None:
            print("REGISTRO ENCONTRADO")
            print("Dirección:", direccion)
            for clave, valor in datos.items():
                print(f"{clave}: {valor}")
            break
        print(f"Registro no encontrado. Intento {intento} de {max_intentos}.")
    else:
        print("Se alcanzó el límite máximo de consultas permitidas.")


if __name__ == "__main__":
    consultar_modbus()
