// Laltain Kahaniyan - YouTube sign-in helper (Google Apps Script web app, no Google Cloud project needed)
// GitHub does the upload; this script only lends GitHub a short-lived (1 hour) YouTube token for the
// Laltain Kahaniyan channel. It refuses to work for any other channel.
// Setup (signed in as the channel's Google account):
//  1. Project Settings -> tick "Show appsscript.json" -> paste appsscript.json from this folder.
//  2. Services (+) -> YouTube Data API v3 -> Add.
//  3. Run makeKey once (Allow access when Google asks). It makes a private random key inside this script.
//  4. Deploy -> New deployment -> Web app -> Execute as: Me, Who has access: Anyone -> Deploy.
//  5. Put the web app URL in WEBAPP_URL below, then run showHookUrl. Copy the line it logs into the GitHub secret LALTAIN_HOOK.
// The key never leaves this script except in that one line you copy yourself.

const CHANNEL_MATCH = 'laltain';
// Web app address from Deploy -> Manage deployments (not secret; the key is). getService().getUrl() gives the
// test (/dev) address of the editor copy, which GitHub cannot reach, so it is written here.
const WEBAPP_URL = 'https://script.google.com/macros/s/AKfycbzNRLSoD9xqz5l1k4Mo5TX9XLJ3Yd4WS2GY8yxNdKKFrdx0AgM_zQYyX-zW1MYzWJZHUQ/exec';

function key_() {
  return PropertiesService.getScriptProperties().getProperty('HOOK_KEY') || '';
}

function makeKey() {
  const p = PropertiesService.getScriptProperties();
  if (!p.getProperty('HOOK_KEY')) {
    p.setProperty('HOOK_KEY', Utilities.getUuid().replace(/-/g, '') + Utilities.getUuid().replace(/-/g, ''));
  }
  testConnection();
  Logger.log('Key ready. Now deploy as a web app, then run showHookUrl.');
}

function showHookUrl() {
  const url = WEBAPP_URL;  // the deployed web app address (Deploy -> Manage deployments -> Web app URL)
  if (!url) { Logger.log('Deploy the web app first (Deploy -> New deployment -> Web app).'); return; }
  Logger.log(url + '?k=' + key_());
}

function doPost(e) {
  try {
    const k = key_();
    if (!k || !e.parameter || e.parameter.k !== k) return out({ok: false, error: 'wrong key'});
    const req = JSON.parse(e.postData.contents || '{}');
    const ch = YouTube.Channels.list('snippet', {mine: true});
    const name = (ch.items && ch.items.length) ? ch.items[0].snippet.title : '';
    if (name.toLowerCase().indexOf(CHANNEL_MATCH) < 0) {
      return out({ok: false, error: 'This script is connected to "' + name + '", not Laltain Kahaniyan. Nothing done.'});
    }
    if (req.action === 'whoami') return out({ok: true, channel: name});
    if (req.action === 'token') return out({ok: true, channel: name, token: ScriptApp.getOAuthToken()});
    return out({ok: false, error: 'unknown action'});
  } catch (err) {
    return out({ok: false, error: String(err)});
  }
}

function out(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}

function testConnection() {
  const ch = YouTube.Channels.list('snippet', {mine: true});
  Logger.log('Connected to: ' + ch.items[0].snippet.title);
}
