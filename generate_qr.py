"""Genera el QR de la minuta del casino en alta resolucion (apto para imprimir)."""
import qrcode

URL = "https://puppy.walmart.com/sharing/a0h0r4y/minuta-casino-cch-central"

qr = qrcode.QRCode(
    version=None,
    error_correction=qrcode.constants.ERROR_CORRECT_M,
    box_size=20,
    border=4,
)
qr.add_data(URL)
qr.make(fit=True)

img = qr.make_image(fill_color="#0071ce", back_color="white")
img.save("qr_minuta.png")
print(f"OK -> qr_minuta.png ({img.size[0]}x{img.size[1]}px) apuntando a {URL}")
