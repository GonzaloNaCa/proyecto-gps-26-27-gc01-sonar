# Disponibilidad, Capacidad del Equipo y Gobernanza de Sprints

## 1. Alcance, Marco Temporal y Fuente Oficial

Este documento define la capacidad nominal y efectiva del equipo **NightShift Software (GC01-GPS26)** para las **6 iteraciones semanales (Sprints IT-001 a IT-006)** del proyecto académico, garantizando plena coherencia con el archivo de planificación [`NightShift_Sprint_Planificacion.xlsx`](NightShift_Sprint_Planificacion.xlsx) y el proyecto en **Jira (`SCRUM / GC01-GPS26`)**.

| Campo | Parámetro Oficial |
|---|---|
| **Marco metodológico** | Scrum con iteraciones de 1 semana (inicio los miércoles) |
| **Periodo de ejecución** | 6 semanas reales (6 Sprints: IT-001 a IT-006) |
| **Releases planificadas** | 3 releases incrementales (Release 1: fin IT-002, Release 2: fin IT-004, Release 3: fin IT-006) |
| **Fuente de verdad única** | `docs/organization/NightShift_Sprint_Planificacion.xlsx` y Jira `SCRUM` |
| **Baseline de requisitos** | `requirements-v1-reviewed` (16 Historias de Usuario, 96 h-p) |

---

## 2. Capacidad Individual y de Equipo (Semanal y Global)

Cada integrante cuenta con una dedicación nominal de **20 horas semanales**. A esta dedicación se le deduce el tiempo formal destinado a las ceremonias y seguimiento de Scrum (**4.75 horas semanales**), resultando en una **capacidad efectiva de 15.25 horas semanales por persona** para trabajo directo en el Product Backlog.

| Integrante | Rol Oficial | Tarifa (€/h) | H. Nominales / sem | H. Reuniones / sem | H. Efectivas / sem | H. Efectivas (6 Sprints) | Capacidad Nominal Total |
|---|---|---:|---:|---:|---:|---:|---:|
| **Gonzalo Naranjo Carretero** | Product Owner | 35,00 € | 20,00 h | 4,75 h | 15,25 h | 91,50 h | 120,00 h |
| **Javier Montero Pajuelo** | Scrum Master | 30,00 € | 20,00 h | 4,75 h | 15,25 h | 91,50 h | 120,00 h |
| **Jorge Vaquero Sauceda** | Tech Lead | 30,00 € | 20,00 h | 4,75 h | 15,25 h | 91,50 h | 120,00 h |
| **Pablo Carrasco Vázquez** | DevOps / QA | 25,00 € | 20,00 h | 4,75 h | 15,25 h | 91,50 h | 120,00 h |
| **Jaime Quijada González** | Developer | 20,00 € | 20,00 h | 4,75 h | 15,25 h | 91,50 h | 120,00 h |
| **TOTAL EQUIPO** | **5 Integrantes** | **28,00 € (media)** | **100,00 h** | **23,75 h** | **76,25 h** | **457,50 h** | **600,00 h** |

---

## 3. Detalle de Ceremonias de Scrum y Seguimiento (4.75 h/semana)

Para responder a las buenas prácticas de Scrum y evitar reuniones sobredimensionadas, cada iteración cuenta con 4 ceremonias ágiles con duraciones acotadas, moderadores definidos y seguimiento diario continuo:

| Ceremonia / Evento Scrum | Frecuencia | Duración | Moderador / Facilitador | Participantes | Propósito y Trazabilidad en Jira |
|---|---|---:|---|---|---|
| **Sprint Planning** | 1 / Sprint (Miércoles) | 1,50 h | Javier Montero (Scrum Master) | Todo el Equipo | Definición del Sprint Goal y selección del sprint backlog (Tareas Jira `[IT-00X]`) |
| **Daily Scrum (Seguimiento diario)** | 5 / Sprint (15 min/día) | 1,25 h | Javier Montero (Scrum Master) | Equipo de Desarrollo | Sincronización diaria, seguimiento del progreso hacia el objetivo y desbloqueo de impedimentos |
| **Sprint Review & Demo** | 1 / Sprint (Martes fin) | 1,00 h | Gonzalo Naranjo (Product Owner) | Equipo + Stakeholders | Demostración y validación del incremento potencialmente entregable |
| **Sprint Retrospective** | 1 / Sprint (Martes fin) | 1,00 h | Javier Montero (Scrum Master) | Todo el Equipo | Inspección y adaptación continua de procesos, herramientas y dinámicas de equipo |
| **TOTAL SEMANAL POR PERSONA** | — | **4,75 h** | — | — | **28,50 h en 6 Sprints por integrante (142,50 h equipo)** |

