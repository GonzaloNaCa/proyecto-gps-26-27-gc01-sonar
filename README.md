# proyecto-gps-26-27-gc01

Proyecto académico de NightShift Software para diseñar y construir una plataforma web demostrable de venta simulada de entradas, atribución de RRPP y control de aforo para Grupo Velvet Nights S.L. Solo se usarán datos sintéticos; no se integran pagos reales.
 
## Equipo y organización

El equipo y los roles declarados se documentan en [docs/organization/team-charter.md](docs/organization/team-charter.md). La capacidad de Sprint 1 está registrada en [docs/organization/capacity.md](docs/organization/capacity.md); los datos no confirmados están marcados como pendientes.

## Estructura

- `.specify/memory/constitution.md`: principios y gobernanza del proyecto.
- `specs/product/`: misión y objetivos/alcance.
- `specs/EP-00X-*/spec.md`: épicas e historias de usuario.
- `specs/definition-of-ready.md` y `specs/definition-of-done.md`: criterios compartidos de calidad.
- `docs/organization/`: constitución del equipo, decisiones y capacidad.
- `.github/agents/`: revisores de requisitos y planificación.

## Wiki y decisiones

La [Wiki del repositorio](https://github.com/UniExtremadura/proyecto-gps-26-27-gc01/wiki) es el destino previsto para las decisiones del equipo. El [registro local de decisiones](docs/organization/decisions.md) y el [log de trazabilidad de IA](docs/project/ai-traceability.md) sirven de respaldo documental; no implican que exista o se haya sincronizado contenido en la Wiki.

## Instalación, Ejecución y Pruebas

El núcleo de la aplicación está desarrollado en Python 3 (sin dependencias externas obligatorias para la ejecución de pruebas unitarias y de dominio).

### 1. Requisitos
- Python 3.10 o superior.
- Git configurado con GitFlow.

### 2. Ejecución de la Suite de Pruebas Automatizadas
Para ejecutar todas las pruebas unitarias y de integración de los requisitos:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

### 3. Estructura de Código Fuente
- `src/nightshift/aforo/`: Dominio y servicios de control de aforo en tiempo real (US-002: SCRUM-10) e historial de accesos por franjas horarias (US-005: SCRUM-13).
- `src/nightshift/rrpp/`: Dominio y servicios de gestión de relaciones públicas, generación de enlaces únicos de invitación (US-010: SCRUM-18) y cálculo de comisiones acumuladas (US-011: SCRUM-19).
- `tests/`: Batería de pruebas automatizadas según los Criterios de Aceptación (AC) de cada Historia de Usuario.
- `.github/workflows/ci.yml`: Pipeline de Integración Continua (CI) en GitHub Actions para ejecución automática en ramas `develop`, `main` y `feature/**`.

### 4. Flujo de Trabajo GitFlow y Enlace con JIRA
- **Rama principal:** `main` (código en producción / releases estables).
- **Rama de desarrollo:** `develop` (integración continua de funcionalidades).
- **Ramas de funcionalidad:** `feature/SCRUM-<ID>-<nombre-historia>`.
- **Smart Commits:** Todos los commits incluyen la clave de Jira correspondiente y opcionalmente el tiempo invertido y comentarios:
  `SCRUM-X #comment <descripcion> #time <horas>h`
