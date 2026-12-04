# QR Minuta Casino - C&CH CENTRAL

Genera una pagina web con la minuta diaria del casino (desayuno, almuerzo y cena)
a partir del Excel mensual, y un codigo QR + afiche imprimible que apunta a ella.

## Flujo

1. `extract_menu.py` -> lee el Excel origen y genera `menu_data.json`
   (un dia por fila, con desayuno/almuerzo/cena desglosados).
2. `build_html.py` -> inyecta `menu_data.json` en `minuta_template.html`
   y genera `minuta.html` (pagina autocontenida, sin backend).
3. `minuta.html` se publica en Puppy Pages (via el agente `share-puppy`).
4. `generate_qr.py` -> genera `qr_minuta.png` apuntando a la URL publicada.
5. `build_afiche.py` -> inyecta el QR en `afiche_template.html` y genera
   `afiche_qr.html`, listo para imprimir en A4 y pegar en el casino.

## Pagina publicada

https://puppy.walmart.com/sharing/a0h0r4y/minuta-casino-cch-central

La pagina detecta automaticamente el dia de hoy (hora local del celular) y
muestra el menu correspondiente, con pestanas para Desayuno/Once, Almuerzo
y Cena, y flechas para navegar a otros dias del mes.

## Actualizar el mes siguiente

Reemplaza el Excel origen en `extract_menu.py` (variable `EXCEL_PATH`) y
corre de nuevo los pasos 1, 2 y 4 (re-publicar en Puppy Pages con el mismo
link para que el QR impreso siga sirviendo).
