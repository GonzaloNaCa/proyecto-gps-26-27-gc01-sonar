# EP-002 Venta Anticipada al Cliente

**Goals:** G-01 (Autonomía del cliente), G-02 (Claridad y confianza)
**Baseline:** requirements-v1-reviewed
**Boundary:** Quedan expresamente excluidos los pagos reales, integraciones bancarias y facturación real. Solo se simulará el flujo de reserva con datos ficticios.

## Epic outcome
El cliente puede explorar los eventos disponibles de la discoteca, seleccionar su entrada y completar una simulación de compra para obtener un código QR válido que le permita el acceso.

## Stories

### US-006 Consultar cartelera de eventos
> Como cliente, quiero ver una lista de las próximas fiestas programadas, para decidir a qué evento quiero asistir.

**Priority:** Must
**Estimate:** 4 h-p
**Uncertainty:** Low
**Predecessors:** Ninguna
**Initial plan:** IT-001

#### Acceptance criteria
**US-006-AC-01:** El sistema mostrará un listado de eventos ordenados cronológicamente por fecha más próxima.
**US-006-AC-02:** Cada tarjeta de evento mostrará su nombre, fecha, hora de apertura, precio de entrada general y una imagen de cartel.

#### Verification and constraints
Los eventos mostrados deben cargarse desde un catálogo de datos ficticios.


### US-007 Comprar entrada anticipada (Simulación)
> Como cliente, quiero completar un formulario de reserva de entrada, para asegurar mi plaza antes de ir a la discoteca y evitar las colas en taquilla.

**Priority:** Must
**Estimate:** 7 h-p
**Uncertainty:** Medium
**Predecessors:** US-006
**Initial plan:** IT-002

#### Acceptance criteria
**US-007-AC-01:** El sistema pedirá el nombre, el correo electrónico y el tipo de entrada (General o VIP).
**US-007-AC-02:** Al pulsar "Confirmar", el sistema simulará una transacción exitosa sin solicitar datos bancarios reales.
**US-007-AC-03:** El sistema generará y mostrará por pantalla un código QR único asociado a esa entrada que posteriormente podrá ser leído por la puerta (US-001).

#### Verification and constraints
Existe una restricción estricta de no utilizar pasarelas de pago reales ni recoger datos financieros del usuario.


### US-008 Recibir entrada por correo electrónico
> Como cliente, quiero recibir mi entrada con el código QR por correo electrónico, para poder enseñarla en la puerta aunque cierre la página web.

**Priority:** Should
**Estimate:** 5 h-p
**Uncertainty:** Medium
**Predecessors:** US-007
**Initial plan:** IT-002

#### Acceptance criteria
**US-008-AC-01:** Tras confirmar la reserva (US-007), el sistema enviará automáticamente un correo electrónico a la dirección proporcionada.
**US-008-AC-02:** El correo incluirá los detalles del evento (fecha, hora, nombre) y la imagen escaneable del código QR.

#### Verification and constraints
Se utilizará un servidor de correo en modo de prueba o datos sintéticos para evitar enviar spam a direcciones reales.


### US-009 Consultar estado de la entrada (Validez)
> Como cliente, quiero poder consultar si mi entrada sigue siendo válida o si ya ha sido utilizada, para tener seguridad de que podré acceder al local sin problemas.

**Priority:** Could
**Estimate:** 3 h-p
**Uncertainty:** Low
**Predecessors:** US-007
**Initial plan:** IT-003

#### Acceptance criteria
**US-009-AC-01:** El cliente podrá introducir el localizador de su entrada en una sección de "Mis Entradas".
**US-009-AC-02:** El sistema indicará si el estado de la entrada es "Válida" o "Ya Utilizada".

#### Verification and constraints
El estado debe actualizarse automáticamente si la entrada es escaneada en puerta (US-001).
