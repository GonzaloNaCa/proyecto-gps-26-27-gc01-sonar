# Plantilla de disponibilidad y capacidad por iteración

Esta plantilla registra datos confirmados por el equipo; no asigna historias, personas ni compromisos. La constitución define iteraciones de una semana. Si el equipo acuerda otro horizonte para una iteración concreta, anótelo y use sus horas declaradas, sin asumir una jornada estándar ni un factor de enfoque.

## Datos de iteración

| Campo | Valor |
|---|---|
| Iteración / ID | Pendiente |
| Inicio y fin | Pendiente |
| Duración acordada | 1 semana según la constitución; confirmar fechas |
| Alcance y baseline de requisitos | Pendiente; registrar IDs/versiones exactos |
| Fuente y fecha de confirmación de disponibilidad | Pendiente |

## Cálculo individual

Completar una fila por miembro y por iteración. Usar un identificador de equipo si no hace falta incluir nombres. Las horas deben corresponder al intervalo indicado y a la disponibilidad confirmada por cada persona.

| ID de miembro | Rol/capacidad relevante | Horas programadas (nominales) | Ausencias planificadas | Reuniones | Otras obligaciones fijas | Capacidad efectiva | Fuente/confirmación |
|---|---|---:|---:|---:|---:|---:|---|
| Pendiente | Pendiente | Pendiente | Pendiente | Pendiente | Pendiente | Pendiente | Pendiente |

**Fórmula individual**

`Capacidad efectiva (h) = horas programadas nominales - ausencias dentro del horario programado - reuniones no incluidas ya en las horas nominales - otras obligaciones fijas no incluidas previamente.`

- Capacidad nominal: horas de trabajo programadas para el miembro en la iteración, según disponibilidad declarada antes de las deducciones registradas.
- Contar una ausencia o reunión una sola vez. Si la disponibilidad nominal ya las excluye, registrar cero en la deducción correspondiente y anotarlo en la fuente.
- No registrar horas desconocidas como cero. Marcar `Pendiente` hasta confirmar el dato.
- No aplicar un porcentaje de enfoque o disponibilidad salvo que el equipo lo acuerde, documente y justifique explícitamente.

## Resumen del equipo

| Iteración | Miembros incluidos | Capacidad nominal total (h) | Deducciones explícitas (h) | Capacidad efectiva total (h) | Datos pendientes |
|---|---:|---:|---:|---:|---|
| Pendiente | Pendiente | Pendiente | Pendiente | Pendiente | Pendiente |

**Fórmula de equipo**

`Capacidad nominal del equipo = suma de horas nominales individuales.`

`Capacidad efectiva del equipo = suma de capacidades efectivas individuales = capacidad nominal del equipo - deducciones explícitas no contabilizadas previamente.`

El total agregado no demuestra por sí solo que exista capacidad en una habilidad concreta. Completar también el desglose siguiente cuando el trabajo tenga requisitos de especialidad.

## Capacidad por habilidad

| Habilidad necesaria | Miembros con disponibilidad confirmada | Capacidad efectiva disponible (h) | Trabajo estimado dependiente (h-p) | Brecha o riesgo observado |
|---|---|---:|---:|---|
| Pendiente | Pendiente | Pendiente | Pendiente | Pendiente |

## Comprobación contra estimaciones

- Registrar las historias candidatas con sus IDs y estimaciones vigentes en h-p; no mezclar h-p con horas de calendario ni con capacidad sin confirmar las unidades.
- Comparar la suma de trabajo que el equipo humano propone comprometer con la capacidad efectiva, y revisar además límites por persona/habilidad y dependencias.
- Si las horas-persona candidatas superan la capacidad efectiva declarada, marcar la iteración como sobreasignada para decisión del equipo. Si la capacidad o las estimaciones están pendientes, el resultado es `No evaluable`, no una aprobación.
- No seleccionar historias ni asignar personas a partir de esta plantilla. Las prioridades, el alcance y cualquier compromiso requieren decisión del equipo.

## Incertidumbres y validación

| Dato o supuesto | Estado (confirmado/pendiente) | Responsable por rol | Cuándo se valida | Impacto si no se resuelve |
|---|---|---|---|---|
| Pendiente | Pendiente | Pendiente | Pendiente | Pendiente |

**Resultado de capacidad:** Pendiente de completar con datos reales confirmados. Esta plantilla no constituye un plan, compromiso de entrega ni aprobación de baseline.