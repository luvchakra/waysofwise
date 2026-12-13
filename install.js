/* "Install app": registers the service worker and drives any element with [data-install].
   Android / desktop Chrome: one tap opens the browser's install prompt.
   iPhone / iPad: shows a short "Share, then Add to Home Screen" hint.
   Everything with [data-install-box] hides once the app is installed or opened as an app. */
(() => {
  if ('serviceWorker' in navigator) addEventListener('load', () => navigator.serviceWorker.register('/sw.js').catch(() => {}));
  const standalone = () => matchMedia('(display-mode: standalone)').matches || navigator.standalone === true;
  const ios = /iphone|ipad|ipod/i.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  let ask = null;
  const hide = () => document.querySelectorAll('[data-install-box]').forEach(b => b.hidden = true);
  addEventListener('beforeinstallprompt', e => { e.preventDefault(); ask = e; });
  addEventListener('appinstalled', () => { ask = null; try { localStorage.setItem('wotw.installed', '1'); } catch {} hide(); });
  const hint = html => {
    document.getElementById('wotw-hint')?.remove();
    const d = document.createElement('div'); d.id = 'wotw-hint'; d.setAttribute('role', 'dialog');
    d.style.cssText = 'position:fixed;inset:0;z-index:60;background:rgba(0,0,0,.55);display:flex;align-items:flex-end;justify-content:center;padding:16px';
    d.innerHTML = `<div style="background:#fff;color:#2a1600;border-radius:24px;padding:20px 20px 16px;max-width:420px;width:100%;font:16px/1.45 Inter,system-ui,sans-serif;box-shadow:0 10px 40px rgba(0,0,0,.4);margin-bottom:env(safe-area-inset-bottom)"><b style="display:block;font:800 22px/1.2 'Baloo 2',system-ui,sans-serif;margin-bottom:8px">Add us to your home screen</b>${html}<button type="button" style="margin-top:14px;width:100%;min-height:46px;border:0;border-radius:999px;background:#f7882f;color:#fff;font:800 17px 'Baloo 2',system-ui,sans-serif;cursor:pointer">Got it</button></div>`;
    d.onclick = e => { if (e.target === d || e.target.tagName === 'BUTTON') d.remove(); };
    document.body.append(d);
  };
  const go = async () => {
    if (ask){ ask.prompt(); const r = await ask.userChoice.catch(() => ({})); ask = null; if (r.outcome === 'accepted') hide(); return; }
    if (ios) return hint('<ol style="margin:0;padding-left:20px"><li>Tap the <b>Share</b> button <span aria-hidden="true">(the square with an arrow ↑)</span> in Safari.</li><li>Scroll down and tap <b>Add to Home Screen</b>.</li><li>Tap <b>Add</b>. Whisker will be waiting on your home screen!</li></ol>');
    hint('<ol style="margin:0;padding-left:20px"><li>Open your browser menu <span aria-hidden="true">(⋮ at the top right)</span>.</li><li>Tap <b>Install app</b> or <b>Add to Home screen</b>.</li></ol>');
  };
  const init = () => {
    if (standalone()) return hide();
    document.querySelectorAll('[data-install-box]').forEach(b => b.hidden = false);
    document.querySelectorAll('[data-install]').forEach(b => b.onclick = go);
  };
  document.readyState === 'loading' ? document.addEventListener('DOMContentLoaded', init) : init();
})();
