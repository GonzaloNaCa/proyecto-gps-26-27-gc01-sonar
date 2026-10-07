# EP-003 Sistema de Relaciones Públicas (RRPP) y Listas

**Goals:** G-02 (Trazabilidad de los Relaciones Públicas (PR)), G-03 (Sincronización en Puerta)
**Baseline:** requirements-v1-reviewed
**Boundary:** La gestión de pagos o transferencias bancarias a los RRPP queda expresamente excluida. Solo se simulará el cálculo de los importes acumulados con datos ficticios.

## Epic outcome
Los relaciones públicas (RRPP) disponen de una herramienta autónoma para generar sus listas de invitados, atraer clientes con condiciones dinámicas y monitorizar las comisiones generadas por su trabajo de captación.

## Stories

### US-010 Generar enlace de invitación de RRPP
> Como relaciones públicas, quiero generar un enlace web único asociado a mi perfil, para enviarlo por redes sociales y que las entradas obtenidas a través de él se asocien a mi cuenta.
**User story (As a / I want / so that):** As an RRPP, I want a unique invitation link associated with my synthetic profile, so that ticket sales can be attributed to my referral account.

**Priority:** Must
**Estimate:** 5 h-p
**Priority rationale:** Valor: materializa la atribución requerida por G-02 y habilita las conversiones del RRPP. Riesgo: enlaces duplicados, falsificados o con identificadores personales invalidan la trazabilidad. Dependencias: US-011 y US-012 consumen el enlace; requiere un perfil RRPP autorizado.
**Uncertainty:** Low
**Predecessors:** Ninguna
**Initial plan:** IT-002

#### Acceptance criteria
**US-010-AC-01:** El panel del RRPP debe tener un botón para "Crear nueva lista".
**US-010-AC-02:** El sistema debe generar una URL única que incluya el identificador del RRPP en los parámetros.
**US-010-AC-03:** El sistema debe proporcionar un botón rápido para copiar el enlace al portapapeles del dispositivo móvil.
**US-010-AC-04:** Si el navegador deniega el acceso al portapapeles, el enlace debe seguir visible y seleccionable para copiarlo manualmente.
**US-010-AC-05:** Un usuario sin rol RRPP no podrá generar ni administrar enlaces de RRPP.
**US-010-AC-06:** Si el enlace es desconocido o su referencia fue alterada, el sistema no atribuirá una reserva y mostrará un estado no válido.

#### Verification and constraints
El identificador generado no debe exponer datos personales sensibles del RRPP en la URL.

#### Need and objective
**Need:** El RRPP necesita compartir una referencia distinguible para atribuir las reservas asociadas a su captación.
**Objective:** Contribuir a G-02 con una referencia única que permita contar conversiones de forma reproducible.

#### Business rules
- Cada enlace corresponde a un perfil RRPP sintético autorizado y permite identificar su atribución sin exponer identidad personal.
- La URL debe distinguirse de otros enlaces activos; su uso no equivale por sí solo a una entrada validada.
- Sólo una cuenta con rol RRPP puede generar el enlace.

#### Constraints
- No se incluyen nombres, correos ni identificadores personales reales en la URL.
- Las cuentas, los eventos y los datos de prueba son sintéticos; no se integra con redes sociales externas.

#### Non-functional requirements
- El enlace debe resistir falsificación o manipulación de la atribución, conforme a la protección de enlaces exigida por la constitución.
- El flujo de copiar ofrece confirmación accesible y alternativa cuando el permiso del portapapeles no está disponible.

#### Edge cases
- El portapapeles no está disponible: se muestra el enlace y una alternativa manual, sin perderlo.
- El token es desconocido o alterado: no se atribuye una reserva y se muestra un estado no válido.
- El usuario carece del rol RRPP: se deniega la generación sin revelar datos del perfil.

#### Dependencies and assumptions
- US-011 y US-012 consumen la referencia para atribución y alta en lista.
- Supuesto: el entorno dispone de un perfil RRPP sintético cuya autorización puede comprobarse.
- La autenticación/autorización es un prerrequisito de producto no desglosado en una historia del catálogo; confirmar dónde se especifica.


### US-011 Consultar comisiones acumuladas
> Como relaciones públicas, quiero ver un panel con el recuento de personas que han entrado mediante mi enlace esta noche, para saber exactamente qué rendimiento he generado.

**Priority:** Should
**Estimate:** 4 h-p
**Priority rationale:** Valor: muestra el rendimiento del RRPP tras la captación y asistencia. Riesgo: un cálculo no determinista contradice la exigencia constitucional de auditoría. Dependencias: necesita atribución de US-010 y validaciones de puerta de US-001.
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
**User story (As a / I want / so that):** As an attendee, I want to join an RRPP's synthetic guest list, so that I can receive the entry conditions that apply to that list.

