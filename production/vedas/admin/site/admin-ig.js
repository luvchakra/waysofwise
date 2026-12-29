/* Admin page: section tabs + Instagram posting for The Way of Vedas.
   Posts each episode straight to Instagram through the "wotw-instagram" helper on the founder's
   computer (reached through the Claude desktop app). Videos are sent from the full-quality
   masters in the project's files, so nothing large is stored in this page. */
{
/* ---------- section tabs (#voices, #instagram) ---------- */
const SECTIONS = ['voices', 'instagram'];
const nav = document.getElementById('nav');
function show(){
 const want = SECTIONS.includes(location.hash.slice(1)) ? location.hash.slice(1) : 'voices';
 for (const id of SECTIONS){ const s = document.getElementById(id); if (s) s.hidden = id !== want; }
 nav?.querySelectorAll('a').forEach(a => { if (a.getAttribute('href') === '#' + want) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
 if (want === 'instagram') start();
}
addEventListener('hashchange', show);

/* ---------- Instagram ---------- */
const SERIES = 'vedas', NAME = 'The Way of Vedas';
const SRV = 'host:wotw-instagram', PART = 12 * 1048576, READ = 25 * 1048576;
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const safeLink = u => /^https:\/\/(www\.)?instagram\.com\//i.test(u || '') ? u : '';
const safePage = u => /^https:\/\/claude\.ai\/artifact\/[A-Za-z0-9#_-]+$/.test(u || '') ? u : '';
const tagCount = t => (t.match(/#[\p{L}\p{N}_]+/gu) || []).length;
const when = at => at ? new Date(at > 1e12 ? at : at * 1000).toLocaleDateString(undefined, {day: 'numeric', month: 'short', year: 'numeric'}) : '';
const root = document.getElementById('instagram');
let EPS = [], ST = null, stErr = '', mcp, db = null, files, started = false, busy = false, filter = 'all', open = null, armT;
let CAP = {}, POSTED = {};
const LS = 'wotw.admin.captions';
try { CAP = JSON.parse(localStorage.getItem(LS)) || {}; } catch(e){}

const errText = e => {
 const c = e && e.code;
 if (c === 'server_not_connected') return 'The Instagram helper is not reachable. Open this page in the Claude desktop app on the computer where the helper is installed, and check that the app is running.';
 if (c === 'not_in_manifest' || c === 'approval_required' || c === 'consent_required') return 'This page needs your OK to use the Instagram helper. Try again and choose Allow.';
 if (c === 'cancelled') return 'Cancelled. Nothing was posted.';
 if (c === 'blocked_by_policy') return 'The Instagram helper is not available to pages here.';
 if (c === 'not_granted' || c === 'capability_disabled' || c === 'capability_removed') return 'Posting works only when this page is open in the Claude desktop app.';
 if (c === 'tool_error') return e.message || 'The helper reported an error.';
 if (c === 'server_unavailable' || c === 'upstream_error') return 'The helper did not answer in time. Check Instagram before trying again, so the Reel is not posted twice.';
 if (c === 'rate_limited') return 'Please wait a moment and try again.';
 return (e && e.message) || 'Something went wrong.';
};
async function getMcp(){
 if (mcp !== undefined) return mcp;
 try { mcp = await window.claude?.use?.('mcp'); } catch(e){ mcp = null; }
 return mcp ||= null;
}
async function call(tool, input){
 const m = await getMcp(); if (!m) throw {code: 'not_granted'};
 const r = await m.callTool(SRV, tool, input || {}, {cache: false});
 return r.payload;
}
async function refresh(){
 try { ST = await call('status'); stErr = ''; } catch(e){ stErr = errText(e); throw e; }
 finally { renderStatus(); renderList(); }
 return ST;
}

/* ---------- saved captions and posts (db, else this browser) ---------- */
async function startDb(){
 try { db = await window.claude?.use?.('db'); } catch(e){ db = null; }
 if (!db) return;
 db.collection('captions').onSnapshot(q => { for (const d of q.docs){ const v = d.data(); if (v && typeof v.text === 'string' && !(open && open.id === d.id && document.activeElement?.id === 'igCap')) CAP[d.id] = v.text; } renderList(); }, () => {});
 db.collection('posted').onSnapshot(q => { POSTED = {}; for (const d of q.docs) POSTED[d.id] = d.data(); renderList(); }, () => {});
}
let saveT;
function saveCaption(id, text){
 CAP[id] = text;
 try { localStorage.setItem(LS, JSON.stringify(CAP)); } catch(e){}
 clearTimeout(saveT);
 saveT = setTimeout(() => { if (db) db.doc('captions/' + id).set({text, at: new Date().toISOString()}).catch(() => {}); }, 700);
}
const caption = e => CAP[e.id] ?? e.caption ?? '';
const postedInfo = id => (ST && ST.posted && ST.posted[SERIES] && ST.posted[SERIES][id]) || POSTED[id] || null;
const onComputer = id => !!(ST && ST.videos && (ST.videos[SERIES] || []).includes(id));

/* ---------- status card ---------- */
function renderStatus(){
 const el = root.querySelector('#igStatus'); if (!el) return;
 const acct = ST && ST.accounts && ST.accounts[SERIES];
 const n = ST && ST.videos ? (ST.videos[SERIES] || []).length : null;
 el.innerHTML = `<h3>Instagram helper</h3>
 ${stErr ? `<div class="msg warn">${esc(stErr)}</div>` : ST ? `<div class="msg ok">Helper connected (version ${esc(ST.version)}).</div>` : '<p>Checking the helper…</p>'}
 <div class="acc"><span><b>${NAME}:</b> ${acct ? '@' + esc(acct.username || acct.user_id) : ST ? 'no account set up yet' : '…'}</span>${n !== null ? `<span>${n} video${n === 1 ? '' : 's'} on your computer</span>` : ''}${ST && ST.accounts && ST.accounts.whisker ? `<span><b>The Ways of Whisker:</b> @${esc(ST.accounts.whisker.username || ST.accounts.whisker.user_id)}</span>` : ''}</div>
 ${ST ? `<p class="note" style="margin:0 0 8px">Videos folder: <code>${esc(ST.videos_folder)}</code></p>` : ''}
 <button class="btn" id="igCheck">${ST || stErr ? 'Check again' : 'Check connection'}</button>
 <details><summary>One-time setup</summary><ol>
  <li>Switch the Instagram account to Professional (Creator or Business) in the Instagram app.</li>
  <li>Create a Meta app at <a href="https://developers.facebook.com/apps">developers.facebook.com/apps</a>, add the Instagram product (API setup with Instagram login), and add the account as an Instagram tester. Accept the invite in Instagram.</li>
  <li>Generate an access token for the account in the app's dashboard.</li>
  <li>Run <code>python wotw_instagram.py setup</code> once on your computer and paste the token (setup guide: instagram-helper/SETUP.md in the project files).</li>
  <li>Keep the helper added to the Claude desktop app as the local MCP server <code>wotw-instagram</code>, then restart the app.</li>
 </ol></details>`;
}

/* ---------- episode list ---------- */
function rowHtml(e){
 const p = postedInfo(e.id), on = onComputer(e.id), link = p && safeLink(p.permalink), page = safePage(e.page);
 const isOpen = open && open.id === e.id;
 return `<article class="ep" id="ig-${esc(e.id)}"><img src="${esc(e.poster)}" alt="" loading="lazy"><div>
  <p class="t">${esc(e.n)}. ${esc(e.title)}</p><p class="m">Season ${esc(e.season)} · ${esc(e.len)} · Reel</p>
  <div class="chips">${p ? `<span class="chip ok">Posted${p.at ? ' ' + esc(when(p.at)) : ''}${link ? ` · <a href="${esc(link)}">open</a>` : ''}</span>` : '<span class="chip">Not posted</span>'}
   ${ST ? (on ? '<span class="chip">Video on your computer</span>' : '<span class="chip">Video not copied yet</span>') : ''}</div>
  <div class="acts"><button class="btn ${isOpen ? '' : 'pri'}" data-act="toggle" data-id="${esc(e.id)}" aria-expanded="${isOpen}">${isOpen ? 'Close' : p ? 'Post again…' : 'Post to Instagram…'}</button>${page ? `<a href="${esc(page)}">Watch</a>` : ''}</div></div>
  ${isOpen ? panelHtml(e) : ''}</article>`;
}
function panelHtml(e){
 const acct = ST && ST.accounts && ST.accounts[SERIES];
 return `<div class="panel">
  <label for="igCap">Caption and hashtags</label>
  <textarea id="igCap">${esc(caption(e))}</textarea>
  <div class="cnt" id="igCnt"></div>
  <label class="chk"><input type="checkbox" id="igFeed" checked> Also show the Reel on the main profile grid</label>
  <div class="acts">
   <button class="btn pri" data-act="post">Post now${acct ? ' to @' + esc(acct.username || acct.user_id) : ''}</button>
   <button class="btn" data-act="copy">Copy caption</button>
   <button class="btn" data-act="send">${onComputer(e.id) ? 'Replace video with HD master' : 'Copy HD video to computer'}</button>
   <button class="btn" data-act="reset">Reset caption</button>
  </div>
  <div class="pst" id="igPst" role="status">${note}</div></div>`;
}
function renderList(){
 const el = root.querySelector('#igList'); if (!el || !EPS.length) return;
 if (busy) return;   // don't redraw under a running post
 const keep = open && document.activeElement?.id === 'igCap';
 const list = EPS.filter(e => filter === 'all' || (filter === 'todo' ? !postedInfo(e.id) : !!postedInfo(e.id)));
 const seasons = [...new Set(list.map(e => e.season))];
 el.innerHTML = list.length ? seasons.map(s => `<h3 class="season">Season ${esc(s)}</h3><div class="eps">${list.filter(e => e.season === s).map(rowHtml).join('')}</div>`).join('') : '<p class="lead">Nothing here.</p>';
 const done = EPS.filter(e => postedInfo(e.id)).length;
 root.querySelector('#igCount').textContent = `${done} of ${EPS.length} posted`;
 count();
 if (keep){ const t = el.querySelector('#igCap'); if (t){ t.focus(); t.setSelectionRange(t.value.length, t.value.length); } }
}
function count(){
 const t = root.querySelector('#igCap'), el = root.querySelector('#igCnt'); if (!t || !el) return;
 const n = tagCount(t.value), len = [...t.value].length;
 el.textContent = `${len} / 2,200 characters · ${n} hashtag${n === 1 ? '' : 's'}`;
 el.classList.toggle('bad', len > 2200 || n > 30);
}
let note = '';
const pst = h => { note = h; const s = root.querySelector('#igPst'); if (s) s.innerHTML = h; };
const step = t => pst(`<p style="margin:0">${esc(t)}</p>`);

/* ---------- sending the HD master ---------- */
async function masterPath(e){
 // newest render wins: name-v3.mp4 > name-v2.mp4 > name.mp4
 const prefix = e.id.startsWith('v') ? 'ep' + e.id.slice(1) + '-' : e.id + '-';
 const dir = e.master.slice(0, e.master.lastIndexOf('/'));
 const ver = p => +((p.match(/-v(\d+)\.mp4$/) || [0, 1])[1]);
 let c = [];
 try {
  let cur; do { const r = await files.list({path: dir, cursor: cur}); c.push(...r.entries); cur = r.cursor; } while (cur);
  c = c.filter(f => !f.isDirectory && f.path.split('/').pop().startsWith(prefix) && f.path.endsWith('.mp4')).map(f => f.path).sort((a, b) => ver(a) - ver(b));
 } catch(x){ if (x && x.code !== 'not_found') throw x; }
 if (c.length) return c[c.length - 1];
 try { await files.read(e.master, {length: 1}); return e.master; }
 catch(x){ if (x && x.code !== 'not_found') throw x; }
 throw {message: `No video for this episode was found in the project files (${dir}).`};
}
async function sendVideo(e){
 const m = await getMcp(); if (!m) throw {code: 'not_granted'};
 let fileArgs = false; try { fileArgs = !!(await m.listTools()).fileArgs; } catch(x){}
 if (!fileArgs) throw {message: 'This view cannot hand the video to the helper. Open this page in the Claude desktop app.'};
 try { files ||= await window.claude?.use?.('files'); } catch(x){ files = null; }
 if (!files) throw {message: 'This page cannot read the project files here. Open it in the Claude desktop app, signed in to your account.'};
 step('Finding the HD video in the project files');
 const path = await masterPath(e);
 let size = Infinity, off = 0, rev = null; const chunks = [];
 while (off < size){
  step(`Reading the HD video${isFinite(size) ? ` (${Math.round(off / 1048576)} of ${Math.round(size / 1048576)} MB)` : ''}`);
  const r = await files.read(path, {offset: off, length: READ});
  if (rev && r.revision !== rev) throw {message: 'The video changed while it was being read. Try again.'};
  rev = r.revision; size = r.size; chunks.push(r.bytes); off += r.bytes.byteLength;
  if (!r.bytes.byteLength) break;
 }
 const buf = new Uint8Array(size); let p = 0; for (const c of chunks){ buf.set(c, p); p += c.byteLength; }
 const sha = [...new Uint8Array(await crypto.subtle.digest('SHA-256', buf))].map(b => b.toString(16).padStart(2, '0')).join('');
 const parts = Math.ceil(size / PART);
 for (let i = 0; i < parts; i++){
  step(`Copying the video to your computer (${i + 1} of ${parts})`);
  await call('save_video_part', {series: SERIES, episode: e.id, part: i, parts, sha256: sha,
   data_base64: {$file: {data: buf.buffer.slice(i * PART, Math.min(size, (i + 1) * PART)), name: `${SERIES}-${e.id}-part${i}.mp4`, type: 'video/mp4'}}});
 }
}
function lock(on){ busy = on; root.querySelectorAll('.panel .btn,[data-act=toggle]').forEach(b => b.disabled = on); }

root.addEventListener('input', ev => { if (ev.target.id === 'igCap' && open){ saveCaption(open.id, ev.target.value); count(); } });
root.addEventListener('click', async ev => {
 const f = ev.target.closest('.igf');
 if (f){ filter = f.dataset.f; root.querySelectorAll('.igf').forEach(x => x.setAttribute('aria-pressed', x === f)); renderList(); return; }
 const b = ev.target.closest('button'); if (!b || busy) return;
 if (b.id === 'igCheck'){ b.disabled = true; b.textContent = 'Checking…'; refresh().catch(() => {}); return; }
 const act = b.dataset.act; if (!act) return;
 if (act === 'toggle'){
  const e = EPS.find(x => x.id === b.dataset.id);
  open = open && open.id === e.id ? null : e; note = ''; renderList();
  if (open) root.querySelector('#igCap')?.focus();
  else root.querySelector(`[data-id="${CSS.escape(e.id)}"]`)?.focus();
  return;
 }
 const e = open; if (!e) return;
 const t = root.querySelector('#igCap'), text = t.value.trim();
 if (act === 'reset'){ t.value = e.caption || ''; saveCaption(e.id, t.value); count(); pst('<div class="msg ok">Caption reset to the Story Index version.</div>'); return; }
 if (act === 'copy'){
  try { await navigator.clipboard.writeText(text); pst('<div class="msg ok">Caption copied.</div>'); }
  catch(x){ t.focus(); t.select(); pst('<div class="msg warn">Copy was blocked here. The caption is selected: press Ctrl+C.</div>'); }
  return;
 }
 if (act === 'send'){
  lock(true);
  try { if (!ST) await refresh(); await sendVideo(e); pst('<div class="msg ok">The HD video is on your computer, ready to post.</div>'); }
  catch(x){ pst(`<div class="msg warn">${esc(errText(x))}</div>`); }
  finally { lock(false); refresh().catch(() => {}); }
  return;
 }
 if (act !== 'post') return;
 if (!text) return pst('<div class="msg warn">The caption is empty.</div>');
 if ([...text].length > 2200 || tagCount(text) > 30) return pst('<div class="msg warn">Instagram allows at most 2,200 characters and 30 hashtags.</div>');
 try { if (!ST){ step('Checking the helper'); await refresh(); } }
 catch(x){ return pst(`<div class="msg warn">${esc(errText(x))}</div>`); }
 const acct = ST.accounts && ST.accounts[SERIES];
 if (!acct) return pst(`<div class="msg warn">No Instagram account is set up for ${NAME} yet. See One-time setup above.</div>`);
 if (!b.classList.contains('arm')){
  b.classList.add('arm'); b.textContent = `Tap again to post to @${acct.username || acct.user_id}`;
  clearTimeout(armT); armT = setTimeout(() => { b.classList.remove('arm'); b.textContent = `Post now to @${acct.username || acct.user_id}`; }, 5000);
  return;
 }
 clearTimeout(armT);
 const feed = root.querySelector('#igFeed').checked;
 lock(true);
 try {
  if (!onComputer(e.id)){ await sendVideo(e); ST = await call('status'); }
  step('Starting the post');
  const {job_id} = await call('post_reel', {series: SERIES, episode: e.id, caption: text, share_to_feed: feed});
  const t0 = Date.now();
  for (;;){
   await new Promise(r => setTimeout(r, 4000));
   const j = await call('job_status', {job_id});
   if (j.state === 'done'){
    const link = safeLink(j.result && j.result.permalink);
    POSTED[e.id] = {at: Date.now(), permalink: link};
    if (db) db.doc('posted/' + e.id).set({at: Date.now(), permalink: link, account: String(j.result?.account || acct.username || '')}).catch(() => {});
    lock(false); try { await refresh(); } catch(x){}
    pst(`<div class="msg ok">Posted to @${esc(j.result?.account || acct.username)}.${link ? ` <a href="${esc(link)}">Open the Reel</a>` : ''}</div>`);
    return;
   }
   if (j.state === 'failed') throw {code: 'tool_error', message: j.error};
   step(j.step || 'Working');
   if (Date.now() - t0 > 20 * 60000) throw {message: 'Still working after 20 minutes. Check Instagram before trying again.'};
  }
 } catch(x){ pst(`<div class="msg warn">${esc(errText(x))}</div>`); }
 finally { if (busy) lock(false); const n = root.querySelector('[data-act=post]'); if (n) n.classList.remove('arm'); }
});

function start(){
 if (started) return; started = true;
 renderStatus();
 fetch('ig-episodes.json').then(r => r.json()).then(list => { EPS = list.filter(e => e && e.id); renderList(); })
  .catch(() => { root.querySelector('#igList').innerHTML = '<p class="lead">Could not load the episode list. Reload the page.</p>'; });
 startDb();
 refresh().catch(() => {});
}
show();
}
