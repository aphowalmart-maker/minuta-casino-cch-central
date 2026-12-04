"""Inyecta menu_data.json dentro de minuta_template.html para producir minuta.html
(copia de referencia) e index.html (la que sirve GitHub Pages / Puppy Pages),
ambos 100% autocontenidos, sin fetch."""
import json
from pathlib import Path

BASE = Path(__file__).parent
template = (BASE / "minuta_template.html").read_text(encoding="utf-8")
data = (BASE / "menu_data.json").read_text(encoding="utf-8")

html = template.replace("__MENU_DATA_JSON__", data)
(BASE / "minuta.html").write_text(html, encoding="utf-8")
(BASE / "index.html").write_text(html, encoding="utf-8")
print("OK -> minuta.html + index.html")
