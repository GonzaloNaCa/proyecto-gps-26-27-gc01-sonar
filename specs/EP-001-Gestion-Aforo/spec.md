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
