# Diagrama de arquitectura — ETL → Dataset → Modelo → Dashboard

## Flujo conceptual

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

## Consideraciones de ingeniería (Sprint 1)
- Validación de esquema: asegurar columnas esperadas, tipos numéricos y consistencia de rangos.
- Manejo avanzado de errores: logging estructurado y trazabilidad por etapa del pipeline.
- Reproducibilidad: la API REST local evita dependencias externas.

