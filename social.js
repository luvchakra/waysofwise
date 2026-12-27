/* The Ways of the Wise on social media: the one list of our accounts. A new account is added to LIST and nowhere else on the
   site (docs/rules/site.md, "Our social accounts"). Fills every <... data-social> on the pages for grown-ups: the landing
   page's footer, /parents, /privacy, /terms and the "not found" page. Never load it on a page with stories.
   A tap asks the grown-up check of share.js first, because the link leads out of the site, where a child may have tapped.
   Our own site only: nothing is loaded from, or sent to, Instagram or YouTube until a grown-up goes there. */
(function(){
  const LIST = [
    {name: 'Instagram', at: '@thewaysofwise', url: 'https://www.instagram.com/thewaysofwise/',
      icon: '<g fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5.5"/><circle cx="12" cy="12" r="4.2"/></g><circle cx="17.2" cy="6.8" r="1.4" fill="currentColor"/>'},
    {name: 'YouTube', at: '@waysofwise', url: 'https://www.youtube.com/@waysofwise',
      icon: '<path fill="currentColor" fill-rule="evenodd" d="M6 4.500h12a4.500 4.500 0 014.500 4.500v6a4.500 4.500 0 01-4.500 4.500H6A4.500 4.500 0 011.500 15V9A4.500 4.500 0 016 4.500zM10 8.500v7l6-3.500z"/>'}
  ];
  try { if (localStorage.getItem('wotw.tv') === '1') return; } catch(e){}   // a TV never opens another site

  const st = document.createElement('style');
  st.textContent = `[data-social]{display:flex;flex-wrap:wrap;gap:10px}
[data-social] a{display:inline-flex;align-items:center;gap:8px;min-height:44px;box-sizing:border-box;padding:8px 16px 8px 13px;border-radius:99px;background:rgba(255,255,255,.09);color:#fff;font:700 15px/1.2 Inter,system-ui,sans-serif;text-decoration:none}
[data-social] a:hover{background:rgba(255,255,255,.17);text-decoration:none}
.legal-foot [data-social]{flex-basis:100%}`;
  document.head.append(st);

  /* share.js is only fetched when somebody taps, on the pages that don't have it already */
  let asked;
  const check = () => window.WOTW_SHARE ? Promise.resolve() : asked = asked || new Promise((ok, no) => {
    const s = document.createElement('script'); s.src = '/share.js?v=20261227a'; s.onload = ok;
    s.onerror = () => { asked = null; s.remove(); no(); }; document.head.append(s);
  });
  function go(ev){
    ev.preventDefault(); const url = ev.currentTarget.href;
    check().then(() => window.WOTW_SHARE.ask(() => window.open(url, '_blank', 'noopener'), 'This opens another website, so a grown-up needs to do this part.'), () => {});
  }
  document.querySelectorAll('[data-social]').forEach(box => {
    for (const x of LIST){
      const a = document.createElement('a'); a.href = x.url; a.target = '_blank'; a.rel = 'me noopener';
      a.title = x.at; a.setAttribute('aria-label', `${x.name}, ${x.at}`);
      a.innerHTML = `<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true">${x.icon}</svg><span>${x.name}</span>`;
      a.addEventListener('click', go); a.addEventListener('auxclick', ev => { if (ev.button === 1) go(ev); });
      box.append(a);
    }
  });
})();
