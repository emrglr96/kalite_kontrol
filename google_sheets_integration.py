# Google Sheet ile entegrasyon için örnek kod
# Bu dosya GitHub repo'nuz için hazır bir doküman içerir

"""
Google Sheets için Apps Script Entegrasyonu

Google Sheets'e veri göndermek için Apps Script kullanıyorsanız, 
aşağıdaki kodu Google Sheets'te kullanabilirsiniz:

function doPost(e) {
  const data = JSON.parse(e.postData.contents);
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const sh = ss.getSheetByName('Data') || ss.insertSheet('Data');
  
  // Başlık satırını ekle (yoksa)
  if (sh.getLastRow() === 0) {
    sh.appendRow(['batchId','orderNo','serialNo','location','ts','user','param','unit','value','min','max','ok','itemOk','photos']);
  }
  
  const rows = [];
  data.items.forEach(it => {
    if (it.measures && it.measures.length) {
      it.measures.forEach(m => rows.push([data.batchId, it.orderNo, it.serialNo, it.location, it.ts, it.user, m.param, m.unit, m.value, m.min, m.max, m.ok, it.ok, (it.photos||[]).map(p=>p.name).join('|')]));
    } else {
      rows.push([data.batchId, it.orderNo, it.serialNo, it.location, it.ts, it.user, null, null, null, null, null, null, it.ok, (it.photos||[]).map(p=>p.name).join('|')]);
    }
  });
  
  if (rows.length) sh.getRange(sh.getLastRow()+1,1,rows.length,rows[0].length).setValues(rows);
  return ContentService.createTextOutput('OK').setMimeType(ContentService.MimeType.TEXT);
}
"""
