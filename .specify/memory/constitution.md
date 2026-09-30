# Software de Gestión Nocturna — Proyecto Constitution

## Prefacio & Propósito
Este documento define las reglas de gobierno, principios arquitectónicos y estándares no negociables del proyecto desarrollado por **NightShift Software** para nuestro cliente **Grupo Velvet Nights S.L.**

Todas las especificaciones, tareas, planes de desarrollo y decisiones de código deberán alinearse estrictamente con esta Constitución. Ninguna presión de entrega o requisito funcional justificará la violación de estos principios.

---

## 1. Principios de Misión Crítica y Rendimiento Operativo

### 1.1. Tolerancia Cero al Downtime y Resiliencia en Alta Concurrencia
Dado el contexto de máxima concurrencia en los accesos de los locales del Grupo Velvet Nights S.L. (especialmente en franjas pico):
* El sistema debe absorber picos masivos de peticiones simultáneas sin degradación del servicio.
* **Resiliencia local:** El escaneo y validación en puerta **debe funcionar offline-first** o con caché local resiliente. Una caída de red celular o Wi-Fi jamás detendrá la entrada de asistentes ni el registro de accesos.

### 1.2. Latencia Ultra Baja en Puerta
* La lectura y validación de entradas mediante escáner QR en puerta debe procesarse e indicar resultado en **< 300 ms**.
* Cualquier arquitectura, llamada a red o procesamiento bloqueante que ralentice el flujo de acceso y genere colas será automáticamente rechazado.

---

## 2. Los Tres Pilares Operativos (Trazabilidad y Sincronización)

Toda funcionalidad del sistema debe dar servicio y mantener conectados de forma simultánea a los tres actores clave:

### 2.1. El Asistente (Compra Autónoma y Fluida)
* **Autonomía total:** Proceso de compra y obtención de entrada 100% autoservicio, sin fricciones ni esperas en taquilla.
* Los pases y entradas deben generarse e integrarse de forma inmediata en formato digital/Wallet para agilizar la llegada al local.

### 2.2. El Relaciones Públicas (Automatización de Comisiones)
* **Atribución inmutable:** Generación de enlaces y códigos QR personalizados por RRPP.
* **Cálculo automático e íntegro:** Las comisiones se calculan en tiempo real al validar el acceso en puerta. Se prohíbe cualquier flujo de liquidación manual o editable a posteriori sin registro de auditoría.

### 2.3. Personal de Puerta y Control de Aforo
* **Sincronización al milisegundo:** Cada escaneo debe actualizar el aforo global exacto del local en tiempo real de forma centralizada.
* **Integridad del límite legal:** El sistema bloqueará de forma autónoma la validación de nuevas entradas al alcanzar el 100% del aforo permitido, notificando inmediatamente a gerencia.

---

## 3. Seguridad, Auditoría y Prevención de Fraude

### 3.1. Protección de Datos y Privacidad (GDPR)
* Recolección mínima de datos personales para la venta de entradas y acceso.
* Tratamiento encriptado de la información de los asistentes y consentimiento explícito y revocable para comunicaciones comerciales.

### 3.2. Auditoría Financiera e Inmutabilidad de Registros
* Ni el personal de puerta, ni los RRPPs, ni la administración del Grupo Velvet Nights S.L. podrán modificar o eliminar registros históricos de entradas validadas o comisiones devengadas.
* Cualquier anulación o rectificación requerirá una transacción inversa firmada con traza completa de auditoría (usuario, hora y motivo).

---

## 4. Estándares Técnicos y UX Operativa

### 4.1. Interfaces Operativas Ultrasimples
* La interfaz para el personal de puerta debe estar diseñada para uso a una sola mano, en entornos de baja iluminación y alta velocidad.
* Se requiere un máximo de **1 toque o interacción** tras el escaneo para resolver excepciones (descuentos, edad, incidencias).

### 4.2. Cobertura de Pruebas y Stress Testing
* **100% de cobertura** en el motor de cálculo de comisiones de RRPP y el contador de aforo en tiempo real.
* Pruebas de carga obligatorias antes de cada despliegue simularán un tráfico de validación equivalente a la capacidad máxima de todos los locales del Grupo Velvet Nights S.L. actuando en simultáneo.

---

## 5. Gobierno y Modificaciones

* **Inviolabilidad:** Este documento es la norma superior. Ninguna funcionalidad se dará por completada si vulnera alguno de los puntos aquí expuestos.
* **Enmiendas:** Toda modificación a esta Constitución requerirá la aprobación unánime de la dirección técnica de **NightShift Software** y los responsables de operaciones del **Grupo Velvet Nights S.L.**
