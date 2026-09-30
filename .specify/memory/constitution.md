# Constitución del Proyecto — NightShift Software

**Cliente:** Grupo Velvet Nights S.L.
**Versión:** 0.0.1
**Fecha de ratificación:** 2026-09-30
**Última modificación:** 2026-09-30

Esta constitución es la norma superior y estable del proyecto. Define los principios no negociables que deben respetarse en todas las especificaciones, planes, tareas e implementaciones. No describe qué funcionalidades se construyen ni cómo se implementan: establece los principios de gobierno y las directrices de desarrollo de NightShift Software.

---

## 1. Core Principles

### 1.1 Especificación y trazabilidad

Toda funcionalidad debe estar especificada antes de implementarse. Debe poder seguirse la relación:

**Necesidad → requisito → plan → tareas → código → pruebas**

- No se implementarán funcionalidades que no estén justificadas por una especificación aprobada.
- Cada artefacto (historia, tarea, commit, prueba) debe referenciar el requisito u objetivo que lo origina.

### 1.2 Disciplina de alcance del MVP

El equipo se centra en las funcionalidades necesarias para un producto mínimo viable que conecte a los tres actores clave: asistente, relaciones públicas (RRPP) y personal de puerta.

Toda ampliación de alcance deberá:

- Estar justificada.
- Ser priorizada.
- Evaluar su impacto en plazo, coste y capacidad del equipo.
- Quedar documentada como decisión humana.

### 1.3 Calidad y comportamiento verificable

Los requisitos deben ser claros, medibles y comprobables. Cada funcionalidad debe incluir:

- Criterios de aceptación.
- Tratamiento de errores.
- Pruebas adecuadas (unitarias, de integración y, cuando aplique, de carga).
- Cumplimiento de la Definition of Done.

Una funcionalidad no se considera terminada únicamente porque el código funcione en condiciones ideales.

### 1.4 Fiabilidad y consistencia bajo alta concurrencia

El sistema debe mantener su corrección en los picos de máxima demanda propios de las puertas de los locales nocturnos.

- El **aforo** debe ser consistente y sincronizado en tiempo real entre todos los puntos de control; una entrada no puede validarse dos veces ni contarse de forma errónea.
- El **cálculo de comisiones** de RRPP debe ser determinista, auditable y reproducible a partir de las ventas registradas.
- Las operaciones críticas (compra, validación de QR, atribución de comisión) deben ser idempotentes y tolerantes a reintentos y fallos parciales.
- Los requisitos de rendimiento y concurrencia deben expresarse con cifras verificables mediante pruebas de carga.

### 1.5 Seguridad, privacidad y datos sintéticos

El proyecto utilizará exclusivamente datos ficticios o sintéticos. La solución deberá:

- Evitar el uso de datos personales, bancarios o de pago reales.
- Validar todas las entradas.
- Proteger la información y las operaciones, incluyendo la autenticidad de los códigos QR y de los enlaces de RRPP frente a falsificación o reutilización.
- Aplicar control de acceso por rol (asistente, RRPP, personal de puerta, administración).
- Considerar la seguridad desde la especificación hasta las pruebas.

### 1.6 Usabilidad y accesibilidad

Las funcionalidades deben ser comprensibles, consistentes y fáciles de utilizar en su contexto real de uso.

- El flujo de compra debe ser autónomo y sin esperas para el asistente.
- La interfaz de puerta debe ser rápida, legible en condiciones de poca luz y utilizable con una sola mano.
- Los mensajes de error deben ser claros y ofrecer una forma de continuar.
- Los flujos principales deberán diseñarse teniendo en cuenta la accesibilidad y la diversidad de usuarios.

---

## 2. Development and Documentation Standards

### 2.1 Responsabilidad de cada artefacto

| Artefacto | Responsabilidad |
|---|---|
| `mission.md` | Explica por qué existe el producto, para quién y qué valor aporta. |
| `goals.md` | Define objetivos, métricas, alcance, exclusiones, supuestos y restricciones. |
| `spec.md` | Explica **qué** se necesita y **por qué**. |
| `plan.md` | Explica **cómo** se abordará técnicamente. |
| `tasks.md` | Descompone el plan en trabajo concreto y ejecutable. |

Se mantiene una separación estricta entre el qué/por qué (especificación) y el cómo (plan). Las especificaciones no prescriben tecnología; los planes no introducen requisitos nuevos.

### 2.2 Documentación de decisiones

- Las decisiones importantes se documentan en la Wiki del repositorio, con su justificación y alternativas descartadas.
- Los artefactos deben mantener la trazabilidad entre ellos y actualizarse cuando cambien sus referencias.

### 2.3 Control de versiones

- Todo el trabajo se realiza en el repositorio Git del proyecto mediante ramas y *pull requests* revisadas por al menos un compañero.
- Los mensajes de commit deben ser descriptivos y referenciar la historia o tarea asociada.

### 2.4 Marco de trabajo ágil

- Se trabaja con Scrum en iteraciones de **una semana**, con entregas incrementales revisables.
- Se limita el trabajo en curso (WIP) para favorecer la finalización sobre el inicio de tareas.
- Cada iteración debe producir un incremento estable y ejecutable.

---

## 3. Quality Gates and Delivery Workflow

Antes de aprobar una especificación, un plan o una implementación, debe comprobarse que:

- Cumple los principios de esta constitución.
- Respeta el alcance acordado en `goals.md`.
- Mantiene la trazabilidad.
- Define criterios verificables.
- Considera calidad, pruebas, seguridad y accesibilidad.
- No contiene decisiones importantes sin justificar.

Comprobaciones adicionales antes de aceptar una implementación:

- Las pruebas automatizadas pasan y cubren los criterios de aceptación.
- Los escenarios críticos de concurrencia (compra simultánea, doble escaneo de QR, sincronización de aforo, atribución de comisiones) han sido verificados.
- No existen defectos bloqueantes abiertos.
- La documentación necesaria para instalar y ejecutar el incremento está actualizada.
- Se ha realizado revisión por pares del código.

---

## 4. Governance

- La constitución tiene prioridad sobre el resto de los documentos del proyecto.
- Cualquier modificación deberá:
  - Estar justificada.
  - Ser aprobada explícitamente por el equipo.
  - Registrar la fecha y la nueva versión.
  - Indicar qué documentos o decisiones resultan afectados.
- El versionado sigue el esquema semántico: **MAJOR** para cambios o eliminación de principios, **MINOR** para nuevos principios o secciones, **PATCH** para aclaraciones.
- Las excepciones deberán ser explícitas, justificadas, aprobadas y, cuando sea posible, temporales, registrándose en la Wiki.
- La constitución se revisará al cierre de cada hito del proyecto.

---

## Historial de versiones

| Versión | Fecha | Cambio |
|---|---|---|
| 0.0.1 | 2026-09-30 | Versión inicial. |ón técnica de **NightShift Software** y los responsables de operaciones del **Grupo Velvet Nights S.L.**
