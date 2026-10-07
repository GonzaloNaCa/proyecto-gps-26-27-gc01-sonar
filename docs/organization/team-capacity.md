# Capacidad del Equipo (Team Capacity)

Para realizar la planificación del proyecto "Velvet Nights", se ha calculado la capacidad de trabajo por iteración (Sprint de 1 semana) del equipo de desarrollo, compuesto por 5 integrantes.

## 1. Capacidad Nominal
Se ha establecido una dedicación teórica de **10 horas semanales por integrante**.
* **Capacidad Nominal Total:** 5 integrantes × 10 horas = **50 horas-persona (h-p) por iteración.**

## 2. Capacidad Efectiva y Deducciones
El equipo no puede programar el 100% de su tiempo nominal. Siguiendo las directrices del proyecto, se ha calculado la **capacidad efectiva** restando a cada rol el tiempo dedicado a reuniones (Planning, Daily, Review, Retro), labores de coordinación técnica y un margen para imprevistos diarios.

| Rol | Capacidad Nominal | % Deducción | Horas Efectivas | Justificación de la deducción |
| :--- | :--- | :--- | :--- | :--- |
| **Scrum Master** | 10 h-p | -40% | **6 h-p** | Alta carga de coordinación. Consume tiempo facilitando las ceremonias Scrum y resolviendo bloqueos o imprevistos diarios del equipo. |
| **Product Owner** | 10 h-p | -35% | **6.5 h-p** | Carga media-alta en gestión. Dedica tiempo a refinar el backlog, detallar las Historias de Usuario, validar los Criterios de Aceptación y resolver dudas de negocio. |
| **Tech Lead** | 10 h-p | -30% | **7 h-p** | Carga técnica indirecta. Invierte horas en revisar código (Pull Requests), gestionar la arquitectura base y desatascar técnicamente al resto de desarrolladores. |
| **DevOps / QA** | 10 h-p | -20% | **8 h-p** | Carga de infraestructura y calidad. Dedica tiempo a mantener los entornos de prueba, configurar el repositorio y verificar que las tareas cumplen el Definition of Done (DoD). |
| **Developer** | 10 h-p | -15% | **8.5 h-p** | Máxima dedicación a tareas de desarrollo. Su única deducción corresponde a la asistencia a las reuniones conjuntas de Scrum y un pequeño margen para imprevistos. |

## 3. Resumen de Capacidad
* **Capacidad Efectiva Total del Equipo:** 6 + 6.5 + 7 + 8 + 8.5 = **36 horas-persona (h-p) por iteración.**

> **Nota para la planificación:** La suma de las estimaciones (Estimate) de las Historias de Usuario asignadas a un único Sprint nunca podrá superar este límite de 36 h-p.
