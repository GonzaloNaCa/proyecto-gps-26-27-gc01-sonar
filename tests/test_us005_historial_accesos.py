"""
Pruebas unitarias y de aceptación para US-005:
Consultar historial de accesos por franja horaria.
Responsable: Javier Montero Pajuelo (Scrum Master)
Clave JIRA: SCRUM-13
"""
from datetime import datetime, timezone
import unittest

from src.nightshift.aforo.models import CapacidadConfigurada
from src.nightshift.aforo.service import GestorAforo


class TestUS005HistorialAccesos(unittest.TestCase):
    def setUp(self):
        self.config = CapacidadConfigurada(
            id_sesion="SESION-NOCHE-VIERNES",
            capacidad_maxima=500,
            aforo_inicial=0,
            fuente_autorizada="Direccion de Seguridad Velvet Nights",
        )
        self.gestor = GestorAforo(self.config)

    def test_ac04_estado_vacio_sin_accesos(self):
        """US-005-AC-04: Si no hay accesos, muestra un estado vacio explicito."""
        historial = self.gestor.obtener_historial_por_franja_horaria(intervalo_minutos=60)
        self.assertTrue(historial.es_vacio)
        self.assertEqual(historial.total_entradas_sesion, 0)
        self.assertEqual(len(historial.franjas), 0)
        self.assertIn("Sin eventos de acceso", historial.mensaje_estado)

    def test_ac01_y_ac02_agrupacion_60_minutos_y_recuento_exacto(self):
        """US-005-AC-01 y AC-02: Agrupa entradas en tramos de 60 min y muestra total exacto."""
        # 3 personas entran a las 23:15, 23:30, 23:45
        dt1 = datetime(2026, 11, 23, 23, 15, tzinfo=timezone.utc)
        dt2 = datetime(2026, 11, 23, 23, 30, tzinfo=timezone.utc)
        dt3 = datetime(2026, 11, 23, 23, 45, tzinfo=timezone.utc)
        self.gestor.registrar_entrada("TK-23-1", timestamp=dt1)
        self.gestor.registrar_entrada("TK-23-2", timestamp=dt2)
        self.gestor.registrar_entrada("TK-23-3", timestamp=dt3)

        # 2 personas entran a las 00:10 y 00:20 (siguiente hora)
        dt4 = datetime(2026, 11, 24, 0, 10, tzinfo=timezone.utc)
        dt5 = datetime(2026, 11, 24, 0, 20, tzinfo=timezone.utc)
        self.gestor.registrar_entrada("TK-00-1", timestamp=dt4)
        self.gestor.registrar_entrada("TK-00-2", timestamp=dt5)

        historial = self.gestor.obtener_historial_por_franja_horaria(intervalo_minutos=60)

        self.assertFalse(historial.es_vacio)
        self.assertEqual(historial.total_entradas_sesion, 5)
        self.assertEqual(len(historial.franjas), 2)

        # Primer intervalo: 23:00 - 00:00 con 3 accesos (60%)
        franja_0 = historial.franjas[0]
        self.assertEqual(franja_0.inicio, "23:00")
        self.assertEqual(franja_0.fin, "00:00")
        self.assertEqual(franja_0.total_entradas, 3)
        self.assertEqual(franja_0.porcentaje_del_total, 60.0)

        # Segundo intervalo: 00:00 - 01:00 con 2 accesos (40%)
        franja_1 = historial.franjas[1]
        self.assertEqual(franja_1.inicio, "00:00")
        self.assertEqual(franja_1.fin, "01:00")
        self.assertEqual(franja_1.total_entradas, 2)
        self.assertEqual(franja_1.porcentaje_del_total, 40.0)

    def test_ac03_reinicio_de_jornada_limpia_historial(self):
        """US-005-AC-03: Los datos corresponden a la sesion en curso, reiniciandose al cerrar jornada."""
        dt = datetime(2026, 11, 23, 23, 30, tzinfo=timezone.utc)
        self.gestor.registrar_entrada("TK-01", timestamp=dt)
        self.assertEqual(self.gestor.obtener_historial_por_franja_horaria().total_entradas_sesion, 1)

        # Cierre de jornada
        self.gestor.reiniciar_jornada_sesion(nuevo_id_sesion="SESION-SABADO")
        historial_nuevo = self.gestor.obtener_historial_por_franja_horaria()
        self.assertTrue(historial_nuevo.es_vacio)
        self.assertEqual(historial_nuevo.total_entradas_sesion, 0)
        self.assertEqual(self.gestor.configuracion.id_sesion, "SESION-SABADO")

    def test_aislamiento_no_afecta_entradas_no_aplicadas(self):
        """Entradas duplicadas o rechazadas no deben sumarse al historial de accesos confirmados."""
        dt = datetime(2026, 11, 23, 23, 10, tzinfo=timezone.utc)
        self.gestor.registrar_entrada("TK-DUP", timestamp=dt)
        # Intento duplicado
        self.gestor.registrar_entrada("TK-DUP", timestamp=dt)

        historial = self.gestor.obtener_historial_por_franja_horaria()
        self.assertEqual(historial.total_entradas_sesion, 1)


if __name__ == "__main__":
    unittest.main()
