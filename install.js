/* "Install app": registers the service worker and drives any element with [data-install].
   No browser lets a website install itself silently: the browser always shows its own short confirm.
   So one tap on our button goes as far as each browser allows:
   1. Chrome / Edge 158+ on computers: navigator.install() opens the browser's install dialog straight away.
   2. Other Chromium browsers (Android Chrome, Samsung, Opera, older Chrome/Edge): the saved
      beforeinstallprompt event opens the browser's install dialog (window.__bip is caught in <head>).
   3. Browsers that need manual steps (iPhone/iPad, Opera before the browser is ready, Firefox...):
      a small animated card points at exactly where to tap. If the browser becomes ready while the
      card is open, the card turns into a one-tap "Install now" button.
   Everything with [data-install-box] hides once the app is installed or opened as an app. */
(() => {
  if ('serviceWorker' in navigator) navigator.serviceWorker.register('/sw.js').catch(() => {});
  const ua = navigator.userAgent;
  const standalone = () => matchMedia('(display-mode: standalone)').matches || matchMedia('(display-mode: window-controls-overlay)').matches || navigator.standalone === true;
  const ipad = /ipad/i.test(ua) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  const ios = ipad || /iphone|ipod/i.test(ua);
  const android = /android/i.test(ua);
  const mobile = ios || android;
  const iosVer = +((ua.match(/OS (\d+)_/) || [])[1] || (ua.match(/Version\/(\d+)/) || [])[1] || 0);
  const browser = ios ? (/CriOS/.test(ua) ? 'Chrome' : /FxiOS/.test(ua) ? 'Firefox' : /EdgiOS/.test(ua) ? 'Edge' : /OPT\//.test(ua) ? 'Opera' : 'Safari')
    : /SamsungBrowser/.test(ua) ? 'Samsung Internet' : /Firefox|FxiOS/.test(ua) ? 'Firefox' : /Edg\//.test(ua) ? 'Edge'
    : /OPR\/|Opera|OPX\//.test(ua) ? 'Opera' : /Chrome\//.test(ua) ? 'Chrome' : /Safari\//.test(ua) ? 'Safari' : 'your browser';
  const webInstall = typeof navigator.install === 'function';                                   // Chrome/Edge 158+ desktop
  let ask = window.__bip || null;
  const markInstalled = () => { try { localStorage.setItem('wotw.installed', '1'); } catch {} };
  const hide = () => document.querySelectorAll('[data-install-box]').forEach(b => b.hidden = true);
  const done = () => { markInstalled(); hide(); closeHint(); };
  addEventListener('beforeinstallprompt', e => {
    e.preventDefault(); ask = window.__bip = e;
    /* the browser only offers this when the app is NOT installed, so an old "installed" note is stale */
    try { localStorage.removeItem('wotw.installed'); } catch {}
    if (!standalone()) document.querySelectorAll('[data-install-box]').forEach(b => b.hidden = false);
    armHint();
  });
  addEventListener('appinstalled', () => { ask = window.__bip = null; done(); });

  /* ---------- one tap: the browser's own install dialog ---------- */
  const viaEvent = async () => {
    const e = ask; ask = window.__bip = null;
    try { await e.prompt(); const r = await e.userChoice; if (r && r.outcome === 'accepted') done(); return true; } catch { return false; }
  };
  const go = () => {
    closeHint();
    if (webInstall){
      /* must be called straight from the tap, before any await */
      navigator.install().then(done).catch(err => {
        if (err && err.name === 'AbortError') return;                 // they pressed Cancel
        if (ask) viaEvent().then(ok => ok || hint()); else hint();
      });
      return;
    }
    if (ask) return void viaEvent().then(ok => ok || hint());
    hint();
  };

  /* ---------- compact animated hint ---------- */
  const I = {   // tiny inline icons that look like the browser's own buttons
    share: '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12M7 8l5-5 5 5"/><path d="M5 12v7a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-7"/></svg>',
    plusbox: '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="3" y="3" width="18" height="18" rx="4"/><path d="M12 8v8M8 12h8"/></svg>',
    dots: '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor"><circle cx="12" cy="5" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="12" cy="19" r="2"/></svg>',
    hdots: '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor"><circle cx="5" cy="12" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="19" cy="12" r="2"/></svg>',
    lines: '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 6h16M4 12h16M4 18h16"/></svg>',
    monitor: '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="13" rx="2"/><path d="M8 21h8M12 7v6M9 10.5l3 3 3-3"/></svg>',
    phone: '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="2" width="12" height="20" rx="3"/><path d="M12 7v6M9 10.5l3 3 3-3"/></svg>',
    check: '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',
  };
  /* where the pointer sits (the browser button we mean), and the 2-3 steps to show */
  const plan = () => {
    if (ios){
      const addHome = [I.plusbox, 'Add to Home Screen'], add = [I.check, 'Add'];
      if (ipad) return { at: 'top-right', title: 'Add to your Home Screen', steps: [[I.share, 'Share'], addHome, add] };
      if (browser === 'Safari' && iosVer >= 26) return { at: 'bottom-right', title: 'Add to your Home Screen', steps: [[I.hdots, 'Tap ⋯, then Share'], addHome, add] };
      if (browser === 'Safari') return { at: 'bottom', title: 'Add to your Home Screen', steps: [[I.share, 'Share'], addHome, add] };
      return { at: 'top-right', title: 'Add to your Home Screen', steps: [[I.share, 'Share'], addHome, add], note: `In ${browser}, Share may sit in the ⋯ menu.` };
    }
    if (android){
      if (browser === 'Samsung Internet') return { at: 'bottom-right', title: 'Install the app', steps: [[I.lines, 'Menu'], [I.plusbox, 'Add page to'], [I.phone, 'Home screen']] };
      if (browser === 'Opera') return { at: 'bottom-right', title: 'Install the app', steps: [[I.dots, 'Menu'], [I.phone, 'Add to home screen'], [I.check, 'Add']] };
      if (browser === 'Firefox') return { at: 'top-right', title: 'Install the app', steps: [[I.dots, 'Menu'], [I.phone, 'Add to Home screen'], [I.check, 'Add']] };
      return { at: 'top-right', title: 'Install the app', steps: [[I.dots, 'Menu'], [I.phone, 'Install app'], [I.check, 'Install']] };
    }
    if (browser === 'Firefox') return { at: 'none', title: 'Firefox can’t install apps', steps: [], note: 'Open waysofwise.com in Chrome, Edge or Opera and press Install app there. It takes one click.', copy: true };
    if (browser === 'Safari') return { at: 'top', title: 'Add to your Dock', steps: [[I.share, 'Share or File menu'], [I.plusbox, 'Add to Dock'], [I.check, 'Add']] };
    const menu = browser === 'Edge' ? [I.hdots, 'or ⋯ › Apps › Install'] : browser === 'Opera' ? null : [I.dots, 'or ⋮ › Cast, save and share › Install'];
    return { at: 'top-right', bar: true, title: `Install from ${browser === 'your browser' ? 'the address bar' : browser + '’s address bar'}`,
      steps: [[I.monitor, 'Click the install icon'], [I.check, 'Click Install']], note: menu ? `Can’t see it? Use the menu: ${menu[1].replace(/^or /, '')}.` : 'Can’t see the icon yet? Keep the page open a few seconds and this card turns into a one-click button.' };
  };
  const css = `#wotw-hint{position:fixed;inset:0;z-index:60;background:rgba(10,4,16,.6);font:15px/1.4 Inter,system-ui,sans-serif;animation:wh-in .2s ease-out}
#wotw-hint .c{position:fixed;width:min(340px,calc(100vw - 24px));background:#fff;color:#2a1600;border-radius:20px;padding:14px 14px 12px;box-shadow:0 12px 40px rgba(0,0,0,.45)}
#wotw-hint b.t{display:block;font:800 19px/1.2 'Baloo 2',system-ui,sans-serif;padding-right:26px;margin-bottom:10px}
#wotw-hint .x{position:absolute;top:8px;right:8px;width:30px;height:30px;border:0;border-radius:50%;background:#f3ece4;color:#2a1600;font-size:18px;line-height:30px;cursor:pointer}
#wotw-hint ol{list-style:none;margin:0;padding:0;display:flex;gap:6px;align-items:stretch}
#wotw-hint li{flex:1;display:flex;flex-direction:column;align-items:center;gap:4px;text-align:center;font-size:12.5px;font-weight:600;line-height:1.2;padding:8px 4px;border-radius:12px;background:#f7f1ea;color:#6b5546;transition:background .25s,color .25s,transform .25s}
#wotw-hint li i{display:grid;place-items:center;width:32px;height:32px;border-radius:10px;background:#fff;color:#2a1600;font-style:normal}
#wotw-hint li.on{background:#f7882f;color:#fff;transform:translateY(-2px)}
#wotw-hint li.on i{color:#f7882f}
#wotw-hint .bar{display:flex;align-items:center;gap:8px;margin:0 0 10px;padding:6px 8px 6px 12px;border-radius:999px;background:#efe9f3;color:#6b5546;font-size:13px}
#wotw-hint .bar span{flex:1;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}
#wotw-hint .bar i{display:grid;place-items:center;width:28px;height:28px;border-radius:50%;color:#fff;background:#f7882f;font-style:normal;animation:wh-ring 1.3s ease-out infinite}
#wotw-hint .bar em{font-style:normal;opacity:.55}
@keyframes wh-ring{0%{box-shadow:0 0 0 0 rgba(247,136,47,.6)}100%{box-shadow:0 0 0 10px rgba(247,136,47,0)}}
#wotw-hint p{margin:10px 0 0;font-size:13px;color:#6b5546}
#wotw-hint .go{display:none;margin-top:12px;width:100%;min-height:44px;border:0;border-radius:999px;background:#f7882f;color:#fff;font:800 17px 'Baloo 2',system-ui,sans-serif;cursor:pointer;animation:wh-pulse 1.4s ease-in-out infinite}
#wotw-hint.ready .go{display:block}
#wotw-hint.ready p{display:none}
#wotw-hint .cp{margin-top:10px;width:100%;min-height:40px;border:2px solid #f7882f;border-radius:999px;background:#fff;color:#c25f0e;font:800 15px 'Baloo 2',system-ui,sans-serif;cursor:pointer}
#wotw-hint .ptr{position:fixed;width:44px;height:44px;color:#f7882f;filter:drop-shadow(0 2px 6px rgba(0,0,0,.5));pointer-events:none}
#wotw-hint .ptr svg{width:44px;height:44px}
#wotw-hint .bar i{animation:wh-ring 1.3s ease-out infinite}
#wotw-hint[data-at=top-right] .c{top:58px;right:12px}
#wotw-hint[data-at=top-right] .ptr{top:4px;right:${mobile ? 6 : 64}px;animation:wh-up 1s ease-in-out infinite}
#wotw-hint[data-at=top] .c{top:58px;left:50%;transform:translateX(-50%)}
#wotw-hint[data-at=top] .ptr{top:4px;left:calc(50% - 22px);animation:wh-up 1s ease-in-out infinite}
#wotw-hint[data-at=bottom] .c,#wotw-hint[data-at=bottom-right] .c{bottom:calc(64px + env(safe-area-inset-bottom));left:50%;transform:translateX(-50%)}
#wotw-hint[data-at=bottom] .ptr{bottom:calc(6px + env(safe-area-inset-bottom));left:calc(50% - 22px);animation:wh-down 1s ease-in-out infinite}
#wotw-hint[data-at=bottom-right] .ptr{bottom:calc(6px + env(safe-area-inset-bottom));right:10px;animation:wh-down 1s ease-in-out infinite}
#wotw-hint[data-at=none] .c{top:50%;left:50%;transform:translate(-50%,-50%)}
#wotw-hint[data-at=none] .ptr,#wotw-hint.ready .ptr{display:none}
@keyframes wh-up{50%{transform:translateY(-10px)}}
@keyframes wh-down{0%,100%{transform:rotate(180deg)}50%{transform:rotate(180deg) translateY(-10px)}}
@keyframes wh-pulse{50%{box-shadow:0 0 0 8px rgba(247,136,47,.2)}}
@keyframes wh-in{from{opacity:0}}
@media (prefers-reduced-motion:reduce){#wotw-hint .ptr,#wotw-hint .go,#wotw-hint .bar i{animation:none!important}}`;
  let timer = 0;
  function closeHint(){ clearInterval(timer); document.getElementById('wotw-hint')?.remove(); }
  function armHint(){ const d = document.getElementById('wotw-hint'); if (d && ask) d.classList.add('ready'); }
  function hint(){
    closeHint();
    if (!document.getElementById('wotw-hint-css')){ const s = document.createElement('style'); s.id = 'wotw-hint-css'; s.textContent = css; document.head.append(s); }
    const p = plan();
    const d = document.createElement('div'); d.id = 'wotw-hint'; d.dataset.at = p.at;
    d.setAttribute('role', 'dialog'); d.setAttribute('aria-label', p.title);
    d.innerHTML = `<div class="ptr" aria-hidden="true"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2l7 9h-4.5v9h-5v-9H5z" stroke="#fff" stroke-width="1.2" stroke-linejoin="round"/></svg></div>
<div class="c"><button type="button" class="x" aria-label="Close">×</button><b class="t">${p.title}</b>
${p.bar ? `<div class="bar" aria-hidden="true">🔒<span>${location.host}</span><i>${I.monitor}</i><em>☆</em></div>` : ''}
${p.steps.length ? '<ol>' + p.steps.map(([ic, tx]) => `<li><i>${ic}</i>${tx}</li>`).join('') + '</ol>' : ''}
${p.note ? `<p>${p.note}</p>` : ''}${p.copy ? '<button type="button" class="cp">Copy link</button>' : ''}
<button type="button" class="go">Install now</button></div>`;
    d.onclick = e => {
      const t = e.target.closest('button');
      if (e.target === d || (t && t.classList.contains('x'))) return closeHint();
      if (t && t.classList.contains('go')) return go();
      if (t && t.classList.contains('cp')) navigator.clipboard?.writeText(location.origin + '/').then(() => { t.textContent = 'Link copied'; }).catch(() => {});
    };
    addEventListener('keydown', function esc(e){ if (e.key === 'Escape'){ closeHint(); removeEventListener('keydown', esc); } });
    document.body.append(d);
    armHint();
    /* light up each step in turn, so the eye follows the order */
    const lis = d.querySelectorAll('li'); let n = 0;
    const tick = () => { lis.forEach((l, i) => l.classList.toggle('on', i === n)); n = (n + 1) % Math.max(lis.length, 1); };
    if (lis.length){ tick(); timer = setInterval(tick, 1300); }
  }

  const init = () => {
    if (standalone()){ markInstalled(); return hide(); }
    let known = false; try { if (ask) localStorage.removeItem('wotw.installed'); known = localStorage.getItem('wotw.installed') === '1'; } catch {}
    document.querySelectorAll('[data-install-box]').forEach(b => {
      /* already installed on this browser: drop the big banner, keep small links for a reinstall */
      b.hidden = known && b.tagName !== 'BUTTON' && b.tagName !== 'A';
    });
    document.querySelectorAll('[data-install]').forEach(b => b.onclick = go);
    /* Chromium on Android and Windows can tell us when this app is already installed */
    if (navigator.getInstalledRelatedApps) navigator.getInstalledRelatedApps().then(l => { if (l && l.length){ markInstalled(); hide(); } }).catch(() => {});
  };
  window.wotwInstallHint = hint;   // handy for testing the card in any browser
  document.readyState === 'loading' ? document.addEventListener('DOMContentLoaded', init) : init();
})();
