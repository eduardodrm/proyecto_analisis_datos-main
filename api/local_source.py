"""API REST local (3er origen) para el pipeline ETL.

Objetivo (E3): contar con un origen vía REST **sin depender de servicios externos**.

En sprints posteriores, el ETL consumirá este endpoint para incorporar una tercera fuente
al dataset consolidado.

Este archivo define un pequeño app Flask compatible con ejecución local.
"""

from __future__ import annotations

from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/v1/source/extra_user_metrics")
def extra_user_metrics():
    """Devuelve métricas adicionales por usuario.

    Nota: los datos son de ejemplo / placeholder.
    En Sprint 2/3 se reemplazarán por extracción real según el dataset acordado.
    """
    # Estructura pensada para integrarse con usuarios streaming/perfiles.
    return jsonify(
        [
            {
                "user_id": 1,
                "extra_metric_a": 10.0,
                "extra_metric_b": 0.25,
            },
            {
                "user_id": 2,
                "extra_metric_a": 25.0,
                "extra_metric_b": 0.10,
            },
            {
                "user_id": 3,
                "extra_metric_a": 5.0,
                "extra_metric_b": 0.40,
            },
        ]
    )


def main() -> None:
    # Puerto configurable con variables de entorno se agregará en Sprint 9.
    app.run(host="0.0.0.0", port=8000, debug=False)



if __name__ == "__main__":
    main()

