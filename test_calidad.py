"""Pruebas automatizadas para los tres módulos integrados."""

import unittest
from unittest.mock import patch

from control_bombeo import evaluar_nivel, simular_bombeo
from diccionario_modbus import buscar_registro, consultar_modbus, modbus_tuf
from monitoreo_presion import (
    HISTORIAL_INICIAL,
    presion_original,
    verificar_presion_optimizada,
)


class TestBombeo(unittest.TestCase):
    def test_limites_control(self):
        casos = (
            (0, 0, False, "Falla"),
            (14, 19, True, "encendida"),
            (15, 17, True, "normal"),
            (85, 87, True, "normal"),
            (86, 82, True, "apagada"),
            (100, 100, False, "Falla"),
        )
        for nivel, esperado, activo, texto in casos:
            with self.subTest(nivel=nivel):
                siguiente, mensaje, monitoreo = evaluar_nivel(nivel)
                self.assertEqual(siguiente, esperado)
                self.assertEqual(monitoreo, activo)
                self.assertIn(texto, mensaje)

    def test_reproducir_tarea_2(self):
        nivel, registros, activo = simular_bombeo(10, 20)
        self.assertEqual(nivel, 53)
        self.assertEqual(len(registros), 20)
        self.assertTrue(activo)

    def test_parada_por_falla(self):
        for inicial in (0, 100):
            with self.subTest(inicial=inicial):
                nivel, registros, activo = simular_bombeo(inicial, 20)
                self.assertEqual(nivel, inicial)
                self.assertEqual(len(registros), 1)
                self.assertFalse(activo)

    def test_entradas_invalidas(self):
        for nivel, muestras in ((-1, 3), (101, 3), (10, 0), (10, -1)):
            with self.subTest(nivel=nivel, muestras=muestras):
                with self.assertRaises(ValueError):
                    simular_bombeo(nivel, muestras)


class TestModbus(unittest.TestCase):
    def test_registros(self):
        esperados = {
            "0x01": ("m3/h", 0.1, "Holding"),
            "0x03": ("m/s", 0.01, "Input"),
            "0x09": ("m3", 1.0, "Holding"),
        }
        self.assertEqual(set(modbus_tuf), set(esperados))
        for direccion, valores in esperados.items():
            with self.subTest(direccion=direccion):
                encontrada, datos = buscar_registro(direccion)
                self.assertEqual(encontrada, direccion)
                self.assertEqual(
                    datos,
                    dict(zip(("unit", "multiplier", "modbus_type"), valores)),
                )

    def test_nombre_normalizado(self):
        self.assertEqual(
            buscar_registro("  CAUDAL  INSTANTÁNEO ")[0], "0x01"
        )

    def test_registro_inexistente(self):
        self.assertEqual(buscar_registro("0x99"), (None, None))

    @patch("builtins.print")
    @patch("builtins.input", side_effect=["0x99", "0x98", "0x97"])
    def test_limite_tres_intentos(self, entrada, salida):
        consultar_modbus()
        self.assertEqual(entrada.call_count, 3)
        salida.assert_any_call(
            "Se alcanzó el límite máximo de consultas permitidas."
        )


class TestPresion(unittest.TestCase):
    def test_equivalencia(self):
        casos = (
            (4.8, "Presion estable"),
            (5.0, "Presion estable"),
            (5.6, "Presion alta"),
            (6.0, "Presion alta"),
        )
        for lectura, esperada in casos:
            with self.subTest(lectura=lectura):
                original, alerta_original = presion_original(
                    list(HISTORIAL_INICIAL), lectura
                )
                optimizado, alerta_optimizada = verificar_presion_optimizada(
                    list(HISTORIAL_INICIAL), lectura
                )
                self.assertEqual(alerta_original, esperada)
                self.assertEqual(alerta_optimizada, esperada)
                self.assertEqual(original, optimizado)
                self.assertEqual(len(optimizado), 15001)
                self.assertEqual(optimizado[-1], lectura)

    def test_actualizacion_sucesiva(self):
        historial = list(HISTORIAL_INICIAL)
        verificar_presion_optimizada(historial, 4.8)
        verificar_presion_optimizada(historial, 5.6)
        self.assertEqual(historial[-2:], [4.8, 5.6])
        self.assertEqual(len(historial), 15002)


if __name__ == "__main__":
    unittest.main(verbosity=2)
