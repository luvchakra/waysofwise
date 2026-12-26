/* Admin -> Branding: the site's name, words, logo, colours and fonts in one place. Needs brand.js.
   Every size of the logo (app icons, browser tab, email) and the share picture are made here, on the admin's device,
   then saved with the settings (supabase/036_branding.sql). Saving starts a new deploy, which puts them on every page. */
window.WOTW_ADMIN_BRAND = (() => {
  const B = window.WOTW_BRAND, $ = id => document.getElementById(id);
  const TEXT = {brName: 'name', brShort: 'short_name', brLegal: 'legal_name', brHead: 'headline', brHead2: 'headline2', brTag: 'tagline', brDesc: 'description', brMail: 'support_email'};
  const COLORS = [['bg', 'Background'], ['card', 'Cards'], ['text', 'Text'], ['muted', 'Quiet text'], ['accent', 'Links and progress'], ['button', 'Buttons'], ['button_ink', 'Words on buttons'], ['second', 'Second buttons'], ['email_bg', 'Email background'], ['email_link', 'Email links']];
  const FONT = [['name', 'Site name and big headings'], ['heading', 'Titles and buttons'], ['note', 'Handwritten notes'], ['text', 'Everything else']];
  const DERIVED = ['icon-512', 'icon-192', 'icon-180', 'icon-48', 'maskable-512', 'email-logo'];
  let call, now = null, cur = null, art = {}, timer = 0, drawing = 0;   // now: what is saved; cur: what the form says; art: pictures by name {url} (fresh: not saved yet)
  const say = (t, k) => { const o = $('brOut'); o.hidden = !t; o.textContent = t; o.className = 'out' + (k ? ' ' + k : ''); };

  /* ---- pictures ---- */
  const picture = src => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => no(new Error('That file could not be opened as a picture.')); i.src = src; });
  const canvas = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
  const own = n => art[n] && art[n].url;
  const logoSrc = () => own('logo') || '/img/logo/mark.svg';
  /* the picture inside a square, whole, with its empty edges cut off */
  async function square(src, size){
    const i = await picture(src), w = i.naturalWidth || 512, h = i.naturalHeight || 512, s = Math.min(1, 1024 / Math.max(w, h)) * (Math.max(w, h) < 512 ? 512 / Math.max(w, h) : 1);
    const a = canvas(Math.max(1, Math.round(w * s)), Math.max(1, Math.round(h * s))), x = a.getContext('2d', {willReadFrequently: true}); x.drawImage(i, 0, 0, a.width, a.height);
    const d = x.getImageData(0, 0, a.width, a.height).data; let l = a.width, t = a.height, r = -1, b = -1;
    for (let y = 0; y < a.height; y++) for (let q = 0; q < a.width; q++) if (d[(y * a.width + q) * 4 + 3] > 8){ if (q < l) l = q; if (q > r) r = q; if (y < t) t = y; if (y > b) b = y; }
    if (r < 0) throw new Error('That picture is empty.');
    const cw = r - l + 1, ch = b - t + 1, k = size / Math.max(cw, ch), c = canvas(size, size), z = c.getContext('2d'); z.imageSmoothingQuality = 'high';
    z.drawImage(a, l, t, cw, ch, (size - cw * k) / 2, (size - ch * k) / 2, cw * k, ch * k); return c;
  }
  const solid = c => { const x = c.getContext('2d'), n = c.width - 1, p = [[2, 2], [n - 2, 2], [2, n - 2], [n - 2, n - 2]].map(([a, b]) => x.getImageData(a, b, 1, 1).data); return p.every(q => q[3] > 250) ? '#' + [...p[0]].slice(0, 3).map(v => v.toString(16).padStart(2, '0')).join('') : ''; };
  function scaled(src, size, back, part = 1){
    const c = canvas(size, size), x = c.getContext('2d'), s = size * part; x.imageSmoothingQuality = 'high';
    if (back){ x.fillStyle = back; x.fillRect(0, 0, size, size); } x.drawImage(src, (size - s) / 2, (size - s) / 2, s, s); return c;
  }
  /* app icons: phones cut the corners themselves, so theirs have no see-through parts, and Android's keeps clear of its circle */
  async function icons(){
    const c = await picture(own('icon') || own('logo')), q = scaled(c, 512), full = solid(q), back = full || cur.colors.bg, out = {};
    out['icon-512'] = q; out['icon-192'] = scaled(q, 192); out['icon-48'] = scaled(q, 48);
    out['icon-180'] = scaled(q, 180, back, full ? 1 : .86); out['maskable-512'] = scaled(q, 512, back, full ? .8 : .7);
    out['email-logo'] = scaled(await picture(logoSrc()), 96);
    return Object.fromEntries(Object.entries(out).map(([n, x]) => [n, x.toDataURL('image/png')]));
  }
  const lines = (x, t, w) => { const o = ['']; for (const v of t.split(' ')){ const n = o[o.length - 1] ? o[o.length - 1] + ' ' + v : v; if (x.measureText(n).width <= w || !o[o.length - 1]) o[o.length - 1] = n; else o.push(v); } return o; };
  /* the card WhatsApp and others show for a link to the site: logo, name, tagline and the series' faces */
  async function shareCard(){
    const k = cur.colors, f = cur.fonts, c = canvas(1200, 630), x = c.getContext('2d');
    await Promise.all([document.fonts.load(`64px '${f.name}'`, cur.name), document.fonts.load(`36px '${f.text}'`, cur.tagline)]).catch(() => {});
    x.fillStyle = k.bg; x.fillRect(0, 0, 1200, 630); const g = x.createRadialGradient(200, 0, 0, 200, 0, 900); g.addColorStop(0, k.card); g.addColorStop(1, k.bg); x.fillStyle = g; x.fillRect(0, 0, 1200, 630);
    x.drawImage(await picture(logoSrc()), 80, 70, 150, 150); x.fillStyle = k.text; x.textBaseline = 'middle';
    let s = 84, l; do { s -= 4; x.font = `${s}px '${f.name}', serif`; l = lines(x, cur.name, 850); } while (s > 34 && (l.length > 2 || l.some(t => x.measureText(t).width > 850)));
    l.forEach((t, i) => x.fillText(t, 265, 145 + (i - (l.length - 1) / 2) * s * 1.1));
    s = 42; do { s -= 2; x.font = `${s}px '${f.text}', sans-serif`; l = lines(x, cur.tagline, 1040); } while (s > 26 && l.length > 2);
    x.fillStyle = k.button; l.slice(0, 3).forEach((t, i) => x.fillText(t, 80, 285 + i * s * 1.35));
    const faces = ['whisker', 'vedas', 'superstitions', 'english', 'science', 'computers', 'numbers', 'money'], r = 72;
    for (let i = 0; i < faces.length; i++){ try { const p = await picture(`/img/home/${faces[i]}.webp`), a = 80 + r + i * 128, b = 490; x.save(); x.beginPath(); x.arc(a, b, r, 0, 7); x.fillStyle = k.card; x.fill(); x.clip(); x.drawImage(p, a - r, b - r, r * 2, r * 2); x.restore(); x.beginPath(); x.arc(a, b, r, 0, 7); x.lineWidth = 6; x.strokeStyle = k.bg; x.stroke(); } catch(e){} }
    return c.toDataURL('image/jpeg', .86);
  }
  async function ownShare(src){
    const i = await picture(src), c = canvas(1200, 630), x = c.getContext('2d'), k = Math.max(1200 / i.naturalWidth, 630 / i.naturalHeight), w = i.naturalWidth * k, h = i.naturalHeight * k;
    x.imageSmoothingQuality = 'high'; x.fillStyle = cur.colors.bg; x.fillRect(0, 0, 1200, 630); x.drawImage(i, (1200 - w) / 2, (630 - h) / 2, w, h); return c.toDataURL('image/jpeg', .86);
  }

  /* ---- the form ---- */
  function read(){
    const b = {colors: {}, fonts: {}};
    for (const id in TEXT) b[TEXT[id]] = B.tidy($(id).value);
    for (const [k] of COLORS) b.colors[k] = $('brC_' + k).value.toLowerCase();
    for (const [k] of FONT) b.fonts[k] = $('brF_' + k).value;
    b.email_logo = $('brMailLogo').checked; b.share_own = !!(cur && cur.share_own);
    return B.merge(B.diff({...b, name: b.name || B.DEFAULTS.name}));
  }
  function fill(b, s){
    for (const id in TEXT){ const k = TEXT[id]; $(id).maxLength = B.TEXTS[k]; $(id).value = k === 'short_name' || k === 'legal_name' ? s[k] || '' : b[k]; }   // empty: follows the name
    for (const [k] of COLORS) $('brC_' + k).value = b.colors[k];
    for (const [k] of FONT) $('brF_' + k).value = b.fonts[k];
    $('brMailLogo').checked = b.email_logo;
  }
  /* does the original share picture no longer fit? */
  const custom = b => !!(b.name || b.tagline || b.fonts || own('logo') || Object.keys(b.colors || {}).some(k => !k.startsWith('email_')));
  const state = () => JSON.stringify([B.diff(cur), Object.keys(art).sort().map(n => [n, art[n].fresh ? art[n].url.length : 0])]);
  const dirty = () => now && state() !== now.state;
  /* words that can't be read on their background: [what, against, at least] */
  const PAIRS = [['text', 'bg', 'Text on the background'], ['text', 'card', 'Text on cards'], ['muted', 'bg', 'Quiet text on the background'], ['button_ink', 'button', 'Words on buttons'], ['email_link', 'email_bg', 'Email links'], ['accent', 'bg', 'Links on the background']];
  const weak = min => PAIRS.filter(([a, b]) => B.contrast(cur.colors[a], cur.colors[b]) < min).map(p => p[2]);

  /* white signs and see-through panels are everywhere, so the site only works on dark colours */
  const light = () => [['bg', 'Background'], ['card', 'Cards']].filter(([k]) => B.contrast('#ffffff', cur.colors[k]) < 7).map(p => p[1]);

  async function paint(){
    cur = read(); const k = cur.colors, f = cur.fonts, me = ++drawing;
    $('brTop').style.cssText = `background:${k.bg};color:${k.text}`; $('brTopName').textContent = cur.name; $('brTopName').style.fontFamily = `'${f.name}',serif`;
    $('brHero').innerHTML = ''; const h = document.createElement('b'), s = document.createElement('span'); h.textContent = cur.headline + ' '; s.textContent = cur.headline2; s.style.color = k.button; h.append(s); $('brHero').append(h);
    $('brHero').style.cssText = `font:800 24px/1.1 '${f.heading}',sans-serif`;
    $('brLead').textContent = cur.tagline; $('brLead').style.cssText = `color:${k.muted};font-family:'${f.text}',sans-serif`;
    $('brBtn').style.cssText = `background:${k.button};color:${k.button_ink};font-family:'${f.heading}',sans-serif`; $('brLink').style.cssText = `color:${k.accent};font-family:'${f.text}',sans-serif`;
    $('brCard').style.cssText = `background:${k.card};color:${k.text};font-family:'${f.note}',cursive`;
    for (const id of ['brTopLogo', 'brLogoNow']) $(id).src = logoSrc();
    $('brIconNow').src = own('icon') || own('logo') || '/img/app/icon-192.png'; $('brAppName').textContent = cur.short_name;
    const like = B.merge({name: cur.name}); $('brShort').placeholder = like.short_name; $('brLegal').placeholder = like.legal_name;
    const w = weak(4.5), l = light(), t = (l.length ? 'Too light: ' + l.join(' and ') + '. The site needs dark colours there. ' : '') + (w.length ? 'Hard to read: ' + w.join(', ') + '. Pick colours further apart.' : '');
    $('brWarn').hidden = !t; $('brWarn').textContent = t;
    $('brLogoOff').hidden = !own('logo'); $('brIconOff').hidden = !own('icon'); $('brShareOff').hidden = !cur.share_own;
    $('brState').textContent = dirty() ? 'Not saved yet' : 'Saved'; $('brState').className = 'hk' + (dirty() ? '' : ' on');
    const card = cur.share_own && own('share') ? own('share') : custom(B.diff(cur)) ? await shareCard() : '/img/og-brief.jpg';
    if (me === drawing) $('brShareNow').src = card;
   
  }
  const later = () => { clearTimeout(timer); timer = setTimeout(paint, 200); };

  function build(){
    $('brColors').innerHTML = COLORS.map(([k, n]) => `<label class="brc"><input type="color" id="brC_${k}"><span>${n}</span></label>`).join('');
    $('brFonts').innerHTML = FONT.map(([k, n]) => `<label>${n}<select id="brF_${k}">${B.FONTS.map(f => `<option value="${f}" style="font-family:'${f}'">${f}${f === B.DEFAULTS.fonts[k] ? ' (original)' : ''}</option>`).join('')}</select></label>`).join('');
    $('brForm').addEventListener('input', later); $('brForm').addEventListener('submit', e => e.preventDefault());
    const file = (id, use) => $(id).addEventListener('change', async () => {
      const f = $(id).files[0]; $(id).value = ''; if (!f) return; say('');
      try {
        if (!/^image\/(png|jpeg|webp|svg\+xml)$/.test(f.type)) throw new Error('Pick a PNG, JPG, WebP or SVG picture.');
        if (f.size > 10e6) throw new Error('That picture is over 10 MB. Pick a smaller one.');
        const url = await new Promise((ok, no) => { const r = new FileReader(); r.onload = () => ok(r.result); r.onerror = () => no(new Error('The file could not be read.')); r.readAsDataURL(f); });
        await use(url); await paint();
      } catch(e){ say(e.message, 'err'); }
    });
    file('brLogo', async u => { art.logo = {url: (await square(u, 512)).toDataURL('image/png'), fresh: 1}; });
    file('brIcon', async u => { art.icon = {url: (await square(u, 512)).toDataURL('image/png'), fresh: 1}; });
    file('brShare', async u => { art.share = {url: await ownShare(u), fresh: 1}; cur.share_own = true; });
    const off = (id, n) => $(id).addEventListener('click', () => { art[n] = {url: '', fresh: 1}; if (n === 'share') cur.share_own = false; paint(); });
    off('brLogoOff', 'logo'); off('brIconOff', 'icon'); off('brShareOff', 'share');
    $('brSave').addEventListener('click', () => save()); $('brUndo').addEventListener('click', () => load());
    $('brReset').addEventListener('click', () => {
      const b = $('brReset'); if (!b.dataset.armed){ b.dataset.armed = 1; b.textContent = 'Tap again to bring the original back'; setTimeout(() => { delete b.dataset.armed; b.textContent = 'Back to the original'; }, 4000); return; }
      delete b.dataset.armed; b.textContent = 'Back to the original';
      for (const n of ['logo', 'icon', 'share']) art[n] = {url: '', fresh: 1}; cur = B.merge({}); fill(cur, {}); save();
    });
    window.addEventListener('beforeunload', ev => { if (!$('branding').hidden && dirty()){ ev.preventDefault(); ev.returnValue = ''; } });
  }

  async function load(c){
    call = c || call; if (!build.done){ build(); build.done = true; }
    try {
      const r = await call('branding'); art = {};
      await Promise.all(['logo', 'icon', 'share'].filter(n => r.files[n]).map(async n => { art[n] = {url: `data:image/${n === 'share' ? 'jpeg' : 'png'};base64,${await call('branding_file', {name: n})}`}; }));
      cur = B.merge(r.settings); fill(cur, r.settings); cur = read(); now = {version: r.version, state: state()}; $('brSave').disabled = false; say(''); await paint();
    } catch(e){ $('brSave').disabled = true; say('Could not load the branding: ' + e.message + '. The database may still need its update for branding.', 'err'); }
  }

  async function save(){
    clearTimeout(timer); cur = read(); const s = B.diff(cur);
    const bad = Object.keys(TEXT).map(id => [id, cur[TEXT[id]]]).find(([, v]) => B.UNSAFE.test(v) || v.length < 2);
    if (bad){ $(bad[0]).focus(); return say(bad[1].length < 2 ? 'Write at least 2 letters there.' : 'These characters can\'t be used in a name or text: < > ` \\ { } $', 'err'); }
    if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(cur.support_email)){ $('brMail').focus(); return say('That support email does not look right.', 'err'); }
    if (light().length) return say('Not saved: the background and the cards must be dark, or the white signs and buttons can\'t be seen.', 'err');
    const w = weak(2.5); if (w.length) return say('Not saved, because nobody could read this: ' + w.join(', ') + '. Pick colours further apart.', 'err');
    $('brSave').disabled = $('brReset').disabled = true; say('Making the pictures and saving…');
    try {
      const files = {};
      for (const n of ['logo', 'icon']) if (art[n] && art[n].fresh) files[n] = art[n].url || null;
      if (own('logo') || own('icon')) Object.assign(files, await icons()); else for (const n of DERIVED) files[n] = null;
      files.share = cur.share_own && own('share') ? own('share') : custom(s) ? await shareCard() : null;
      for (const n in files) if (files[n]) files[n] = files[n].replace(/^data:[^,]*,/, '');
      const r = await call('admin_save_branding', {settings: s, files});
      for (const n in art) delete art[n].fresh; now = {version: r.version, state: state()}; await paint();
      window.dispatchEvent(new CustomEvent('wotw:branding', {detail: r}));
      if (!r.publishing) say('Saved. Emails use it now. The pages get it with the next update of the site.', 'ok');
      else { say('Saved. Emails use it now. The pages are being updated, which takes about a minute…', 'ok'); live(r.version, Date.now()); }
    } catch(e){ say('Not saved: ' + e.message, 'err'); }
    $('brSave').disabled = $('brReset').disabled = false;
  }
  /* the build writes the version it used into /brand.json */
  async function live(v, t0){
    let b = null; try { b = await (await fetch('/brand.json', {cache: 'no-store'})).json(); } catch(e){}
    if (!now || now.version !== v) return;
    if (b && b.version >= v) return say('Live everywhere. Open the site again to see it. A phone that has the app installed can take a few days to change its icon and name.', 'ok');
    if (Date.now() - t0 > 420000) return say('Saved, and emails use it, but the pages are not updated yet. They will be with the next update of the site.', 'ok');
    setTimeout(() => live(v, t0), 5000);
  }
  return {load};
})();
