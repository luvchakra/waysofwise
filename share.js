/* One share sheet for the whole site: ready-made messages by audience, many ways to send, a QR code
   and a story/status picture. Platform-only wording, never a person's name. No libraries
   (the QR maker in /vendor/qrcode.js loads only when someone asks for a QR code or picture).

   WOTW_SHARE.open({
     url: 'https://waysofwise.com/',            // link to share (or urlFor(at) below)
     title, nugget, show, len, series, poster,  // episode details; leave out for the whole site
     at: 0, urlFor: at => url                   // optional "start at" switch for episodes
   })
*/
(function(){
  const SITE = 'https://waysofwise.com/', NAME = 'The Ways of the Wise';
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const mmss = s => { s = Math.floor(s || 0); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); };

  /* the ready-made messages; each gets a headline for the picture too */
  const T = [
    {k: 'parents', e: '👨‍👩‍👧', l: 'For parents', h: 'Screen time that teaches',
      site: () => `👋 Looking for screen time you can feel good about? The Ways of the Wise has short animated stories for kids, each ending with one small lesson worth keeping. 🐱📖🔬 Free to watch:`,
      ep: x => `👋 A ${x.len ? x.len + ' ' : ''}story our kids enjoyed: "${x.title}" from ${x.show}. It ends with one small lesson: "${x.nugget}" 🌱 Free to watch:`},
    {k: 'school', e: '🏫', l: 'School & teachers', h: 'For class or home',
      site: () => `🏫 Dear parents and teachers, a lovely free resource: short animated stories about patience, kindness, honesty and curiosity. Great for a class talk or a calm start to the day. 🍎`,
      ep: x => `🏫 For class or home: "${x.title}" (${x.show}). A lesson to talk about together: "${x.nugget}" 🍎`},
    {k: 'family', e: '👵', l: 'Family group', h: 'Watch together',
      site: () => `🌸 Found something sweet for the little ones! Short cartoon stories, from old wisdom to school lessons: a calm alley cat, a dad and daughter exploring the Vedas, science detectives, and new friends who make school subjects fun. 🐾 Do watch together:`,
      ep: x => `🌸 A sweet little story to watch with the kids: "${x.title}" 🐾 "${x.nugget}"`},
    {k: 'bedtime', e: '🌙', l: 'Bedtime pick', h: "Tonight's bedtime story",
      site: () => `🌙 Bedtime story idea: a few minutes of gentle animation with one small lesson to talk about before sleep. ✨😴`,
      ep: x => `🌙 Bedtime story tonight: "${x.title}"${x.len ? ' (' + x.len + ')' : ''}. It ends with: "${x.nugget}" ✨😴`},
    {k: 'values', e: '🪔', l: 'Values & festivals', h: 'Old wisdom for young hearts',
      site: () => `🪔 Old wisdom, told for today's kids: stories from the Tao and the Vedas about patience, gratitude and courage. Perfect for festival time with family. 🙏`,
      ep: x => `🪔 A little wisdom for today: "${x.nugget}" From "${x.title}", ${x.show}. 🙏`},
    {k: 'science', e: '🔬', l: 'Science curiosity', h: 'How do we know?',
      site: () => `🔬 Does a black cat crossing the road really bring bad luck? 🐈‍⬛ Kaalu and Tara test superstitions with simple science. Great for curious kids!`,
      ep: x => `🔬 For curious minds: "${x.title}" from ${x.show}. "${x.nugget}" 🧪`},
    {k: 'short', e: '✨', l: 'Short & sweet', h: 'One small lesson',
      site: () => `📺 Short animated stories for kids, each with one small lesson worth keeping:`,
      ep: x => `📺 "${x.title}": ${x.nugget}`}
  ];
  const COLORS = {whisker: ['#ffb347', '#f7882f'], vedas: ['#a99bff', '#6c5ce7'], science: ['#4fd1c5', '#14a89a'], eng: ['#ff8a6b', '#e5533d'], sci: ['#7ee787', '#2ea043'], comp: ['#ff8fc0', '#e85d9a'], num: ['#6fa8ff', '#3b82f6'], mon: ['#e8c25a', '#c99a2e'], site: ['#ff9f6b', '#7b61ff']};

  let X = null, tk = 'parents', box = null;
  const link = () => { const sw = box.querySelector('.ws-at input'); return X.urlFor ? X.urlFor(sw && sw.checked ? X.at : 0) : (X.url || SITE); };
  const isEp = () => !!X.title;
  const msg = () => box.querySelector('textarea').value.trim();
  const full = () => msg() + '\n' + link();

  const css = `
.ws{position:fixed;inset:0;z-index:70;background:rgba(10,5,12,.62);display:flex;align-items:flex-end;justify-content:center}
.ws[hidden]{display:none}
.ws>div{width:min(560px,100%);max-height:92dvh;overflow:auto;background:#241a2c;color:#fff;border-radius:26px 26px 0 0;padding:16px 16px calc(16px + env(safe-area-inset-bottom));font:15px/1.4 Inter,system-ui,sans-serif;box-shadow:0 -10px 40px rgba(0,0,0,.4)}
@media(min-width:600px){.ws{align-items:center}.ws>div{border-radius:26px}}
.ws .hd{display:flex;align-items:center;gap:10px;margin-bottom:10px}
.ws .hd b{flex:1;font:800 21px/1.15 'Baloo 2',system-ui,sans-serif}
.ws .x{width:40px;height:40px;border-radius:50%;border:0;background:rgba(255,255,255,.1);color:#fff;font-size:20px;cursor:pointer}
.ws .lab{font:700 12px Inter,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#cbbbd6;margin:12px 0 6px}
.ws .tp{display:flex;gap:8px;overflow-x:auto;scrollbar-width:none;padding-bottom:2px}
.ws .tp::-webkit-scrollbar{display:none}
.ws .tp button{flex:none;border:2px solid rgba(255,255,255,.15);background:rgba(255,255,255,.06);color:#fff;border-radius:999px;padding:8px 12px;font:700 14px 'Baloo 2',system-ui,sans-serif;cursor:pointer;white-space:nowrap}
.ws .tp button[aria-pressed=true]{background:#ffd166;border-color:#ffd166;color:#2a1600}
.ws textarea{width:100%;box-sizing:border-box;min-height:104px;resize:vertical;border:0;border-radius:16px;padding:12px;background:#fff;color:#2a1600;font:15px/1.45 Inter,system-ui,sans-serif}
.ws .ln{font-size:13px;color:#cbbbd6;margin:6px 2px 0;word-break:break-all}
.ws .ws-at{display:flex;align-items:center;gap:8px;margin-top:8px;color:#e8dcef;font-size:14px;cursor:pointer}
.ws .ch{display:grid;grid-template-columns:repeat(5,1fr);gap:10px 6px}
.ws .ch a,.ws .ch button{display:flex;flex-direction:column;align-items:center;gap:5px;border:0;background:none;color:#fff;text-decoration:none;font:600 12px Inter,sans-serif;cursor:pointer;padding:0}
.ws .ch i{width:50px;height:50px;border-radius:50%;display:grid;place-items:center;font:700 20px/1 Inter,sans-serif;font-style:normal;color:#fff;box-shadow:0 3px 0 rgba(0,0,0,.25)}
.ws .qr{display:none;text-align:center;margin-top:12px;background:#fff;color:#2a1600;border-radius:20px;padding:14px}
.ws .qr.on{display:block}
.ws .qr canvas{width:220px;height:220px;image-rendering:pixelated}
.ws .qr p{margin:6px 0 0;font:700 15px 'Baloo 2',system-ui,sans-serif}
.ws-toast{position:fixed;left:50%;bottom:calc(30px + env(safe-area-inset-bottom));transform:translateX(-50%);background:#fff;color:#1a1020;padding:10px 18px;border-radius:999px;font:700 15px Inter,sans-serif;z-index:80;box-shadow:0 6px 20px rgba(0,0,0,.35)}`;

  const CH = [
    ['wa', 'WhatsApp', '#25d366', '✆'], ['tg', 'Telegram', '#2aa3df', '➤'], ['fb', 'Facebook', '#1877f2', 'f'],
    ['xx', 'X', '#111', '𝕏'], ['em', 'Email', '#ea5a47', '✉'], ['sms', 'Message', '#34c759', '💬'],
    ['nat', 'More apps', '#8e7dff', '⋯'], ['cp', 'Copy', '#5b4a66', '⧉'], ['qrb', 'QR code', '#2b1a1e', '▦'], ['img', 'Story picture', '#ff6b8b', '🖼']
  ];

  function toast(m){ const t = document.createElement('div'); t.className = 'ws-toast'; t.textContent = m; document.body.append(t); setTimeout(() => t.remove(), 2200); }
  function build(){
    const st = document.createElement('style'); st.textContent = css; document.head.append(st);
    box = document.createElement('section'); box.className = 'ws'; box.hidden = true;
    box.setAttribute('role', 'dialog'); box.setAttribute('aria-modal', 'true'); box.setAttribute('aria-label', 'Share');
    box.innerHTML = `<div><div class="hd"><b></b><button type="button" class="x" aria-label="Close">✕</button></div>
      <div class="lab">Pick a ready-made message</div><div class="tp" role="group" aria-label="Message for">${T.map(t => `<button type="button" data-t="${t.k}">${t.e} ${t.l}</button>`).join('')}</div>
      <div class="lab">Your message (you can change it)</div><textarea aria-label="Message"></textarea><div class="ln"></div>
      <label class="ws-at" hidden><input type="checkbox"><span></span></label>
      <div class="lab">Send it</div><div class="ch">${CH.map(([c, l, bg, i]) => (['nat', 'cp', 'qrb', 'img'].includes(c) ? `<button type="button" class="${c}">` : `<a class="${c}" target="_blank" rel="noopener">`) + `<i style="background:${bg}">${i}</i>${l}` + (['nat', 'cp', 'qrb', 'img'].includes(c) ? '</button>' : '</a>')).join('')}</div>
      <div class="qr"><canvas width="220" height="220"></canvas><p>Scan to watch on any phone</p></div></div>`;
    document.body.append(box);
    box.addEventListener('click', ev => {
      if (ev.target === box || ev.target.closest('.x')) return close();
      const tb = ev.target.closest('[data-t]'); if (tb){ pick(tb.dataset.t); return; }
      if (ev.target.closest('.cp')) return copy();
      if (ev.target.closest('.nat')) return native();
      if (ev.target.closest('.qrb')) return showQR();
      if (ev.target.closest('.img')) return picture();
    });
    box.querySelector('textarea').addEventListener('input', links);
    box.querySelector('.ws-at input').addEventListener('change', links);
    /* while open, keys belong to the sheet (the player's shortcuts stay quiet); Esc closes */
    document.addEventListener('keydown', ev => { if (box.hidden) return; if (ev.key === 'Escape') close(); ev.stopImmediatePropagation(); }, true);
  }
  function links(){
    const u = link(), m = msg(), e = encodeURIComponent;
    box.querySelector('.ln').textContent = '🔗 ' + u;
    box.querySelector('.wa').href = 'https://wa.me/?text=' + e(m + '\n' + u);
    box.querySelector('.tg').href = 'https://t.me/share/url?url=' + e(u) + '&text=' + e(m);
    box.querySelector('.fb').href = 'https://www.facebook.com/sharer/sharer.php?u=' + e(u);
    box.querySelector('.xx').href = 'https://x.com/intent/post?text=' + e(m) + '&url=' + e(u);
    box.querySelector('.em').href = 'mailto:?subject=' + e(isEp() ? X.title + ' · ' + NAME : NAME + ': stories for kids') + '&body=' + e(m + '\n\n' + u);
    box.querySelector('.sms').href = 'sms:?&body=' + e(m + ' ' + u);
    if (box.querySelector('.qr').classList.contains('on')) drawQR();
  }
  function pick(k){
    tk = k; const t = T.find(x => x.k === k) || T[0];
    box.querySelectorAll('[data-t]').forEach(b => b.setAttribute('aria-pressed', b.dataset.t === k));
    box.querySelector('textarea').value = isEp() ? t.ep(X) : t.site();
    links();
  }
  async function copy(){
    const s = full();
    try { await navigator.clipboard.writeText(s); }
    catch(err){ const i = document.createElement('textarea'); i.value = s; document.body.append(i); i.select(); try { document.execCommand('copy'); } catch(e){} i.remove(); }
    toast('Message and link copied');
  }
  async function native(){
    if (!navigator.share) return copy();
    try { await navigator.share({title: isEp() ? X.title : NAME, text: msg(), url: link()}); } catch(e){}
  }
  let qrLib = null;
  function loadQR(){ return qrLib || (qrLib = new Promise((res, rej) => { if (window.qrcode) return res(window.qrcode); const s = document.createElement('script'); s.src = '/vendor/qrcode.js'; s.onload = () => res(window.qrcode); s.onerror = rej; document.head.append(s); })); }
  function qrPaint(ctx, text, x, y, size){
    const q = window.qrcode(0, 'M'); q.addData(text); q.make();
    const n = q.getModuleCount(), quiet = 2, cell = size / (n + quiet * 2);
    ctx.fillStyle = '#fff'; ctx.fillRect(x, y, size, size); ctx.fillStyle = '#1a1020';
    for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) if (q.isDark(r, c)) ctx.fillRect(Math.floor(x + (c + quiet) * cell), Math.floor(y + (r + quiet) * cell), Math.ceil(cell), Math.ceil(cell));
  }
  function drawQR(){ const c = box.querySelector('.qr canvas'); qrPaint(c.getContext('2d'), link(), 0, 0, c.width); }
  async function showQR(){
    const q = box.querySelector('.qr');
    if (q.classList.toggle('on')){ try { await loadQR(); drawQR(); q.scrollIntoView({block: 'nearest', behavior: 'smooth'}); } catch(e){ q.classList.remove('on'); toast('Could not make the QR code'); } }
  }
  const img = src => new Promise((res, rej) => { const i = new Image(); i.onload = () => res(i); i.onerror = rej; i.src = src; });
  function wrap(ctx, text, x, y, maxW, lh, maxLines){
    const words = String(text).split(/\s+/); let line = '', lines = [];
    for (const w of words){ const t = line ? line + ' ' + w : w; if (ctx.measureText(t).width > maxW && line){ lines.push(line); line = w; } else line = t; }
    if (line) lines.push(line);
    if (lines.length > maxLines){ lines = lines.slice(0, maxLines); lines[maxLines - 1] = lines[maxLines - 1].replace(/\s*\S*$/, '…'); }
    lines.forEach((l, i) => ctx.fillText(l, x, y + i * lh)); return lines.length * lh;
  }
  /* a 1080x1920 picture for WhatsApp status and Instagram stories */
  async function picture(){
    const btn = box.querySelector('.img'); btn.disabled = true;
    try {
      await loadQR();
      try { await document.fonts.load("800 80px 'Baloo 2'"); } catch(e){}
      const W = 1080, H = 1920, c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d');
      const [c1, c2] = COLORS[X.series] || COLORS.site, t = T.find(x => x.k === tk) || T[0];
      const bg = g.createLinearGradient(0, 0, W, H); bg.addColorStop(0, c1); bg.addColorStop(1, c2); g.fillStyle = bg; g.fillRect(0, 0, W, H);
      g.globalAlpha = .12; g.fillStyle = '#fff'; [[160, 260, 120], [930, 420, 80], [880, 1500, 160], [140, 1650, 90]].forEach(([x, y, r]) => { g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); }); g.globalAlpha = 1;
      const F = "'Baloo 2', 'Inter', system-ui, sans-serif";
      try { const logo = await img('/img/logo/mark-192.png'); g.drawImage(logo, 80, 90, 120, 120); } catch(e){}
      g.fillStyle = '#fff'; g.font = `800 58px ${F}`; g.textBaseline = 'middle'; g.fillText(NAME, 225, 152);
      g.textBaseline = 'alphabetic'; g.font = `800 82px ${F}`; g.textAlign = 'center';
      g.shadowColor = 'rgba(0,0,0,.25)'; g.shadowBlur = 12; wrap(g, t.e + ' ' + t.h, W / 2, 345, 940, 90, 2); g.shadowBlur = 0;
      /* poster in a white frame, tilted a little like the home page card */
      try {
        const p = await img(X.poster || '/img/ep01.webp'), pw = 420, ph = pw * 16 / 9, py = 525;
        g.save(); g.translate(W / 2, py + ph / 2); g.rotate(-0.035); g.fillStyle = '#fff';
        g.beginPath(); g.roundRect(-pw / 2 - 14, -ph / 2 - 14, pw + 28, ph + 28, 44); g.fill();
        g.beginPath(); g.roundRect(-pw / 2, -ph / 2, pw, ph, 32); g.clip(); g.drawImage(p, -pw / 2, -ph / 2, pw, ph); g.restore();
      } catch(e){}
      g.fillStyle = '#fff'; g.font = `800 60px ${F}`;
      const head = isEp() ? `“${X.title}”` : 'Short stories, one small lesson';
      wrap(g, head, W / 2, 1405, 940, 68, 2);
      g.font = `600 40px ${F}`; g.fillStyle = 'rgba(255,255,255,.92)';
      wrap(g, isEp() ? X.nugget : 'From old wisdom to school lessons', W / 2, 1560, 900, 50, 2);
      const qs = 170, qx = W - qs - 70, qy = H - qs - 60;
      g.fillStyle = '#fff'; g.beginPath(); g.roundRect(60, qy - 10, W - 120, qs + 20, 36); g.fill();
      qrPaint(g, link(), qx, qy, qs);
      g.textAlign = 'left'; g.fillStyle = '#2a1600'; g.font = `800 50px ${F}`; g.fillText('Watch free at', 100, qy + 75);
      g.fillStyle = c2; g.font = `800 58px ${F}`; g.fillText('waysofwise.com', 100, qy + 140);
      const blob = await new Promise(r => c.toBlob(r, 'image/png'));
      const file = new File([blob], (isEp() ? X.title.replace(/[^\w]+/g, '-').toLowerCase() : 'the-ways-of-the-wise') + '.png', {type: 'image/png'});
      if (navigator.canShare && navigator.canShare({files: [file]})){
        try { await navigator.share({files: [file], text: msg() + '\n' + link()}); return; } catch(e){ if (e && e.name === 'AbortError') return; }
      }
      const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = file.name; document.body.append(a); a.click(); a.remove();
      setTimeout(() => URL.revokeObjectURL(a.href), 4000);
      toast('Picture saved. Post it to your status or story!');
    } catch(e){ toast('Could not make the picture'); }
    finally { btn.disabled = false; }
  }
  function open(opts){
    if (!box) build();
    X = opts || {};
    box.querySelector('.hd b').textContent = isEp() ? 'Share “' + X.title + '”' : 'Share ' + NAME;
    const at = box.querySelector('.ws-at'); at.hidden = !(X.urlFor && X.at >= 5); at.querySelector('input').checked = false; at.querySelector('span').textContent = 'Start at ' + mmss(X.at);
    box.querySelector('.nat').hidden = !navigator.share;
    box.querySelector('.qr').classList.remove('on');
    pick(X.template || (X.series === 'science' || X.series === 'sci' || X.series === 'comp' || X.series === 'num' || X.series === 'mon' ? 'science' : X.series === 'vedas' ? 'values' : isEp() ? 'family' : 'parents'));
    box.hidden = false; box.querySelector('[aria-pressed=true]').scrollIntoView({inline: 'center', block: 'nearest'});
    box.querySelector('.x').focus();
  }
  function close(){ if (box) box.hidden = true; if (X && X.onClose) X.onClose(); }
  window.WOTW_SHARE = {open, close, refresh: () => { if (box && !box.hidden) links(); }, templates: T};
})();
