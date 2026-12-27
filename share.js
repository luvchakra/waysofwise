/* One share sheet for the whole site: one warm message and three ways to send it
   (WhatsApp, the phone's own share sheet, copy). Platform-only wording, never a person's name.

   WOTW_SHARE.open({
     url: 'https://waysofwise.com/',            // link to share (or urlFor(at) below)
     title, nugget,                             // episode details; leave out for the whole site
     at: 0, urlFor: at => url,                  // optional "start at" switch for episodes
     onPass, onClose                            // after the grown-up check is answered; when the sheet closes
   })
   WOTW_SHARE.ask(then, why)                    // only the grown-up check, then runs then(); why: a line instead of WHY

   Grown-up check (WISE-18): sharing leads out of the site, to WhatsApp and other apps, so every share asks a sum first,
   the same kind as "Delete my account" (account.html). Each time, never remembered: the next tap may be a child's.
   Nothing about the check is stored or sent. The ways to share have no link in the page until it is answered.
*/
(function(){
  const SITE = 'https://waysofwise.com/', NAME = 'The Ways of the Wise';
  const mmss = s => { s = Math.floor(s || 0); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); };

  /* the one message: written the way a parent would actually say it to a friend */
  const siteMsg = () => `We've been enjoying The Ways of the Wise with the kids: short animated stories, each ending with one small lesson worth keeping. Thought you'd like it too. It's free to watch 🌱`;
  const epMsg = x => `Thought your little ones would enjoy this short story: "${x.title}"` + (x.nugget ? ` ${x.nugget}` : '') + ' 🌱';

  const WHY = 'Sharing opens other apps, so a grown-up needs to do this part.';
  let X = null, box = null, SUM = 0;
  const link = () => { const sw = box.querySelector('.ws-at input'); return X.urlFor ? X.urlFor(sw && sw.checked ? X.at : 0) : (X.url || SITE); };
  const isEp = () => !!X.title;
  /* the message starts as ours and can be edited in the sheet; every way of sending uses the edited text */
  const msg = () => box.querySelector('.m').value.trim();
  const withLink = gap => (msg() ? msg() + gap : '') + link();
  const full = () => withLink('\n');
  const grow = () => { const m = box.querySelector('.m'); m.style.height = 'auto'; m.style.height = m.scrollHeight + 'px'; };

  const css = `
.ws{position:fixed;inset:0;z-index:70;background:rgba(10,5,12,.62);display:flex;align-items:flex-end;justify-content:center}
.ws[hidden]{display:none}
.ws>div{width:min(480px,100%);max-height:92dvh;overflow:auto;background:#241a2c;color:#fff;border-radius:26px 26px 0 0;padding:16px 18px calc(20px + env(safe-area-inset-bottom));font:15px/1.4 Inter,system-ui,sans-serif;box-shadow:0 -10px 40px rgba(0,0,0,.4)}
@media(min-width:600px){.ws{align-items:center}.ws>div{border-radius:26px}}
.ws .hd{display:flex;align-items:center;gap:10px;margin-bottom:12px}
.ws .hd b{flex:1;font:800 21px/1.15 'Baloo 2',system-ui,sans-serif}
.ws .x{width:40px;height:40px;border-radius:50%;border:0;background:rgba(255,255,255,.1);color:#fff;font-size:20px;cursor:pointer}
.ws .mw{position:relative}
.ws .ed{position:absolute;right:8px;top:8px;width:36px;height:36px;border:0;border-radius:50%;background:#f3e6d3;color:#7a4a12;display:grid;place-items:center;cursor:pointer}
.ws .m:focus{outline:3px solid #f29a2e}
.ws .m{display:block;width:100%;box-sizing:border-box;border:0;resize:none;overflow:hidden;min-height:64px;margin:0;border-radius:18px;padding:14px 52px 14px 16px;background:#fff;color:#2a1600;font:15.5px/1.5 Inter,system-ui,sans-serif}
.ws .ln{font-size:13px;color:#cbbbd6;margin:8px 2px 0;word-break:break-all}
.ws .ws-at{display:flex;align-items:center;gap:8px;margin-top:10px;color:#e8dcef;font-size:14px;cursor:pointer}
.ws .ch{display:flex;justify-content:center;gap:28px;margin-top:20px}
.ws .ch a,.ws .ch button{display:flex;flex-direction:column;align-items:center;gap:6px;border:0;background:none;color:#fff;text-decoration:none;font:600 13px Inter,sans-serif;cursor:pointer;padding:0;min-width:64px}
.ws [hidden]{display:none!important}
.ws.gate{align-items:flex-start}.ws.gate>div{margin-top:12vh;margin-top:12svh;border-radius:26px;width:min(420px,calc(100% - 24px));padding-bottom:20px}
.ws .gt p{margin:0 0 14px;color:#e8dcef}
.ws .gt label{display:block;font-weight:700}
.ws .gt .q{color:#ffd166;font:800 20px 'Baloo 2',system-ui,sans-serif;white-space:nowrap}
.ws .gt input{display:block;width:100%;box-sizing:border-box;margin-top:8px;padding:12px 14px;border:2px solid #5b4a66;border-radius:14px;background:#fff;color:#2a1600;font:700 18px Inter,system-ui,sans-serif}
.ws .gt input:focus{outline:3px solid #f29a2e}
.ws .gt .er{min-height:21px;margin:8px 0 10px;color:#ffb3bf;font-size:14px}
.ws .gt .ok{display:block;width:100%;min-height:48px;border:0;border-radius:99px;background:#ffd166;color:#2a1600;font:800 17px 'Baloo 2',system-ui,sans-serif;cursor:pointer}
.ws .ch i{width:56px;height:56px;border-radius:50%;display:grid;place-items:center;font:700 22px/1 Inter,sans-serif;font-style:normal;color:#fff;box-shadow:0 3px 0 rgba(0,0,0,.25)}
.ws-toast{position:fixed;left:50%;bottom:calc(30px + env(safe-area-inset-bottom));transform:translateX(-50%);background:#fff;color:#1a1020;padding:10px 18px;border-radius:999px;font:700 15px Inter,sans-serif;z-index:80;box-shadow:0 6px 20px rgba(0,0,0,.35)}`;

  function toast(m){ const t = document.createElement('div'); t.className = 'ws-toast'; t.textContent = m; document.body.append(t); setTimeout(() => t.remove(), 2200); }
  function build(){
    const st = document.createElement('style'); st.textContent = css; document.head.append(st);
    box = document.createElement('section'); box.className = 'ws'; box.hidden = true;
    box.setAttribute('role', 'dialog'); box.setAttribute('aria-modal', 'true'); box.setAttribute('aria-label', 'Share');
    box.innerHTML = `<div><div class="hd"><b></b><button type="button" class="x" aria-label="Close">✕</button></div>
      <form class="gt" novalidate autocomplete="off"><p></p>
        <label>Grown-up check: what is <span class="q"></span>?<input inputmode="numeric" autocomplete="off" maxlength="4"></label>
        <div class="er" role="status" aria-live="polite"></div><button class="ok">Continue</button></form>
      <div class="bd"><div class="mw"><textarea class="m" rows="3" maxlength="1000" aria-label="Your message. You can edit it"></textarea><button type="button" class="ed" aria-label="Edit the message"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 20l1-4.500L16.500 4a2.100 2.100 0 013 3L8.500 19z"/><path d="M14.500 6l3 3"/></svg></button></div><div class="ln"></div>
      <label class="ws-at" hidden><input type="checkbox"><span></span></label>
      <div class="ch">
        <a class="wa" target="_blank" rel="noopener"><i style="background:#25d366">✆</i>WhatsApp</a>
        <button type="button" class="nat"><i style="background:#8e7dff">⋯</i>More apps</button>
        <a class="em" hidden><i style="background:#ea5a47">✉</i>Email</a>
        <button type="button" class="cp"><i style="background:#5b4a66">⧉</i>Copy link</button>
      </div></div></div>`;
    document.body.append(box);
    box.addEventListener('click', ev => {
      if (ev.target === box || ev.target.closest('.x')) return close();
      if (ev.target.closest('.cp')) return copy();
      if (ev.target.closest('.nat')) return native();
    });
    box.querySelector('.gt').addEventListener('submit', ev => { ev.preventDefault(); answer(); });
    box.querySelector('.m').addEventListener('input', () => { grow(); links(); });
    box.querySelector('.ed').addEventListener('click', () => { const m = box.querySelector('.m'); m.focus(); m.setSelectionRange(m.value.length, m.value.length); });
    box.querySelector('.ws-at input').addEventListener('change', links);
    /* while open, keys belong to the sheet (the player's shortcuts stay quiet); Esc closes */
    document.addEventListener('keydown', ev => { if (box.hidden) return; if (ev.key === 'Escape') close(); ev.stopImmediatePropagation(); }, true);
  }
  function links(){
    const u = link(), e = encodeURIComponent;
    box.querySelector('.ln').textContent = '🔗 ' + u;
    box.querySelector('.wa').href = 'https://wa.me/?text=' + e(full());
    box.querySelector('.em').href = 'mailto:?subject=' + e(isEp() ? X.title + ' · ' + NAME : NAME + ': stories for kids') + '&body=' + e(withLink('\n\n'));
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
  function newSum(){
    const a = 12 + Math.floor(Math.random() * 14), b = 6 + Math.floor(Math.random() * 4);   // as in account.html
    SUM = a * b; box.querySelector('.gt .q').textContent = a + ' × ' + b; box.querySelector('.gt input').value = '';
  }
  const gated = () => box.classList.contains('gate');
  function open(opts){
    if (!box) build();
    X = opts || {};
    box.classList.add('gate'); box.querySelector('.gt').hidden = false; box.querySelector('.bd').hidden = true;
    for (const c of ['.wa', '.em']) box.querySelector(c).removeAttribute('href');
    box.querySelector('.hd b').textContent = 'Ask a grown-up'; box.querySelector('.er').textContent = ''; box.querySelector('.gt p').textContent = X.why || WHY;
    newSum(); box.hidden = false; box.querySelector('.gt input').focus();
  }
  function answer(){
    const v = box.querySelector('.gt input').value.trim();
    if (!v || +v !== SUM){ newSum(); box.querySelector('.er').textContent = v ? 'Not quite. Here is a new one.' : 'Type the answer first.'; box.querySelector('.gt input').focus(); return; }
    if (X.then){ const f = X.then; close(); return f(); }   // still inside the tap, so opening an app or copying is allowed
    ways(); if (X.onPass) X.onPass();
  }
  function ways(){
    box.classList.remove('gate'); box.querySelector('.gt').hidden = true; box.querySelector('.bd').hidden = false;
    box.querySelector('.hd b').textContent = isEp() ? 'Share “' + X.title + '”' : 'Share ' + NAME;
    const at = box.querySelector('.ws-at'); at.hidden = !(X.urlFor && X.at >= 5); at.querySelector('input').checked = false; at.querySelector('span').textContent = 'Start at ' + mmss(X.at);
    /* phones get their own share sheet; computers without one get Email in its place */
    const hasNative = !!navigator.share;
    box.querySelector('.nat').hidden = !hasNative; box.querySelector('.em').hidden = hasNative;
    box.querySelector('.m').value = isEp() ? epMsg(X) : siteMsg();
    links(); grow(); box.querySelector('.x').focus();
  }
  function close(){ if (box) box.hidden = true; if (X && X.onClose) X.onClose(); }
  window.WOTW_SHARE = {open, close, ask: (then, why) => open({then, why}), refresh: () => { if (box && !box.hidden && !gated()) links(); }, message: siteMsg};
})();
