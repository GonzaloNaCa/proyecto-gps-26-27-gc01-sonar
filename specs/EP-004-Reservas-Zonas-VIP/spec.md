# EP-004 Reservas de Zonas VIP y Pagos Compartidos

**Goals:** G-01 (Autonomía del viajero/cliente), G-02 (Claridad y confianza)
**Baseline:** requirements-v1-reviewed
**Boundary:** Todo el proceso de reserva, selección de productos y pagos será estrictamente simulado con datos ficticios. Queda expresamente excluida la integración con pasarelas de pago reales o TPVs del local.

## Epic outcome
El cliente puede explorar visualmente la disponibilidad de los reservados VIP, configurar su reserva añadiendo productos anticipados y simular un pago fraccionado con su grupo de amigos.

## Stories

### US-014 Visualizar mapa interactivo de mesas
> Como cliente, quiero ver un plano del local con las zonas VIP disponibles y ocupadas, para elegir dónde quiero mi reservado según la ubicación de la pista o la cabina.

**Priority:** Should
**Estimate:** 6 h-p
**Uncertainty:** Medium
**Predecessors:** Ninguna
**Initial plan:** IT-002

#### Acceptance criteria
**US-014-AC-01:** La interfaz debe mostrar un mapa del local donde las mesas libres aparezcan en verde y las ocupadas en rojo.
**US-014-AC-02:** Al pulsar sobre una mesa libre, se desplegará una tarjeta indicando el precio mínimo y la capacidad máxima de personas.
**US-014-AC-03:** El estado de las mesas debe actualizarse para evitar reservas simultáneas de la misma zona.

#### Verification and constraints
El mapa puede ser un esquema simplificado (por ejemplo, una cuadrícula o matriz), no es obligatorio que sea un renderizado en 3D o complejo.


### US-015 Pre-seleccionar botellas (Simulación)
> Como cliente VIP, quiero elegir las botellas y complementos de mi mesa durante el proceso de reserva, para que estén preparadas cuando mi grupo llegue al local.

**Priority:** Could
**Estimate:** 4 h-p
**Uncertainty:** Low
**Predecessors:** US-014
**Initial plan:** IT-003

#### Acceptance criteria
**US-015-AC-01:** Tras seleccionar una mesa (US-014), el sistema mostrará un catálogo simulado de bebidas y precios.
**US-015-AC-02:** El cliente podrá añadir o quitar productos ajustándose al gasto mínimo exigido por la mesa elegida.
**US-015-AC-03:** El sistema calculará el precio total en tiempo real sumando los productos seleccionados.

#### Verification and constraints
El catálogo se cargará desde una lista estática de productos ficticios.


### US-016 Pagar reserva compartida (Simulación)
> Como cliente, quiero generar un enlace de pago fraccionado para mi grupo, para que cada amigo pague su parte de la mesa VIP antes de llegar al local de forma independiente.

**Priority:** Could
**Estimate:** 7 h-p
**Uncertainty:** High
**Predecessors:** US-014, US-015
**Initial plan:** IT-003

#### Acceptance criteria
**US-016-AC-01:** El cliente organizador podrá introducir el número de amigos para dividir el importe total a partes iguales.
**US-016-AC-02:** El sistema generará un enlace único que el organizador podrá compartir.
**US-016-AC-03:** Al entrar al enlace, cada usuario podrá pulsar "Simular Pago", lo que rellenará una barra de progreso del pago total.
**US-016-AC-04:** La reserva solo se marcará como "Confirmada" cuando la barra de progreso alcance el 100%.

#### Verification and constraints
La lógica debe controlar escenarios de errores, como que alguien intente pagar más de su parte o que el pago expire tras 24 horas sin completarse.
