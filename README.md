 # E3 — Segmentación no supervisada con KMeans (Streaming)

> **Regla de trabajo colaborativo:** el README se actualiza **en tiempo real** reflejando únicamente lo completado hasta el momento de cada commit.

---

## Objetivo
Construir un pipeline end-to-end para **segmentar usuarios** usando técnicas de **aprendizaje no supervisado** con **KMeans** y posteriormente exponer resultados mediante **dashboard interactivo** y **API REST**.

---

## Fuentes de datos (Sprint 1)
El proyecto integrará al menos 3 fuentes:

1. **CSV (consumo)**: `data/usuarios_streaming.csv`
2. **CSV (perfil)**: `data/perfil_usuarios.csv` (se cargará en Postgres en sprints siguientes)
3. **API REST local (3er origen)**: se definirá/consumirá en ETL como fuente adicional para cumplir el requisito de “API REST” sin depender de servicios externos.

---

## Arquitectura (ETL → Dataset → Modelo → Dashboard) (Sprint 1)

El flujo conceptual es:

```mermaid
flowchart LR
  A[usuarios_streaming.csv
(Extracción CSV)] --> B[ETL: limpieza + validación de esquema]
  C[perfil_usuarios.csv
(Carga Postgres)] --> B
  D[API REST local
(Extracción HTTP)] --> B

  B --> E[Dataset consolidado
/data/ (persistencia)]
  E --> F[KMeans (solo KMeans)]
  F --> G[Resultados: labels + métricas]
  G --> H[Dashboard interactivo
Streamlit/Dash]
  G --> I[API REST de consulta]
```

---

## Estado del proyecto (por sprints)

### Sprint 1 — Base técnica y arquitectura ETL ✅
- Diagrama de arquitectura creado.
- README estructurado para reflejar Sprint 1.
- 3er origen definido como **API REST local** para ETL.

**En progreso (Sprint 1):**
- Implementación completa del ETL (extracción CSV, carga en Postgres, transformaciones y persistencia final en `/data/`).

