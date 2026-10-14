# Disponibilidad y capacidad por iteración

Este registro incorpora los datos ya publicados en `capacity.md` para Sprint 1. Los datos no disponibles se conservan como pendientes; las cifras registradas no constituyen una confirmación individual nueva, una asignación de historias ni un compromiso. La constitución fija iteraciones de una semana.

## Datos de iteración

| Campo | Valor |
|---|---|
| Iteración / ID | Sprint 1; equivalencia con IT-001 pendiente de confirmar |
| Inicio y fin | Pendiente; no constan fechas |
| Duración acordada | 1 semana según la constitución |
| Alcance y baseline de requisitos | Baseline `requirements-v1-reviewed`; alcance inicial documentado como IT-001 en las especificaciones |
| Fuente y fecha de confirmación de disponibilidad | `docs/organization/capacity.md`; fecha de confirmación por el equipo pendiente |

## Cálculo individual

Las cifras nominales, las deducciones y la capacidad efectiva de esta tabla se transcriben de `capacity.md`. Las ausencias no se desglosan allí, por lo que se debe validar que no haya ninguna deducción pendiente antes de tratar el resultado como capacidad confirmada.

| Integrante | Rol/capacidad relevante | Horas programadas (nominales) | Ausencias planificadas | Reuniones | Coordinación, gestión y otros | Imprevistos | Capacidad efectiva según fuente | Fuente/confirmación |
|---|---|---:|---|---:|---:|---:|---:|---|
| Pablo Carrasco | DevOps / QA | 10 h | Pendiente de confirmar | 1,5 h | 1 h | 0,5 h | 7 h | `capacity.md`; confirmación individual y fecha pendientes |
| Javier Montero | Scrum Master | 10 h | Pendiente de confirmar | 2,5 h | 0,5 h | 0,5 h | 6,5 h | `capacity.md`; confirmación individual y fecha pendientes |
| Jaime Quijada | Developer | 10 h | Pendiente de confirmar | 1,5 h | 0 h | 0,5 h | 8 h | `capacity.md`; confirmación individual y fecha pendientes |
| Gonzalo Naranjo | Product Owner | 10 h | Pendiente de confirmar | 1,5 h | 1,5 h | 0,5 h | 6,5 h | `capacity.md`; confirmación individual y fecha pendientes |
| Jorge Vaquero | Tech Lead | 10 h | Pendiente de confirmar | 1,5 h | 1 h | 0,5 h | 7 h | `capacity.md`; confirmación individual y fecha pendientes |

**Fórmula individual**

`Capacidad efectiva (h) = horas programadas nominales - ausencias dentro del horario programado - reuniones no incluidas ya en las horas nominales - otras obligaciones fijas no incluidas previamente - imprevistos descontados.`

- No se vuelven a descontar reuniones, ausencias u obligaciones que ya se hayan excluido de las horas nominales.
- No registrar horas desconocidas como cero. En este registro, las ausencias siguen pendientes y las capacidades efectivas se muestran como las cifras publicadas en `capacity.md`, sujetas a validar ese dato.
- No aplicar un porcentaje de enfoque o disponibilidad adicional: `capacity.md` justifica las deducciones hora a hora.

## Resumen del equipo

| Iteración | Miembros incluidos | Capacidad nominal total (h) | Reuniones (h) | Otras obligaciones (h) | Imprevistos (h) | Capacidad efectiva total según fuente (h) | Datos pendientes |
|---|---:|---:|---:|---:|---:|---:|---|
| Sprint 1 | 5 | 50 | 8,5 | 4 | 2,5 | 35 | Fechas, ausencias, confirmaciones individuales y equivalencia Sprint 1 / IT-001 |

**Fórmula de equipo**

`Capacidad nominal del equipo = suma de horas nominales individuales.`

`Capacidad efectiva del equipo = suma de capacidades efectivas individuales = capacidad nominal - deducciones explícitas no contabilizadas previamente.`

Las 35 h efectivas resultan de sumar las capacidades publicadas (7 + 6,5 + 8 + 6,5 + 7). Las deducciones explícitas suman 15 h (8,5 de reuniones + 4 de coordinación/gestión + 2,5 de imprevistos). No se ha asumido una deducción de ausencias igual a cero.

## Capacidad por rol

Este desglose refleja la capacidad indicada por rol, no una asignación de trabajo a personas.

