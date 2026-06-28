# Contrato — API REST local (3er origen) para ETL (Sprint 1)

## Base
- Endpoint: `GET /v1/source/extra_user_metrics`
- Propósito: servir un origen adicional vía API REST **local** para cumplir el requisito del enunciado.

## Respuesta (200)
`application/json`

```json
[
  {
    "user_id": 1,
    "extra_metric_a": 10.0,
    "extra_metric_b": 0.25
  }
]
```

### Campos
- `user_id` (int): id del usuario.
- `extra_metric_a` (number): métrica adicional A (placeholder en Sprint 1).
- `extra_metric_b` (number): métrica adicional B (placeholder en Sprint 1).

## Notas
- En Sprint 2/3 se reemplazará este placeholder por extracción alineada al dataset del proyecto.
- El ETL deberá soportar fallos de red y validación de esquema del payload.

