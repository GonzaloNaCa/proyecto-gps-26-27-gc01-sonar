"""
Pruebas de aceptación y unitarias para US-010:
Generar enlace de invitación de RRPP.
Responsable: Javier Montero Pajuelo (Scrum Master)
Clave JIRA: SCRUM-18
"""
import unittest

from src.nightshift.rrpp.models import CondicionTramo, PerfilRRPP
from src.nightshift.rrpp.service import (
    AccesoDenegadoError,
    GestorRRPP,
    ValidacionListaError,
)


class TestUS010EnlaceInvitacionRRPP(unittest.TestCase):
    def setUp(self):
        self.gestor = GestorRRPP()
        self.rrpp_autorizado = PerfilRRPP(
            id_rrpp="RRPP-042",
            nombre_publico="Alex Velvet Night",
            es_activo=True,
            rol="RRPP",
        )
        self.gestor.registrar_perfil_rrpp(self.rrpp_autorizado)

        self.condiciones_muestra = [
            CondicionTramo(hora_limite="01:30", precio_simulado=0.0, descripcion="Entrada Gratis"),
            CondicionTramo(hora_limite="03:00", precio_simulado=12.0, descripcion="Entrada con consumicion"),
        ]

    def test_ac01_y_ac02_creacion_lista_y_enlace_unico(self):
        """US-010-AC-01 y AC-02: Genera lista y URL unica sin exponer datos personales."""
        lista, enlace = self.gestor.crear_lista_invitacion(
            usuario_solicitante=self.rrpp_autorizado,
            id_evento="EVT-SPRING-FEST",
            nombre_evento="Spring Party Velvet",
            condiciones=self.condiciones_muestra,
        )

        self.assertIsNotNone(lista.id_lista)
        self.assertTrue(lista.activa)
        self.assertEqual(len(lista.condiciones), 2)

        # La URL contiene el token seguro y el id ofuscado
        self.assertIn("https://velvetnights.synthetic/invitacion", enlace.url_completa)
        self.assertIn("token=", enlace.url_completa)
        self.assertIn("ref=", enlace.url_completa)
        # El ID crudo 'RRPP-042' NO debe estar expuesto tal cual en el ref
        self.assertNotIn("ref=RRPP-042", enlace.url_completa)
        self.assertEqual(len(enlace.id_rrpp_ofuscado), 10)

    def test_ac03_y_ac04_copia_portapapeles_y_alternativa_manual(self):
        """US-010-AC-03 y AC-04: Enlace listo para copiar y mensaje legible de respaldo."""
        lista, enlace = self.gestor.crear_lista_invitacion(
            usuario_solicitante=self.rrpp_autorizado,
            id_evento="EVT-2026",
            nombre_evento="Noche Velvet",
            condiciones=self.condiciones_muestra,
        )

        url_portapapeles, texto_manual = self.gestor.obtener_texto_copia_portapapeles(lista.id_lista)
        self.assertEqual(url_portapapeles, enlace.url_completa)
        self.assertIn("Noche Velvet", texto_manual)
        self.assertIn("Entrada Gratis", texto_manual)
        self.assertIn(enlace.url_completa, texto_manual)

    def test_ac05_denegacion_rol_no_rrpp(self):
        """US-010-AC-05: Usuarios sin rol RRPP no pueden crear enlaces."""
        usuario_portero = PerfilRRPP(
            id_rrpp="DOORMAN-001",
            nombre_publico="Portero Entrada",
            rol="DOOR_STAFF",
        )
        with self.assertRaises(AccesoDenegadoError):
            self.gestor.crear_lista_invitacion(
                usuario_solicitante=usuario_portero,
                id_evento="EVT-2026",
                nombre_evento="Noche Velvet",
                condiciones=self.condiciones_muestra,
            )

    def test_ac06_enlace_desconocido_o_alterado_invalido(self):
        """US-010-AC-06: Si el token es alterado o desconocido, se deniega."""
        _, enlace = self.gestor.crear_lista_invitacion(
            usuario_solicitante=self.rrpp_autorizado,
            id_evento="EVT-2026",
            nombre_evento="Noche Velvet",
            condiciones=self.condiciones_muestra,
        )

        # Enlace valido resuelve
        self.assertIsNotNone(self.gestor.validar_enlace(enlace.token_seguro))

        # Enlace manipulado no resuelve
        self.assertIsNone(self.gestor.validar_enlace("token-falso-alterado"))

    def test_ac08_rechazo_lista_incompleta(self):
        """US-010-AC-08: Si falta evento o tramos, no se publica la lista."""
        # Falta evento
        with self.assertRaises(ValidacionListaError):
            self.gestor.crear_lista_invitacion(
                usuario_solicitante=self.rrpp_autorizado,
                id_evento="",
                nombre_evento="Sin Evento",
                condiciones=self.condiciones_muestra,
            )

        # Faltan condiciones
        with self.assertRaises(ValidacionListaError):
            self.gestor.crear_lista_invitacion(
                usuario_solicitante=self.rrpp_autorizado,
                id_evento="EVT-01",
                nombre_evento="Sin Condiciones",
                condiciones=[],
            )


if __name__ == "__main__":
    unittest.main()