| Rol | Miembro(s) | Capacidad efectiva según fuente (h) | Trabajo estimado asignado por rol (h-p) | Brecha o riesgo observado |
|---|---|---:|---:|---|
| Developer | Jaime Quijada | 8 | Pendiente | No hay asignación de historias por persona/rol |
| Tech Lead | Jorge Vaquero | 7 | Pendiente | No hay asignación de historias por persona/rol |
| DevOps / QA | Pablo Carrasco | 7 | Pendiente | No hay asignación de historias por persona/rol |
| Scrum Master | Javier Montero | 6,5 | Pendiente | No hay asignación de historias por persona/rol |
| Product Owner | Gonzalo Naranjo | 6,5 | Pendiente | No hay asignación de historias por persona/rol |

## Comprobación contra estimaciones

Las sumas siguientes se calculan con las estimaciones en h-p y los campos `Initial plan` publicados en las especificaciones. Son una comprobación de alcance inicial, no un compromiso aprobado.

| Iteración indicada en las especificaciones | Historias candidatas y estimación (h-p) | Total estimado (h-p) | Capacidad efectiva del equipo para esa iteración | Resultado |
|---|---|---:|---:|---|
| IT-001 | US-001 (6), US-002 (5), US-003 (3), US-006 (4) | 18 | Sprint 1: 35 h, solo si el equipo confirma que Sprint 1 corresponde a IT-001 | No evaluable como compromiso hasta confirmar la equivalencia, las ausencias y las dependencias |
| IT-002 | US-004 (4), US-007 (7), US-008 (5), US-010 (5), US-012 (6), US-013 (7), US-014 (6) | 40 | Pendiente de calcular con disponibilidad confirmada para IT-002 | No evaluable |
| IT-003 | US-005 (6), US-009 (3), US-011 (4), US-015 (4), US-016 (7) | 24 | Pendiente de calcular con disponibilidad confirmada para IT-003 | No evaluable |

No se han asignado historias a miembros ni roles. El total agregado no acredita capacidad para una habilidad concreta. Además, US-001 está indicada para IT-001 aunque su especificación identifica el contrato QR de US-007 como dependencia y US-007 figura en IT-002; el equipo debe resolver explícitamente ese orden antes de comprometer el alcance.

## Coste y unidades

- La estimación de esfuerzo principal es en horas-persona (`h-p`). Se compara con capacidad efectiva expresada en horas de trabajo del equipo (`h`); ambas representan esfuerzo humano, no duración de calendario.
- Para convertir esfuerzo en coste monetario, registrar la tarifa acordada por persona o rol y su moneda: `coste estimado = suma de (h-p por persona/rol × tarifa por hora)`.
- Las tarifas no constan en la documentación consultada; el coste monetario queda pendiente y no se infiere de las horas.

## Incertidumbres y validación

| Dato o supuesto | Estado | Responsable por rol | Cuándo se valida | Impacto si no se resuelve |
|---|---|---|---|---|
| Fechas de inicio y fin de Sprint 1 | Pendiente | Scrum Master | Antes de confirmar la iteración | No se puede asociar la disponibilidad a un intervalo calendario |
| Ausencias por integrante | Pendiente | Cada integrante / Scrum Master | Antes de cerrar capacidad de la iteración | Las 35 h podrían sobreestimar capacidad disponible |
| Confirmación individual y fecha de las horas de `capacity.md` | Pendiente | Cada integrante | Antes de comprometer historias | La capacidad publicada no queda verificada por cada persona |
| Correspondencia entre Sprint 1 e IT-001 | Pendiente | Scrum Master / equipo | Al aprobar la planificación | No se puede usar 35 h para evaluar IT-001 |
| Capacidad por integrante para IT-002 e IT-003 | Pendiente | Cada integrante / Scrum Master | Antes de planificar cada iteración | No se pueden evaluar las estimaciones de esas iteraciones |
| Asignación de esfuerzo por persona o rol | Pendiente | Equipo | Durante la planificación | No se pueden comprobar límites individuales o de habilidad |
| Tarifas horarias y moneda | Pendiente | Responsable de costes / equipo | Antes del cálculo monetario | No se puede expresar el coste en moneda |
| Dependencia US-001 → US-007 frente a sus iteraciones iniciales | Pendiente de decisión | Product Owner / equipo | Antes de comprometer IT-001 e IT-002 | Riesgo de planificar el consumidor antes que el contrato QR |

**Resultado de capacidad:** Sprint 1 tiene 35 h efectivas según el registro publicado, sujeto a las validaciones indicadas. IT-001 solo tendría un margen agregado preliminar de 17 h (35 h − 18 h-p) si se confirma que ambos identificadores corresponden a la misma iteración; no es una aprobación porque faltan confirmaciones y revisión de dependencias. IT-002, IT-003 y el coste monetario son `No evaluable` con los datos disponibles.

Para las siguientes iteraciones, duplicar el registro individual y el resumen, indicando las fechas reales, las disponibilidades confirmadas, las estimaciones vigentes y la baseline aprobada. No reutilizar automáticamente las horas de Sprint 1.