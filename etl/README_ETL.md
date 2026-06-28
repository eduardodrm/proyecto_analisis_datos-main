# ETL — Sprint 1 (esqueleto)

Este documento describe la intención del pipeline ETL end-to-end para E3 (segmentación no supervisada con KMeans).

## Fuentes (mínimo 3)
1. `data/usuarios_streaming.csv` (CSV)
2. `data/perfil_usuarios.csv` (carga hacia Postgres en etapas posteriores)
3. **API REST local** (3er origen para cumplir el requisito del enunciado)

## Objetivo del dataset consolidado
- Persistir un dataset final limpio y validado en `/data/` listo para la preparación de features.

## Arquitectura del módulo
- `etl/pipeline.py`: orquestación y manejo de errores
- `etl/extractors.py`: extractores por fuente
- `etl/transform.py`: transformaciones robustas
- `etl/schemas.py`: validación de esquema
- `etl/loader.py`: persistencia
- `etl/config.py`: variables de entorno

> Nota: en Sprint 1 se deja el esqueleto listo; la transformación/validación completa se completará en sprints siguientes.

