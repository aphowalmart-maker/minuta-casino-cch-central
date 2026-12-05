"""Inyecta locales.json dentro de selector_locales_template.html para
producir selector_locales.html, la pagina donde cada local busca su
propio link al checklist (checklist.html?local=XXXX)."""
from pathlib import Path

BASE = Path(__file__).parent

template = (BASE / "selector_locales_template.html").read_text(encoding="utf-8")
locales_data = (BASE / "locales.json").read_text(encoding="utf-8")

html = template.replace("__LOCALES_JSON__", locales_data)

(BASE / "selector_locales.html").write_text(html, encoding="utf-8")
print("OK -> selector_locales.html")
