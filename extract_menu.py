"""
Extrae la minuta de diciembre del casino C&CH CENTRAL desde el Excel
"Minuta Diciembre Zona Centro V, RM y VI - Formato Express SBA y Mayorista.xlsx"
y la deja en menu_data.json, un dia por dia, lista para que el HTML la consuma.

Estructura de la hoja (fila -> contenido), confirmada a mano:
  DESAYUNO/ONCE
    1  dias de la semana
    2  LOCAL + fechas
    3-4  sandwich (2 opciones)
    5  fruta
    6-7  lacteo (2 opciones)
    8-10 porcion liquida (cafe / te / leche en polvo)
  ALMUERZO
    12 dias de semana / dia especial
    13 LOCAL + fechas
    14 sopa o crema
    15-17 salad bar (base + 2 toppings)
    18-19 plato de fondo (2 opciones)
    20 hipocalorico
    21 energetico
    22-26 postres (hasta 5 opciones)
    29 bebestible celebraciones (solo dias especiales)
  CENA
    31 dias de semana / dia especial
    32 LOCAL + fechas
    33 sopa o crema
    34-35 salad bar (base + 1 topping)
    36-37 plato de fondo (2 opciones)
    38-39 postres (2 opciones)
    40 bebestible celebraciones (solo dias especiales)
"""
import json
from pathlib import Path

import openpyxl

EXCEL_PATH = r"c:\Users\a0h0r4y\Downloads\Minuta Diciembre Zona Centro V, RM y VI - Formato Express SBA y Mayorista.xlsx"
SHEET_NAME = "C&CH C."
OUTPUT_PATH = Path(__file__).parent / "menu_data.json"

FIRST_DAY_COL = 2  # columna B = primer dia del mes
LAST_DAY_COL = 32  # columna AF = 31 de diciembre


def clean(value):
    if value is None:
        return None
    text = str(value).strip().strip('"')
    if text in ("", "-"):
        return None
    return text


def col_list(ws, rows, col):
    """Junta los valores no vacios de varias filas para una misma columna."""
    values = [clean(ws.cell(row=r, column=col).value) for r in rows]
    return [v for v in values if v]


def extract():
    wb = openpyxl.load_workbook(EXCEL_PATH, data_only=True)
    ws = wb[SHEET_NAME]

    dias = []
    for col in range(FIRST_DAY_COL, LAST_DAY_COL + 1):
        fecha_raw = ws.cell(row=2, column=col).value
        if fecha_raw is None:
            continue
        fecha = fecha_raw.strftime("%Y-%m-%d")
        dia_semana = clean(ws.cell(row=1, column=col).value)
        especial_almuerzo = clean(ws.cell(row=12, column=col).value)
        especial_cena = clean(ws.cell(row=31, column=col).value)
        # Si el "dia de semana" en realidad es una etiqueta especial (viene entre comillas
        # en el excel original) la guardamos como tag en vez de dia de semana.
        especial = especial_almuerzo if especial_almuerzo and especial_almuerzo not in (
            "Lunes", "Martes", "Miercoles", "Miércoles", "Jueves", "Viernes", "Sabado", "Sábado", "Domingo",
        ) else None
        if not especial and especial_cena and especial_cena not in (
            "Lunes", "Martes", "Miercoles", "Miércoles", "Jueves", "Viernes", "Sabado", "Sábado", "Domingo",
        ):
            especial = especial_cena

        dia = {
            "fecha": fecha,
            "dia_semana": dia_semana,
            "especial": especial,
            "desayuno": {
                "sandwich": col_list(ws, [3, 4], col),
                "fruta": clean(ws.cell(row=5, column=col).value),
                "lacteo": col_list(ws, [6, 7], col),
                "porcion_liquida": col_list(ws, [8, 9, 10], col),
            },
            "almuerzo": {
                "sopa_crema": clean(ws.cell(row=14, column=col).value),
                "salad_bar": col_list(ws, [15, 16, 17], col),
                "plato_fondo": col_list(ws, [18, 19], col),
                "hipocalorico": clean(ws.cell(row=20, column=col).value),
                "energetico": clean(ws.cell(row=21, column=col).value),
                "postres": col_list(ws, [22, 23, 24, 25, 26], col),
                "bebestible": clean(ws.cell(row=29, column=col).value),
            },
            "cena": {
                "sopa_crema": clean(ws.cell(row=33, column=col).value),
                "salad_bar": col_list(ws, [34, 35], col),
                "plato_fondo": col_list(ws, [36, 37], col),
                "postres": col_list(ws, [38, 39], col),
                "bebestible": clean(ws.cell(row=40, column=col).value),
            },
        }
        dias.append(dia)

    data = {
        "local": "C&CH CENTRAL",
        "mes": "Diciembre 2026",
        "generado": "Minuta Diciembre Zona Centro V, RM y VI",
        "dias": dias,
    }

    OUTPUT_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"OK: {len(dias)} dias extraidos -> {OUTPUT_PATH}")


if __name__ == "__main__":
    extract()