---

## 4. Catálogo del Product Backlog (16 Historias · 96 h-p)

El catálogo consta de 16 historias de usuario aprobadas y sincronizadas entre las especificaciones (`specs/`), el Excel y Jira (`SCRUM-9` a `SCRUM-24`):

| ID Historia | Clave Jira | Descripción | Sprint | Estimación (h-p) | Prioridad (MoSCoW) | Predecesores | Responsable Principal |
|---|---|---|---|---:|---|---|---|
| **US-001** | SCRUM-9 | Escanear entrada con código QR | IT-001 | 8 h | Must | Ninguna | Jorge Vaquero (Tech Lead) |
| **US-002** | SCRUM-10 | Visualizar contador de aforo en tiempo real | IT-001 | 5 h | Must | US-001 | Javier Montero (Scrum Master) |
| **US-003** | SCRUM-11 | Registrar salida manual de un cliente | IT-001 | 4 h | Must | US-002 | Jaime Quijada (Developer) |
| **US-006** | SCRUM-14 | Consultar cartelera de eventos | IT-002 | 6 h | Should | Ninguna | Jorge Vaquero (Tech Lead) |  
| **US-004** | SCRUM-12 | Cerrar puertas por emergencia o aforo superado | IT-002 | 6 h | Must | US-001, US-002 | Jorge Vaquero (Tech Lead) |
| **US-007** | SCRUM-15 | Comprar entrada anticipada (Simulación) | IT-002 | 8 h | Must | US-006 | Gonzalo Naranjo (Product Owner) |
| **US-008** | SCRUM-16 | Recibir entrada por correo electrónico | IT-003 | 4 h | Should | US-007 | Pablo Carrasco (DevOps / QA) |
| **US-010** | SCRUM-18 | Generar enlace de invitación de RRPP | IT-003 | 6 h | Could | Ninguna | Javier Montero (Scrum Master) |
| **US-014** | SCRUM-22 | Visualizar mapa interactivo de mesas | IT-003 | 8 h | Could | Ninguna | Gonzalo Naranjo (Product Owner) |
| **US-005** | SCRUM-13 | Consultar historial de accesos por franja horaria | IT-004 | 5 h | Could | US-001 | Javier Montero (Scrum Master) |
| **US-012** | SCRUM-20 | Apuntarse a lista con condiciones dinámicas | IT-004 | 6 h | Could | US-010 | Jorge Vaquero (Tech Lead) |
| **US-013** | SCRUM-21 | Validar acceso por lista de invitados | IT-004 | 7 h | Could | US-001, US-012 | Pablo Carrasco (DevOps / QA) |
| **US-009** | SCRUM-17 | Consultar estado de la entrada (Validez) | IT-005 | 4 h | Should | US-007 | Gonzalo Naranjo (Product Owner) |
| **US-011** | SCRUM-19 | Consultar comisiones acumuladas | IT-005 | 5 h | Could | US-001, US-010 | Javier Montero (Scrum Master) |
| **US-015** | SCRUM-23 | Preseleccionar botellas (Simulación) | IT-005 | 6 h | Should | US-014 | Jorge Vaquero (Tech Lead) |
| **US-016** | SCRUM-24 | Pagar reserva compartida (Simulación) | IT-006 | 8 h | Must | US-014, US-015 | Jaime Quijada (Developer) |
| **TOTAL** | — | **16 Historias de Usuario** | **6 Sprints** | **96 h** | **Must 45h, Should 20h, Could 31h** | — | — |

---

## 5. Matriz de Esfuerzo Multidisciplinar (Opción B: Sin recursos ociosos)

