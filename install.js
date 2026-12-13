/* "Install app": registers the service worker and drives any element with [data-install].
   Chrome, Edge, Samsung Internet (Android and desktop): one tap opens the browser's own install dialog.
   The install event is caught by a tiny inline script in <head> (window.__bip) so it is never missed,
   and if it has not arrived yet when the button is tapped we wait a few seconds for it.
   iPhone / iPad, Firefox and others without one-tap install: a short hint that names the browser.
   Everything with [data-install-box] hides once the app is installed or opened as an app. */
(() => {
  if ('serviceWorker' in navigator) navigator.serviceWorker.register('/sw.js').catch(() => {});
  const ua = navigator.userAgent;
  const standalone = () => matchMedia('(display-mode: standalone)').matches || navigator.standalone === true;
  const ios = /iphone|ipad|ipod/i.test(ua) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  const android = /android/i.test(ua);
  const browser = ios ? (/CriOS/.test(ua) ? 'Chrome' : /FxiOS/.test(ua) ? 'Firefox' : /EdgiOS/.test(ua) ? 'Edge' : 'Safari')
    : /SamsungBrowser/.test(ua) ? 'Samsung Internet' : /Firefox|FxiOS/.test(ua) ? 'Firefox' : /Edg\//.test(ua) ? 'Edge'
    : /OPR\/|Opera/.test(ua) ? 'Opera' : /Chrome\//.test(ua) ? 'Chrome' : /Safari\//.test(ua) ? 'Safari' : 'your browser';
  const oneTap = 'BeforeInstallPromptEvent' in window || 'onbeforeinstallprompt' in window;   // Chromium browsers
  let ask = window.__bip || null, waiters = [];
  const hide = () => document.querySelectorAll('[data-install-box]').forEach(b => b.hidden = true);
  addEventListener('beforeinstallprompt', e => { e.preventDefault(); ask = window.__bip = e; waiters.splice(0).forEach(f => f(e)); });
  addEventListener('appinstalled', () => { ask = window.__bip = null; try { localStorage.setItem('wotw.installed', '1'); } catch {} hide(); });
  const waitForAsk = ms => ask ? Promise.resolve(ask) : new Promise(res => { waiters.push(res); setTimeout(() => res(null), ms); });
  const sheet = (title, html) => {
    document.getElementById('wotw-hint')?.remove();
    const d = document.createElement('div'); d.id = 'wotw-hint'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-label', title);
    d.style.cssText = 'position:fixed;inset:0;z-index:60;background:rgba(0,0,0,.55);display:flex;align-items:flex-end;justify-content:center;padding:16px';
    d.innerHTML = `<div style="background:#fff;color:#2a1600;border-radius:24px;padding:20px 20px 16px;max-width:420px;width:100%;font:16px/1.45 Inter,system-ui,sans-serif;box-shadow:0 10px 40px rgba(0,0,0,.4);margin-bottom:env(safe-area-inset-bottom)"><b style="display:block;font:800 22px/1.2 'Baloo 2',system-ui,sans-serif;margin-bottom:8px">${title}</b>${html}<button type="button" style="margin-top:14px;width:100%;min-height:46px;border:0;border-radius:999px;background:#f7882f;color:#fff;font:800 17px 'Baloo 2',system-ui,sans-serif;cursor:pointer">Got it</button></div>`;
    d.onclick = e => { if (e.target === d || e.target.tagName === 'BUTTON') d.remove(); };
    document.body.append(d);
  };
  const steps = a => '<ol style="margin:0;padding-left:20px">' + a.map(s => `<li>${s}</li>`).join('') + '</ol>';
  const manual = () => {
    if (ios && browser === 'Safari') return sheet('Add us to your home screen', '<p style="margin:0 0 8px">iPhone and iPad don\'t allow one-tap installs, so it takes three quick taps in Safari:</p>' + steps(['Tap the <b>Share</b> button (the square with an arrow ↑).', 'Scroll down and tap <b>Add to Home Screen</b>.', 'Tap <b>Add</b>. Whisker will be waiting on your home screen!']));
    if (ios) return sheet('Add us to your home screen', `<p style="margin:0 0 8px">On iPhone and iPad, ${browser} can add the app too:</p>` + steps(['Tap the <b>Share</b> button (↑).', 'Tap <b>Add to Home Screen</b>, then <b>Add</b>.']));
    if (oneTap) return sheet('Almost there', `<p style="margin:0 0 8px">${browser} isn't offering the install yet. This usually means the app is <b>already on your home screen</b>, or the install was closed a moment ago.</p>` + steps([`Look for <b>The Ways of the Wise</b> on your home screen${android ? '' : ' or in your apps'}.`, android ? `Not there? Tap ${browser} menu <b>⋮</b> and choose <b>Install app</b>.` : `Not there? Click the install icon <b>⊕</b> at the right of the address bar.`]));
    if (browser === 'Firefox' && android) return sheet('Add us to your home screen', steps(['Tap the Firefox menu <b>⋮</b>.', 'Tap <b>Install</b> (or <b>Add to Home screen</b>).']));
    if (browser === 'Safari') return sheet('Add us to your Dock', steps(['In Safari, open the <b>File</b> menu (or the Share button).', 'Choose <b>Add to Dock</b>.']));
    sheet('Add us to your home screen', `<p style="margin:0">${browser} can't install apps in one tap. Open this page in <b>Chrome</b> or <b>Edge</b> and tap <b>Install app</b> again.</p>`);
  };
  const go = async ev => {
    const btn = ev && ev.currentTarget, label = btn && btn.textContent;
    if (!ask && oneTap && btn){ btn.disabled = true; btn.textContent = 'Getting ready…'; }
    const e = oneTap ? await waitForAsk(4000) : null;
    if (btn){ btn.disabled = false; btn.textContent = label; }
    if (!e) return manual();
    ask = window.__bip = null;
    try { e.prompt(); const r = await e.userChoice; if (r && r.outcome === 'accepted') hide(); } catch { manual(); }
  };
  const init = () => {
    if (standalone()) return hide();
    document.querySelectorAll('[data-install-box]').forEach(b => b.hidden = false);
    document.querySelectorAll('[data-install]').forEach(b => b.onclick = go);
    /* Chrome on Android can tell us when the app is already installed */
    if (navigator.getInstalledRelatedApps) navigator.getInstalledRelatedApps().then(l => { if (l && l.length) hide(); }).catch(() => {});
  };
  document.readyState === 'loading' ? document.addEventListener('DOMContentLoaded', init) : init();
})();
