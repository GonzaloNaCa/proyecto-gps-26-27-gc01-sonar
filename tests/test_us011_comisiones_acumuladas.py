"""
Pruebas de aceptación y unitarias para US-011:
Consultar comisiones acumuladas de RRPP.
Responsable: Javier Montero Pajuelo (Scrum Master)
Clave JIRA: SCRUM-19
"""
from datetime import datetime, timezone
import unittest

from src.nightshift.rrpp.models import CondicionTramo, PerfilRRPP
from src.nightshift.rrpp.service import GestorRRPP


class TestUS011ComisionesAcumuladas(unittest.TestCase):
    def setUp(self):
        self.gestor = GestorRRPP()
        self.rrpp = PerfilRRPP(
            id_rrpp="RRPP-101",
            nombre_publico="Lucas RRPP",
            rol="RRPP",
        )
        self.gestor.registrar_perfil_rrpp(self.rrpp)

        # Crear lista previa
        self.lista, self.enlace = self.gestor.crear_lista_invitacion(
            usuario_solicitante=self.rrpp,
            id_evento="EVT-VELVET-VIP",
            nombre_evento="Velvet VIP Night",
            condiciones=[CondicionTramo(hora_limite="02:00", precio_simulado=10.0, descripcion="Lista General")],
        )

    def test_ac02_comision_pendiente_sin_tarifa_aprobada(self):
        """US-011-AC-02: Si la tarifa no está aprobada, muestra comision pendiente y no inventa 2€/persona."""
        # Se inscriben 3 personas
        self.gestor.atribuir_asistente("TK-01", self.rrpp.id_rrpp, self.lista.id_lista)
        self.gestor.atribuir_asistente("TK-02", self.rrpp.id_rrpp, self.lista.id_lista)
        self.gestor.validar_asistente_en_puerta("TK-01")

        resumen = self.gestor.consultar_comisiones_rrpp(self.rrpp.id_rrpp)
        self.assertEqual(resumen.asistentes_validados, 1)
        self.assertEqual(resumen.inscripciones_totales, 2)
        self.assertFalse(resumen.tarifa_aprobada)
        self.assertIsNone(resumen.comision_simulada_total)
        self.assertIn("Comision pendiente", resumen.mensaje_estado)

    def test_ac01_y_ac02_calculo_con_tarifa_aprobada(self):
        """US-011-AC-01 y AC-02: Calcula comisión solo multiplicando validados por tarifa aprobada."""
        self.gestor.configurar_tarifa_comision(2.50)  # 2.50 €/asistente validado

        # 4 inscritos en total
        for i in range(1, 5):
            self.gestor.atribuir_asistente(f"TK-0{i}", self.rrpp.id_rrpp, self.lista.id_lista)

        # Solo 2 validados en puerta
        self.gestor.validar_asistente_en_puerta("TK-01")
        self.gestor.validar_asistente_en_puerta("TK-02")

        resumen = self.gestor.consultar_comisiones_rrpp(self.rrpp.id_rrpp)
        self.assertEqual(resumen.inscripciones_totales, 4)
        self.assertEqual(resumen.asistentes_validados, 2)
        self.assertTrue(resumen.tarifa_aprobada)
        # 2 validados * 2.50 € = 5.00 €
        self.assertEqual(resumen.comision_simulada_total, 5.00)

    def test_ac03_inscritos_sin_validar_no_suman_comision(self):
        """US-011-AC-03: Inscripciones que no pasan por puerta no generan comisión."""
        self.gestor.configurar_tarifa_comision(3.00)
        self.gestor.atribuir_asistente("TK-NO-SHOW", self.rrpp.id_rrpp, self.lista.id_lista)

        resumen = self.gestor.consultar_comisiones_rrpp(self.rrpp.id_rrpp)
        self.assertEqual(resumen.inscripciones_totales, 1)
        self.assertEqual(resumen.asistentes_validados, 0)
        self.assertEqual(resumen.comision_simulada_total, 0.0)

    def test_ac04_idempotencia_validacion_duplicada_no_suma_dos_veces(self):
        """US-011-AC-04: Una validación duplicada no se cuenta dos veces."""
        self.gestor.configurar_tarifa_comision(2.00)
        self.gestor.atribuir_asistente("TK-DOUBLE", self.rrpp.id_rrpp, self.lista.id_lista)

        # Primera validación
        primera = self.gestor.validar_asistente_en_puerta("TK-DOUBLE")
        self.assertTrue(primera)

        # Reintento de validación
        segunda = self.gestor.validar_asistente_en_puerta("TK-DOUBLE")
        self.assertFalse(segunda)

        resumen = self.gestor.consultar_comisiones_rrpp(self.rrpp.id_rrpp)
        self.assertEqual(resumen.asistentes_validados, 1)
        self.assertEqual(resumen.comision_simulada_total, 2.00)


if __name__ == "__main__":
    unittest.main()
