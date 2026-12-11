# Personal Fragrance Advisor

Asesor personal de perfumería: recomendación diaria explicada, análisis de colección y asesor de compras, apoyados en una ontología, un motor de recomendación determinista e IA generativa.

El proyecto sigue **Spec-Driven Development**: las especificaciones aprobadas en este repositorio son la fuente de verdad.

## Documentos

| Documento | Estado |
|---|---|
| [docs/vision.md](docs/vision.md) | Aprobado v1.2 |
| [docs/constitution.md](docs/constitution.md) | Aprobado v1.0 |
| [docs/mvp.md](docs/mvp.md) | Aprobado v1.1 |
| [docs/ontology/competency-questions.md](docs/ontology/competency-questions.md) | Aprobado v1.1 |
| [docs/risks-and-decisions.md](docs/risks-and-decisions.md) | Aprobado v1.2 |
| [docs/roadmap.md](docs/roadmap.md) | Aprobado v1.1 |
| [docs/specs/foundations/](docs/specs/foundations/) | I0 Fundaciones: spec v1.1, acceptance v1.2, plan y tasks v1.0 aprobados |
| [docs/adr/](docs/adr/) | ADR-0001 a ADR-0006 aprobados |
| [docs/architecture.md](docs/architecture.md) | Aprobado v1.0 |
| [docs/security.md](docs/security.md) | Aprobado v1.0 |
| [docs/threat-model.md](docs/threat-model.md) | Aprobado v1.0 |
| [docs/glossary.md](docs/glossary.md) | Aprobado v1.0 |
| [docs/project-status.md](docs/project-status.md) | Estado vigente del proyecto |

El estado actual y el siguiente paso están en [docs/project-status.md](docs/project-status.md).

## Código

| Directorio | Contenido |
|---|---|
| [backend/](backend/) | API FastAPI (Python 3.13, `uv`) que también sirve la PWA |
| [frontend/](frontend/) | PWA Svelte 5 + Vite + TypeScript |
| `Dockerfile`, `compose.yaml` | Imagen única y ambiente local (`docker compose up --build`) |
| [.github/workflows/](.github/workflows/) | CI en cada PR |

## Convenciones

- Documentación en español; código y nombres técnicos en inglés.
- Ningún secreto se almacena en este repositorio.
