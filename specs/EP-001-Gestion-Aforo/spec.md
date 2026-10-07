# EP-001 Control de Accesos y Aforo en Tiempo Real

**Goals:** G-01 (Agilizar acceso), G-02 (Control de aforo legal)
**Baseline:** requirements-v1-reviewed
**Boundary:** Control digital mediante escaneo de dispositivos móviles. Queda excluida la integración con tornos físicos de la discoteca y la conexión con bases de datos policiales reales.

## Epic outcome
El personal de puerta puede validar las entradas rápidamente mediante un escáner y los responsables del local conocen el aforo exacto en tiempo real para evitar aglomeraciones y cumplir con la normativa.

## Stories

### US-001 Escanear entrada con código QR
> Como personal de puerta (portero), quiero escanear el código QR de la entrada del cliente desde mi dispositivo móvil, para validar su acceso de forma inmediata y sin esperas.

**Priority:** Must
**Estimate:** 6 h-p
**Uncertainty:** Low
**Predecessors:** Ninguna
**Initial plan:** IT-001

#### Acceptance criteria
**US-001-AC-01:** El sistema debe utilizar la cámara del dispositivo para leer un código QR válido en menos de 2 segundos.
**US-001-AC-02:** Si el QR es válido y no ha sido utilizado, la pantalla debe mostrar un mensaje en verde ("Acceso Permitido") y registrar la hora de entrada.
**US-001-AC-03:** Si el QR ya ha sido escaneado previamente, el sistema debe mostrar una alerta en rojo ("Entrada Duplicada") y bloquear el acceso.
**US-001-AC-04:** El sistema debe permitir escanear sin conexión a internet de forma temporal y sincronizarse cuando recupere la red.

#### Verification and constraints
El escaneo debe probarse con una base de datos de 50 QRs ficticios (datos sintéticos) para simular alta concurrencia. La interfaz debe ser accesible y tener alto contraste para entornos oscuros (condición de luz de la discoteca).


### US-002 Visualizar contador de aforo en tiempo real
> Como gerente de sala, quiero visualizar un contador dinámico con las personas que hay dentro del local, para asegurar que no superamos el aforo máximo legal permitido.

**Priority:** Must
**Estimate:** 5 h-p
**Uncertainty:** Low
**Predecessors:** US-001 (Depende de los accesos validados)
**Initial plan:** IT-001

#### Acceptance criteria
**US-002-AC-01:** El panel principal debe mostrar el número total de asistentes restando automáticamente las salidas registradas de las entradas validadas.
**US-002-AC-02:** Cuando el aforo alcance el 90% de su capacidad legal máxima, el contador debe parpadear en color naranja.
**US-002-AC-03:** Cuando se alcance el 100% de ocupación, el sistema debe bloquear temporalmente nuevos escaneos de entrada (US-001) y emitir una alerta sonora.

#### Verification and constraints
El contador debe actualizarse con una latencia inferior a 1 segundo al recibir el aviso de la base de datos.


### US-003 Registrar salida manual de un cliente
> Como personal de puerta (portero), quiero registrar manualmente la salida de un cliente pulsando un botón en la app, para que el sistema reste una persona del aforo actual y libere espacio en el local.

**Priority:** Must
**Estimate:** 3 h-p
**Uncertainty:** Low
**Predecessors:** US-002
**Initial plan:** IT-001

#### Acceptance criteria
**US-003-AC-01:** La pantalla principal del escáner debe incluir un botón de acceso rápido denominado "Registrar Salida".
**US-003-AC-02:** Al confirmar la acción, el sistema debe reducir en 1 el contador global de aforo de forma inmediata.
**US-003-AC-03:** El sistema debe guardar un registro interno (log) con la hora exacta en la que se produjo la salida.

#### Verification and constraints
El botón de salida debe tener una ubicación y un color (ej. gris o azul) que evite su pulsación accidental mientras se intentan escanear códigos QR de entrada.


### US-004 Cerrar puertas por emergencia o aforo superado
> Como gerente de sala, quiero activar un botón de emergencia de "Cierre de puertas" en mi panel de control, para bloquear de inmediato todos los escáneres de los porteros ante una incidencia o inspección.

**Priority:** Should
**Estimate:** 4 h-p
**Uncertainty:** Medium
**Predecessors:** US-001, US-002
**Initial plan:** IT-002

#### Acceptance criteria
**US-004-AC-01:** El botón de cierre de emergencia debe requerir un cuadro de diálogo de doble confirmación ("¿Seguro que desea bloquear los accesos?") para activarse.
**US-004-AC-02:** Al activarse, todos los dispositivos del personal de puerta deben bloquear la cámara y mostrar una pantalla estática roja con el texto "Accesos Suspendidos".
**US-004-AC-03:** Únicamente un usuario logueado con el rol de Gerente podrá revertir este estado para reanudar la actividad normal.

#### Verification and constraints
El bloqueo debe propagarse y hacerse efectivo en todos los dispositivos conectados a la red del local en un tiempo máximo de 2 segundos tras la confirmación.


### US-005 Consultar historial de accesos por franja horaria
> Como gerente de sala, quiero visualizar una gráfica simple con el número de entradas validadas por cada hora, para analizar los picos de mayor afluencia y planificar mejor los turnos del personal en el futuro.

**Priority:** Could
**Estimate:** 6 h-p
**Uncertainty:** High
**Predecessors:** US-001
**Initial plan:** IT-003

#### Acceptance criteria
**US-005-AC-01:** El panel de estadísticas debe mostrar un gráfico de barras que agrupe las entradas validadas en intervalos de 60 minutos.
**US-005-AC-02:** Al pasar el cursor (o pulsar) sobre una barra, debe aparecer un recuadro indicando el número exacto de personas que entraron en esa franja.
**US-005-AC-03:** Los datos mostrados deben corresponder únicamente a la sesión de la noche en curso, reiniciándose al cerrar la jornada.

#### Verification and constraints
La generación del gráfico no debe ralentizar el rendimiento del contador en tiempo real (US-002).

