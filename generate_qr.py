"""Genera el QR de la minuta del casino en alta resolucion (apto para imprimir)."""
import qrcode

URL = "https://aphowalmart-maker.github.io/minuta-casino-cch-central/"

qr = qrcode.QRCode(
    version=None,
    # Nivel H: tolera ~30% de dano/suciedad antes de dejar de escanear.
    # Vale la pena el QR un poco mas denso a cambio de resistencia real
    # (cartel pegado cerca de comida: grasa, dedos, sol que lo decolora).
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=20,
    border=4,
)
qr.add_data(URL)
qr.make(fit=True)

# Negro puro sobre blanco: maximo contraste = mejor tasa de lectura con
# cualquier camara. El color de marca va en el marco del afiche, no en
# los modulos del QR.
img = qr.make_image(fill_color="black", back_color="white")
img.save("qr_minuta.png")
print(f"OK -> qr_minuta.png ({img.size[0]}x{img.size[1]}px) apuntando a {URL}")
