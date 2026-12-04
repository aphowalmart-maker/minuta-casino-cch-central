"""Convierte qr_minuta.png a base64 e inyecta en afiche_template.html -> afiche_qr.html,
listo para imprimir (100% autocontenido, un solo archivo)."""
import base64
from pathlib import Path

BASE = Path(__file__).parent
png_bytes = (BASE / "qr_minuta.png").read_bytes()
b64 = base64.b64encode(png_bytes).decode("ascii")

template = (BASE / "afiche_template.html").read_text(encoding="utf-8")
html = template.replace("__QR_BASE64__", b64)
(BASE / "afiche_qr.html").write_text(html, encoding="utf-8")
print("OK -> afiche_qr.html")