Para evitar la descompensación de recursos y garantizar que todos los integrantes contribuyen de forma continua en cada iteración, el esfuerzo de cada historia se desglosa en subtareas especializadas (criterios de producto, diseño de arquitectura, codificación backend, pruebas y aseguramiento de calidad, y gestión de bloqueos):

### A. Carga Técnica Directa por Sprint (Horas de Desarrollo de Historias)

| Rol / Miembro | IT-001 | IT-002 | IT-003 | IT-004 | IT-005 | IT-006 | Total Técnico |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Gonzalo Naranjo (PO)** | 2,0 h | 3,5 h | 4,0 h | 3,5 h | 2,5 h | 1,5 h | **17,0 h** |
| **Javier Montero (SM)** | 2,5 h | 2,0 h | 3,0 h | 3,0 h | 2,0 h | 1,0 h | **13,5 h** |
| **Jorge Vaquero (TL)** | 3,5 h | 4,5 h | 3,5 h | 3,5 h | 4,0 h | 1,5 h | **20,5 h** |
| **Pablo Carrasco (QA)** | 3,5 h | 4,0 h | 3,5 h | 4,0 h | 3,0 h | 2,0 h | **20,0 h** |
| **Jaime Quijada (Dev)** | 5,5 h | 6,0 h | 4,0 h | 4,0 h | 3,5 h | 2,0 h | **25,0 h** |
| **TOTAL TÉCNICO SPRINT** | **17,0 h** | **20,0 h** | **18,0 h** | **18,0 h** | **15,0 h** | **8,0 h** | **96,0 h** |

### B. Carga Total Semanal por Miembro (Carga Técnica + 4.75 h Reuniones Scrum)

| Rol / Miembro | IT-001 | IT-002 | IT-003 | IT-004 | IT-005 | IT-006 | Total Proyecto (h) | Capacidad Máx (h) | % Ocupación |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Gonzalo Naranjo (PO)** | 6,75 h | 8,25 h | 8,75 h | 8,25 h | 7,25 h | 6,25 h | 45,50 h | 91,50 h | **49,7%** |
| **Javier Montero (SM)** | 7,25 h | 6,75 h | 7,75 h | 7,75 h | 6,75 h | 5,75 h | 42,00 h | 91,50 h | **45,9%** |
| **Jorge Vaquero (TL)** | 8,25 h | 9,25 h | 8,25 h | 8,25 h | 8,75 h | 6,25 h | 49,00 h | 91,50 h | **53,6%** |
| **Pablo Carrasco (QA)** | 8,25 h | 8,75 h | 8,25 h | 8,75 h | 7,75 h | 6,75 h | 48,50 h | 91,50 h | **53,0%** |
| **Jaime Quijada (Dev)** | 10,25 h | 10,75 h | 8,75 h | 8,75 h | 8,25 h | 6,75 h | 53,50 h | 91,50 h | **58,5%** |
| **MEDIA SEMANAL EQUIPO** | **8,15 h** | **8,75 h** | **8,35 h** | **8,35 h** | **7,75 h** | **6,35 h** | **238,50 h** | **457,50 h** | **52,1%** |

> **Conclusión de viabilidad:** Ningún miembro tiene 0 horas en ningún sprint. La ocupación oscila de forma equilibrada entre el **46% y el 58%**, dejando un margen de reserva (~45-50%) para resolución de incidencias, integración técnica continua, pruebas de regresión y contingencias.

---

## 6. Liquidación Económica y Presupuesto Oficial

| Concepto de Coste | Horas Totales | Base de Cálculo | Importe Total (€) |
|---|---:|---|---:|
| **Coste Directo de Desarrollo** | 96,00 h | Suma de horas técnicas de cada rol × su tarifa horaria | **2.645,00 €** |
| **Coste de Ceremonias y Gobierno Scrum** | 142,50 h | 28,50 h de reuniones por rol en 6 Sprints × tarifas individuales | **3.990,00 €** |
| **COSTE TOTAL LÍNEA BASE** | **238,50 h** | **Desarrollo técnico + Gobierno ágil de la metodología Scrum** | **6.635,00 €** |
