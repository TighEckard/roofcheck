/* Lead delivery check: fills in and sends the real forms on a phone-size screen, with every outside request faked, so nothing
   leaves this machine. The fake database applies the real rules of the signups table (TighEckard/ai-course *.sql) and refuses
   bad rows, and the fake FormSubmit answers like the real one (HTTP 200 with success "true" or "false").
   Run after any change to assets/site.js, assets/ask.js, the tools or the form markup, once the site is built:
     PREVIEW=0 python3 tools/build.py && node tools/check_leads.js
   It proves the code, not the live inbox: only a labeled test lead seen in the database and the Gmail does that. */
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const ROOT = path.join(__dirname, '..');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml' };
const server = http.createServer((q, r) => {
  let p = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]));
  if (p.endsWith('/')) p += 'index.html';
  fs.readFile(p, (e, b) => { r.writeHead(e ? 404 : 200, { 'Content-Type': TYPES[path.extname(p)] || 'application/octet-stream' }); r.end(e ? '' : b); });
});
const UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1';
const len = s => [...s].length;
const LONE = /[\ud800-\udbff](?![\udc00-\udfff])/;
/* Why the signups table or the dashboard would drop this row ('' = kept). */
function refuse(b) {
  if (!(len(b.name) >= 1 && len(b.name) <= 100)) return 'name length ' + len(b.name);
  if (!(len(b.email) >= 5 && len(b.email) <= 200)) return 'email length ' + len(b.email);
  if (!(len(b.slot) < 60) || b.slot !== 'roofing') return 'slot ' + b.slot;
  if (!(len(b.source) < 80)) return 'source length ' + len(b.source);
  if (LONE.test(b.name + b.source + b.email)) return 'broken emoji';
  return '';
}
const OKMAIL = { status: 200, contentType: 'text/html', body: '{"success":"true","message":"The form was submitted successfully."}' };
const INACTIVE = { status: 200, contentType: 'text/html', body: '{"success":"false","message":"This form needs Activation."}' };
const storms = fs.readdirSync(path.join(ROOT, 'storms')).filter(x => fs.existsSync(path.join(ROOT, 'storms', x, 'index.html')));
const LONG = '/storms/' + storms.sort((a, b) => b.length - a.length)[0] + '/';
const NOTE = 'latest leak, Greatest worry is the ceiling \u{1F62D}\u{1F62D}';
const both = { mail: OKMAIL }, out = { thanks: true };
/* set: flags the tools put on the form once a visitor has used them (_bc in tools2.js, _sc in solarcheck.js) */
const T = [
  ['home', '/', {}, both, out],
  ['city page', '/roofers/cherry-hill-nj/', {}, both, out],
  ['city page + solar', '/roofers/cherry-hill-nj/', { solar: 1 }, both, { ...out, tag: '|solar=1' }],
  ['guide + solar', '/replace-roof-before-solar/', { solar: 1 }, both, { ...out, tag: '|solar=1' }],
  ['get-quotes', '/get-quotes/', {}, both, out],
  ['email only', '/get-quotes/', { phone: '', email: 'jane@example.org' }, both, { ...out, email: 'jane@example.org' }],
  ['quote checker + solar', '/roof-quote-checker/', { solar: 1, set: { _bc: 1 } }, both, { ...out, tag: '|solar=1|bidcompare' }],
  ['longest storm page', LONG, {}, both, out],
  ['longest storm page + solar', LONG, { solar: 1 }, both, { ...out, tag: '|solar=1' }],
  ['longest storm page + every tag', LONG, { solar: 1, set: { _sc: 'comsolar', _bc: 1 } }, both, { ...out, tag: '|solar=1|comsolar|bidcompare' }],
  ['Spanish home', '/es/', {}, both, out],
  ['Spanish quote checker', '/es/revisar-cotizacion-de-techo/', { set: { _bc: 1 } }, both, { ...out, tag: '|bidcompare' }],
  ['partner referral', '/partners/', {}, both, out],
  ['ask page', '/ask/?src=fb-dm', { ask: 1 }, both, out],
  ['ask page + solar, longest src', '/ask/?src=' + 'a'.repeat(30), { ask: 1, solar: 1 }, both, { ...out, tag: '|solar=1' }],
  ['our own test lead stays marked', '/get-quotes/', { name: 'Test Lead' }, both, { ...out, ours: 1 }],
  ['emoji at every cut point', '/get-quotes/', { note: '\u{1F62D}'.repeat(22), name: 'J'.repeat(39) }, both, out],
  ['emoji, one letter over', '/get-quotes/', { note: '\u{1F62D}'.repeat(22), name: 'J'.repeat(38) }, both, out],
  ['email inactive, database ok', '/', {}, { mail: INACTIVE }, { ...out, ev: 'form:email_failed inactive' }],
  ['database down, email ok', '/', {}, { mail: OKMAIL, db: 500 }, { ...out, ev: 'form:db_failed http500' }],
  ['BOTH fail: form', '/', {}, { mail: INACTIVE, db: 400 }, { thanks: false, ev: 'form:submit_failed' }],
  ['BOTH fail: Spanish', '/es/', {}, { mail: INACTIVE, db: 400 }, { thanks: false, ev: 'form:submit_failed' }],
  ['BOTH fail: ask page', '/ask/', { ask: 1 }, { mail: INACTIVE, db: 400 }, { thanks: false, ev: 'ask:failed' }],
  ['email answers with a web page, database down', '/', {}, { mail: { status: 200, contentType: 'text/html', body: '<html>Checking your browser</html>' }, db: 500 }, { thanks: false, ev: 'form:email_failed refused' }],
  ['both hang for 20 seconds', '/', {}, { hang: 1 }, { thanks: false, ev: 'form:email_failed timeout' }],
];
(async () => {
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const base = 'http://127.0.0.1:' + server.address().port, br = await chromium.launch();
  let failed = 0;
  const lines = [];
  async function run(i) {
    const [title, url, fill, net, want] = T[i];
    const ctx = await br.newContext({ viewport: { width: 390, height: 844 }, userAgent: UA, isMobile: true, hasTouch: true });
    await ctx.addInitScript(() => Object.defineProperty(navigator, 'webdriver', { get: () => false }));
    ctx.setDefaultTimeout(10000);
    const pg = await ctx.newPage(), bad = [], events = [], rows = [], mails = [];
    pg.on('pageerror', e => bad.push('script error: ' + e.message));
    if (net.hang) await pg.clock.install();
    await ctx.route(u => u.origin !== base, async rt => {
      const u = rt.request().url(), cors = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': '*' };
      if (rt.request().method() === 'OPTIONS') return rt.fulfill({ status: 200, headers: cors });
      if (/\/analytics_events/.test(u)) { JSON.parse(rt.request().postData()).forEach(e => e.el && events.push(e.el)); return rt.fulfill({ status: 201, headers: cors }); }
      if (/\/rest\/v1\/signups/.test(u)) {
        const b = JSON.parse(rt.request().postData()); rows.push(b);
        if (net.hang) return;
        return rt.fulfill({ status: net.db || (refuse(b) ? 400 : 201), headers: cors });
      }
      if (/^https:\/\/formsubmit\.co\/ajax\//.test(u)) { mails.push(JSON.parse(rt.request().postData())); return net.hang ? undefined : rt.fulfill({ ...net.mail, headers: cors }); }
      return rt.abort();
    });
    try {
      await pg.goto(base + url, { waitUntil: 'domcontentloaded' });
      const name = fill.name || 'Jane Smith', phone = fill.phone === undefined ? '(609) 555-0123' : fill.phone, note = fill.note || NOTE;
      /* the page's main form: the one in the #quote card if there is one */
      const f = fill.ask ? pg.locator('#askf') : await pg.locator('#quote form[data-form]').count() ? pg.locator('#quote form[data-form]').first() : pg.locator('form[data-form]').first();
      if (fill.ask) {
        await f.locator('input[name=k][value=' + (fill.solar ? 'solar' : 'leak') + ']').check({ force: true });
        await f.locator('[name=z]').fill('08002');
      } else {
        const st = f.locator('[name=need][value=' + (fill.solar ? 'solar' : 'repair') + ']');
        if (await st.count()) await st.check({ force: true });
        await f.locator('[name=a]').fill('08002');
        if (await f.locator('[data-next]').count()) {
          await f.locator('[data-next]').click();
          /* step 2 moves the cursor to the name box a moment later; typing before that would land in the wrong box */
          await f.locator('[name=n]:focus').waitFor();
        }
      }
      if (fill.set) await f.evaluate((el, o) => Object.assign(el, o), fill.set);
      if (fill.set && fill.set._sc) await f.locator('[name=sol]').check({ force: true });
      await f.locator('[name=n]').fill(name);
      await f.locator('[name=p]').fill(phone);
      if (fill.email) await f.locator('[name=e]').fill(fill.email);
      if (await f.locator('[name=ref]:not([type=hidden])').count()) await f.locator('[name=ref]').fill('Ann Lee, Lee Realty');
      if (await f.locator('[name=m]').count()) await f.locator('[name=m]').fill(note);
      await f.locator('button[type=submit]').click();
      if (net.hang) { while (!rows.length || !mails.length) await new Promise(r => setTimeout(r, 50)); await pg.clock.runFor(21000); }
      const box = f.locator('xpath=..').locator('.okbox'), err = f.locator('.err:visible');
      if (want.thanks) await box.waitFor({ state: 'visible', timeout: 5000 }).catch(() => bad.push('no thank-you message'));
      else {
        await err.first().waitFor({ timeout: 5000 }).catch(() => bad.push('no error shown to the visitor'));
        if (await box.isVisible()) bad.push('thanked the visitor although nothing was delivered');
        if (await f.locator('button[type=submit]').isDisabled()) bad.push('button stuck, visitor cannot retry');
      }
      if (rows.length !== 1 || mails.length !== 1) bad.push(`sent ${rows.length} rows and ${mails.length} emails, expected 1 and 1`);
      const b = rows[0], m = mails[0];
      if (b) {
        if (refuse(b)) bad.push('database would refuse it: ' + refuse(b));
        if (/test/i.test(b.name) !== !!want.ours) bad.push('dashboard would ' + (want.ours ? 'count our test lead' : 'skip it') + ': ' + b.name);
        if (want.tag && !b.source.endsWith(want.tag)) bad.push('tag missing: ' + b.source);
        if (b.email !== (want.email || '6095550123@roofing.lead')) bad.push('contact lost: ' + b.email);
        if (!b.source.startsWith('bedrock-')) bad.push('source: ' + b.source);
      }
      if (m && (m.Name !== name || m.ZIP !== '08002' || !m.Page)) bad.push('email fields wrong: ' + JSON.stringify([m.Name, m.ZIP, m.Page, m.Note]));
      if (want.ev) { await pg.evaluate(() => window.dispatchEvent(new Event('pagehide'))); await new Promise(r => setTimeout(r, 200)); if (!events.some(e => e.startsWith(want.ev))) bad.push('event not logged: ' + want.ev); }
      if (await pg.evaluate(() => document.documentElement.scrollWidth) > 391) bad.push('page wider than the phone');
    } catch (e) { bad.push(String(e.message).split('\n')[0]); }
    if (bad.length) failed++;
    lines[i] = ((bad.length ? 'FAIL ' : 'ok   ') + title + (bad.length ? '\n       ' + bad.join('\n       ') : rows[0] ? '  [' + rows[0].source + ']' : ''));
    await ctx.close();
  }
  let next = 0;
  await Promise.all([1, 2, 3, 4].map(async () => { while (next < T.length) await run(next++); }));
  console.log(lines.join('\n'));
  await br.close(); server.close();
  console.log(failed ? failed + ' of ' + T.length + ' FAILED' : 'all ' + T.length + ' passed');
  process.exit(failed ? 1 : 0);
})();
