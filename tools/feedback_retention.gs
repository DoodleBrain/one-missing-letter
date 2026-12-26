/* Deletes feedback older than one year. Google Apps Script; install once, from the response sheet:
   Extensions > Apps Script, paste this file, choose "install", press Run and allow access.
   It deletes for good, both the form response and the sheet row. No addresses or ids needed here. */
const MAX_AGE_DAYS = 358; // weekly run, so nothing gets older than 365 days

function install() {
  ScriptApp.getProjectTriggers().forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('purge').timeBased().everyWeeks(1).onWeekDay(ScriptApp.WeekDay.MONDAY).atHour(10).create();
  purge();
}

function purge() {
  const cutoff = new Date(Date.now() - MAX_AGE_DAYS * 864e5);
  const book = SpreadsheetApp.getActive();
  const sheet = book.getSheets().find(s => s.getFormUrl());
  if (!sheet) throw new Error('No sheet linked to a form');
  const form = FormApp.openByUrl(sheet.getFormUrl());
  form.getResponses().filter(r => r.getTimestamp() < cutoff).forEach(r => form.deleteResponse(r.getId()));
  const times = sheet.getRange(1, 1, sheet.getLastRow(), 1).getValues();
  for (let i = times.length - 1; i > 0; i--) {
    if (times[i][0] instanceof Date && times[i][0] < cutoff) sheet.deleteRow(i + 1);
  }
}
