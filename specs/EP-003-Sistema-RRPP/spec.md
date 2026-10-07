# EP-003 Sistema de Relaciones Públicas (RRPP) y Listas

**Goals:** G-01 (Autonomía del usuario), G-02 (Claridad y confianza)
**Baseline:** requirements-v1-reviewed
**Boundary:** La gestión de pagos o transferencias bancarias a los RRPP queda expresamente excluida. Solo se simulará el cálculo de los importes acumulados con datos ficticios.

## Epic outcome
Los relaciones públicas (RRPP) disponen de una herramienta autónoma para generar sus listas de invitados, atraer clientes con condiciones dinámicas y monitorizar las comisiones generadas por su trabajo de captación.

## Stories

### US-010 Generar enlace de invitación de RRPP
> Como relaciones públicas, quiero generar un enlace web único asociado a mi perfil, para enviarlo por redes sociales y que las entradas obtenidas a través de él se asocien a mi cuenta.

**Priority:** Must
**Estimate:** 5 h-p
**Uncertainty:** Low
**Predecessors:** Ninguna
**Initial plan:** IT-002

#### Acceptance criteria
**US-010-AC-01:** El panel del RRPP debe tener un botón para "Crear nueva lista".
**US-010-AC-02:** El sistema debe generar una URL única que incluya el identificador del RRPP en los parámetros.
**US-010-AC-03:** El sistema debe proporcionar un botón rápido para copiar el enlace al portapapeles del dispositivo móvil.

#### Verification and constraints
El identificador generado no debe exponer datos personales sensibles del RRPP en la URL.


### US-011 Consultar comisiones acumuladas
> Como relaciones públicas, quiero ver un panel con el recuento de personas que han entrado mediante mi enlace esta noche, para saber exactamente qué rendimiento he generado.

**Priority:** Should
**Estimate:** 4 h-p
**Uncertainty:** Low
**Predecessors:** US-010, US-001 (Validación en puerta)
**Initial plan:** IT-003

#### Acceptance criteria
**US-011-AC-01:** El panel debe mostrar el número total de asistentes que se registraron en la lista del RRPP y que ya han sido escaneados en puerta.
**US-011-AC-02:** El sistema multiplicará automáticamente el número de asistentes validados por la comisión establecida (ej. 2€/persona) mostrando el total simulado.
**US-011-AC-03:** Los asistentes registrados que no hayan acudido a la discoteca no sumarán al contador.

#### Verification and constraints
Los cálculos de comisión deben actualizarse de forma reactiva cada vez que la US-001 valida una entrada en la puerta.


### US-012 Apuntarse a lista con condiciones dinámicas
> Como cliente, quiero apuntarme a la lista de un RRPP que me indique condiciones horarias concretas (ej. "Entrada gratis antes de la 1:30"), para obtener ventajas al entrar temprano.

**Priority:** Must
**Estimate:** 6 h-p
**Uncertainty:** Medium
**Predecessors:** US-010
**Initial plan:** IT-002

#### Acceptance criteria
**US-012-AC-01:** Al acceder al enlace del RRPP, el cliente verá las condiciones de la lista claramente especificadas (ej. precio por tramo horario).
**US-012-AC-02:** El cliente deberá introducir su nombre e email para registrarse.
**US-012-AC-03:** El sistema generará un código QR que contendrá la información del tramo horario seleccionado.

#### Verification and constraints
El formulario de registro debe evitar que el mismo correo electrónico se apunte varias veces a la misma lista para el mismo día.


### US-013 Validar acceso por lista de invitados
> Como personal de puerta (portero), quiero escanear un QR de lista y que el sistema compruebe la hora actual, para saber si el cliente entra gratis o si debo cobrarle en puerta según sus condiciones.

**Priority:** Must
**Estimate:** 7 h-p
**Uncertainty:** High
**Predecessors:** US-012, US-001
**Initial plan:** IT-002

#### Acceptance criteria
**US-013-AC-01:** Al escanear un QR de lista, el sistema comparará la hora actual con la condición horaria del QR.
**US-013-AC-02:** Si está dentro de la hora promocional, la pantalla mostrará el mensaje en verde "Acceso Gratuito".
**US-013-AC-03:** Si el cliente llega tarde a su tramo, la pantalla mostrará una alerta en naranja indicando "Fuera de hora - Cobrar [X]€".

#### Verification and constraints
El sistema debe utilizar la hora del servidor principal y no la hora local del dispositivo del portero para evitar manipulaciones en el escaneo.
