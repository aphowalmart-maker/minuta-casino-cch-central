"""Genera locales.json: el listado de locales de Mercado 12 y Mercado 14
que usan el checklist de cumplimiento de la minuta.

Fuente: actionGroups_preview_06oct.json (snapshot del dashboard de retros)
mas ajustes manuales confirmados con el usuario (ver lista ABAJO).
"""
import json
from pathlib import Path

SOURCE = Path(r"C:\Users\a0h0r4y\Documents\puppy_workspace\actionGroups_preview_06oct.json")
OUTPUT = Path(__file__).parent / "locales.json"

# Ajustes manuales confirmados con el usuario, que no estaban (o estaban
# mal) en el snapshot de origen. Agregar aca si aparecen mas correcciones.
AJUSTES_MANUALES = [
    {"codigo": "N803", "mercado": "M14", "mercado_label": "Express RM Centro Sur Poniente"},
]


def main():
    with open(SOURCE, encoding="utf-8") as f:
        data = json.load(f)

    vistos = {}
    for d in data:
        codigo = d["local"]
        vistos[codigo] = {
            "codigo": codigo,
            "mercado": d["mercado_code"],
            "mercado_label": d["mercado_label"],
        }

    for ajuste in AJUSTES_MANUALES:
        vistos[ajuste["codigo"]] = ajuste

    locales = sorted(vistos.values(), key=lambda x: (x["mercado"], x["codigo"]))

    OUTPUT.write_text(json.dumps(locales, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"OK -> locales.json ({len(locales)} locales)")


if __name__ == "__main__":
    main()