**Priority:** Must
**Estimate:** 6 h-p
**Priority rationale:** Valor: habilita la captación atribuible de G-02 y el acceso por lista de G-03. Riesgo: duplicados o condiciones ambiguas producen decisiones de puerta incorrectas. Dependencias: requiere el enlace de US-010 y el contrato de validación de US-013.
**Uncertainty:** Medium
**Predecessors:** US-010
**Initial plan:** IT-002

#### Acceptance criteria
**US-012-AC-01:** Al acceder al enlace del RRPP, el cliente verá las condiciones de la lista claramente especificadas (ej. precio por tramo horario).
**US-012-AC-02:** El asistente deberá elegir una identidad sintética del entorno de prueba; no se solicitarán ni guardarán nombre, email u otros datos personales reales.
**US-012-AC-03:** El sistema generará un QR de referencia único asociado a la lista y a sus condiciones, sin incluir datos personales.
**US-012-AC-04:** Una identidad sintética sólo podrá registrarse una vez en la misma lista para el mismo evento/día; un intento repetido mostrará la inscripción existente.
**US-012-AC-05:** Si la lista está cerrada o el enlace no es válido, el sistema no completará la inscripción y mostrará un motivo comprensible.

#### Verification and constraints
El formulario de registro debe evitar que la misma identidad sintética se apunte varias veces a la misma lista para el mismo día.

#### Need and objective
**Need:** El asistente necesita conocer y conservar las condiciones de una lista antes de llegar a puerta.
**Objective:** Contribuir a G-02 vinculando la inscripción a un enlace RRPP y a G-03 proporcionando una referencia verificable para el acceso.

#### Business rules
- Una inscripción pertenece a un enlace/lista, un evento y una identidad sintética; no se duplican inscripciones para la misma combinación.
- Las condiciones y ventanas horarias deben mostrarse antes de confirmar la inscripción.
- La entrada por lista no se considera autorizada hasta que US-013 valide la referencia y aplique las condiciones vigentes.
- El criterio inclusivo/exclusivo en el instante límite de cada ventana requiere decisión del equipo de producto; no queda fijado por esta historia.

#### Constraints
- Se prohíbe usar datos personales reales; los nombres/emails no son necesarios para el flujo de prueba.
- El QR no debe transportar información personal ni permitir alterar las condiciones.
- Las listas y eventos usan datos sintéticos.

#### Non-functional requirements
- Las condiciones deben ser legibles y accesibles antes de confirmar.
- La referencia debe resistir falsificación y reutilización; la validación temporal se apoya en el reloj de servidor indicado en US-013.
- La inscripción repetida debe ser idempotente para la misma identidad/lista/evento.

#### Edge cases
- Inscripción duplicada: devolver la inscripción ya existente, sin emitir otra referencia válida.
- Enlace desconocido, lista cerrada o QR alterado: no completar la inscripción o no conceder acceso; mostrar un mensaje recuperable.
- Fallo de conexión durante el alta: informar que el resultado está pendiente y permitir consultar/reintentar sin duplicar.
- Hora exactamente en el límite de la promoción: aplicar la regla sólo cuando el equipo haya aprobado si el límite es inclusivo o exclusivo.

#### Dependencies and assumptions
- Depende funcionalmente del enlace/lista de US-010 y del mecanismo de comprobación de US-013.
- Supuesto: el entorno proporciona identificadores sintéticos estables para deduplicar inscripciones sin PII.


### US-013 Validar acceso por lista de invitados
> Como personal de puerta (portero), quiero escanear un QR de lista y que el sistema compruebe la hora actual, para saber si el cliente entra gratis o si debo cobrarle en puerta según sus condiciones.

**Priority:** Must
**Estimate:** 7 h-p
**Priority rationale:** Valor: aplica en puerta las condiciones de captación de G-02 y mantiene una decisión sincronizada de acceso G-03. Riesgo: hora local manipulable o QR reutilizado causa cobros/accesos erróneos. Dependencias: US-012 emite la referencia y US-001 aporta el flujo de escaneo.
**Uncertainty:** High
**Predecessors:** US-012, US-001
**Initial plan:** IT-002

#### Acceptance criteria
**US-013-AC-01:** Al escanear un QR de lista, el sistema comparará la hora actual con la condición horaria del QR.
**US-013-AC-02:** Si está dentro de la hora promocional, la pantalla mostrará el mensaje en verde "Acceso Gratuito".
**US-013-AC-03:** Si el cliente llega tarde a su tramo, la pantalla mostrará una alerta en naranja indicando "Fuera de hora - Cobrar [X]€".

#### Verification and constraints
El sistema debe utilizar la hora del servidor principal y no la hora local del dispositivo del portero para evitar manipulaciones en el escaneo.
