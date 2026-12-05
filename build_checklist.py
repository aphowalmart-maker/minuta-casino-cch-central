"""Inyecta menu_data.json, locales.json y la URL del Google Apps Script
dentro de checklist_template.html para producir checklist.html, el
checklist de cumplimiento por local (sincroniza ticks via Google Sheets
cuando la URL este configurada; mientras tanto usa localStorage por
dispositivo).
"""
from pathlib import Path

BASE = Path(__file__).parent

# Reemplaza esto con la URL que entrega Google al hacer "Implementar >
# Nueva implementacion > Aplicacion web" en el Apps Script (termina en /exec).
APPS_SCRIPT_URL = ""

template = (BASE / "checklist_template.html").read_text(encoding="utf-8")
menu_data = (BASE / "menu_data.json").read_text(encoding="utf-8")
locales_data = (BASE / "locales.json").read_text(encoding="utf-8")

html = template.replace("__MENU_DATA_JSON__", menu_data)
html = html.replace("__LOCALES_JSON__", locales_data)
html = html.replace("__APPS_SCRIPT_URL__", APPS_SCRIPT_URL)

(BASE / "checklist.html").write_text(html, encoding="utf-8")
status = "conectado a Google Sheets" if APPS_SCRIPT_URL else "SIN conectar (modo solo local, falta la URL)"
print(f"OK -> checklist.html ({status})")
