// Apps Script "motor" para el Checklist de Cumplimiento de la Minuta.
// Guarda y lee ticks desde la primera pestana de esta misma planilla.
// Columnas esperadas en la fila 1: fecha | tiempo | categoria | item | checked | checked_at | local

function getSheet_() {
  return SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
}

function doGet(e) {
  var fecha = e.parameter.fecha;
  var local = e.parameter.local;
  var sheet = getSheet_();
  var data = sheet.getDataRange().getValues();
  var result = [];

  for (var i = 1; i < data.length; i++) {
    if (String(data[i][0]) === fecha && String(data[i][6]) === local) {
      result.push({
        tiempo: data[i][1],
        categoria: data[i][2],
        item: data[i][3],
        checked: data[i][4] === true || data[i][4] === 'TRUE',
      });
    }
  }

  return ContentService
    .createTextOutput(JSON.stringify(result))
    .setMimeType(ContentService.MimeType.JSON);
}

function doPost(e) {
  var body = JSON.parse(e.postData.contents);
  var sheet = getSheet_();
  var data = sheet.getDataRange().getValues();
  var rowIndex = -1;

  for (var i = 1; i < data.length; i++) {
    if (
      String(data[i][0]) === body.fecha &&
      String(data[i][1]) === body.tiempo &&
      String(data[i][2]) === body.categoria &&
      String(data[i][3]) === body.item &&
      String(data[i][6]) === body.local
    ) {
      rowIndex = i + 1; // +1 porque getRange es 1-indexado
      break;
    }
  }

  var ahora = new Date().toISOString();

  if (rowIndex > 0) {
    sheet.getRange(rowIndex, 5).setValue(body.checked);
    sheet.getRange(rowIndex, 6).setValue(ahora);
  } else {
    sheet.appendRow([body.fecha, body.tiempo, body.categoria, body.item, body.checked, ahora, body.local]);
  }

  return ContentService
    .createTextOutput(JSON.stringify({ ok: true }))
    .setMimeType(ContentService.MimeType.JSON);
}
