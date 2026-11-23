"""
Pruebas de aceptación y unitarias para US-002:
Visualizar el aforo según la capacidad configurada.
Responsable: Javier Montero Pajuelo (Scrum Master)
Clave JIRA: SCRUM-10
"""
from datetime import datetime, timezone
import unittest

from src.nightshift.aforo.models import (
    CapacidadConfigurada,
    EstadoAforo,
    NivelAlerta,
)
from src.nightshift.aforo.service import GestorAforo


class TestUS002ContadorAforo(unittest.TestCase):
    def setUp(self):
        # Capacidad de prueba para sesión: 10 personas para validar umbrales (90% = 9, 100% = 10)
        self.config = CapacidadConfigurada(
            id_sesion="SESION-2026-11-23-MAIN",
            capacidad_maxima=10,
            aforo_inicial=0,
            fuente_autorizada="Gerencia Velvet Nights",
        )
        self.gestor = GestorAforo(self.config)

    def test_ac01_calculo_dinamico_entradas_menos_salidas(self):
        """US-002-AC-01: El panel muestra el total restando salidas de entradas."""
        self.gestor.registrar_entrada("TICKET-001")
        self.gestor.registrar_entrada("TICKET-002")
        self.gestor.registrar_entrada("TICKET-003")

        estado = self.gestor.obtener_estado_aforo()
        self.assertEqual(estado.ocupacion_actual, 3)
        self.assertEqual(estado.entradas_totales, 3)
        self.assertEqual(estado.salidas_totales, 0)

        # Se registra una salida
        self.gestor.registrar_salida("salida-1")
        estado_post_salida = self.gestor.obtener_estado_aforo()
        self.assertEqual(estado_post_salida.ocupacion_actual, 2)
        self.assertEqual(estado_post_salida.salidas_totales, 1)

    def test_ac02_alerta_al_90_por_ciento(self):
        """US-002-AC-02: Advertencia visual con texto e icono al alcanzar el 90%."""
        for i in range(1, 10):  # 9 entradas de 10 = 90%
            self.gestor.registrar_entrada(f"TICKET-{i:03d}")

        estado = self.gestor.obtener_estado_aforo()
        self.assertEqual(estado.ocupacion_actual, 9)
        self.assertEqual(estado.porcentaje_ocupacion, 90.0)
        self.assertEqual(estado.nivel_alerta, NivelAlerta.ADVERTENCIA_90)
        self.assertIn("[*] ADVERTENCIA", estado.mensaje_alerta)
        self.assertFalse(estado.bloqueo_nuevas_entradas)

    def test_ac03_bloqueo_al_100_por_ciento(self):
        """US-002-AC-03: Al alcanzar 100%, bloquea nuevas admisiones con alerta crítica."""
        for i in range(1, 11):  # 10 entradas de 10 = 100%
            exito, _ = self.gestor.registrar_entrada(f"TICKET-{i:03d}")
            self.assertTrue(exito)

        estado = self.gestor.obtener_estado_aforo()
        self.assertEqual(estado.ocupacion_actual, 10)
        self.assertEqual(estado.porcentaje_ocupacion, 100.0)
        self.assertEqual(estado.nivel_alerta, NivelAlerta.COMPLETO_100)
        self.assertTrue(estado.bloqueo_nuevas_entradas)

        # Intento 11 debe ser rechazado
        exito_11, motivo = self.gestor.registrar_entrada("TICKET-011")
        self.assertFalse(exito_11)
        self.assertEqual(motivo, "Aforo Completo")

        # La ocupación sigue en 10, no supera la capacidad máxima
        self.assertEqual(self.gestor.obtener_estado_aforo().ocupacion_actual, 10)

    def test_ac04_indicacion_desactualizacion_fuente(self):
        """US-002-AC-04: Si la actualización no está disponible, indica no sincronizado."""
        self.gestor.registrar_entrada("TICKET-001")
        self.gestor.sincronizado = False

        estado = self.gestor.obtener_estado_aforo()
        self.assertFalse(estado.sincronizado)

    def test_ac05_entradas_concurrentes_al_limite(self):
        """US-002-AC-05: Ante entradas en el límite, solo confirma las que no excedan el cupo."""
        for i in range(1, 10):
            self.gestor.registrar_entrada(f"TICKET-{i:03d}")

        # Queda exactamente 1 plaza libre
        exito_a, msg_a = self.gestor.registrar_entrada("TICKET-CONCURRENT-A")
        exito_b, msg_b = self.gestor.registrar_entrada("TICKET-CONCURRENT-B")

        self.assertTrue(exito_a)
        self.assertEqual(msg_a, "Acceso Permitido")

        self.assertFalse(exito_b)
        self.assertEqual(msg_b, "Aforo Completo")
        self.assertEqual(self.gestor.obtener_estado_aforo().ocupacion_actual, 10)

    def test_regla_aforo_nunca_negativo(self):
        """Regla de negocio: Una salida con ocupación 0 no decrementa a negativo."""
        self.assertEqual(self.gestor.obtener_estado_aforo().ocupacion_actual, 0)
        exito, msg = self.gestor.registrar_salida("salida-fantasma")
        self.assertFalse(exito)
        self.assertIn("No aplicable", msg)
        self.assertEqual(self.gestor.obtener_estado_aforo().ocupacion_actual, 0)

    def test_prevencion_duplicados_ticket(self):
        """Una entrada previamente validada no suma dos veces al aforo."""
        exito_1, _ = self.gestor.registrar_entrada("TICKET-UNICO")
        self.assertTrue(exito_1)
        self.assertEqual(self.gestor.obtener_estado_aforo().ocupacion_actual, 1)

        exito_2, msg_2 = self.gestor.registrar_entrada("TICKET-UNICO")
        self.assertFalse(exito_2)
        self.assertEqual(msg_2, "Entrada Duplicada")
        self.assertEqual(self.gestor.obtener_estado_aforo().ocupacion_actual, 1)


if __name__ == "__main__":
    unittest.main()
