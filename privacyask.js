/* The updated privacy page (the founder, 2026-12-29: "a single line", the link and the options; "without a question mark";
   "at the bottom of the page, similar to how the cookies pop-up appear"). One bar at the bottom of Home, never two; the page behind it stays usable.
   my_account() says what to show (supabase/044_privacy_answers.sql, 046_customer_tickets.sql):
     privacy ask    joined with Google only: do they agree to the updated page? Until yes, name and email stay out of the owner's list (users_list)
     privacy tell   joined before the change with an email: told once
     tickets_note   hasn't been told yet that the page says feedback is shared with WonderApps: told once
     privacy yes/no already answered: Account shows the answer in full and can change it
   The line for Google members links to the sentence on /privacy that says how a Google member's name and email are used (#google-use): the line
   itself doesn't, so keep that sentence plain. An answer goes through the grown-up sum in share.js, because children use the
   account too. Only the agree button is a yes: closing the bar puts it off until the next visit. Nothing on the site depends on the answer. */
(function(){
  const LATER = 'wotw.privacyask', WHY = 'This is about your account, so a grown-up needs to answer.';
  const LINK = '<a href="/privacy#google-use">Read the privacy page</a>';
  let asked;
  const sum = () => window.WOTW_SHARE ? Promise.resolve() : asked = asked || new Promise((ok, no) => {
    const s = document.createElement('script'); s.src = '/share.js?v=20261227a'; s.onload = ok;
    s.onerror = () => { asked = null; s.remove(); no(); }; document.head.append(s);
  });
  const save = agree => window.WOTW_PROG.rpc('answer_privacy', {agree});
  function css(){
    if (document.getElementById('pa-css')) return;
    const s = document.createElement('style'); s.id = 'pa-css';
    s.textContent = '.pask{position:relative;margin:14px var(--pad,16px);padding:18px 18px 16px;border-radius:18px;background:rgba(111,211,196,.12);border:1px solid rgba(111,211,196,.4);color:var(--ink,#f6eadb);text-align:left}' +
      '.pask b{display:block;padding-right:36px;font:800 19px/1.25 "Baloo 2",Inter,sans-serif}.pask p{margin:6px 0 0;font-size:15px;line-height:1.5}.pask .one{margin:0;padding-right:36px;font-weight:600;font-size:16px}.pask a{color:#8fe3d6}' +
      '.pask .bs{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}.pask .bs button{min-height:46px;padding:8px 20px;border:2px solid #6fd3c4;border-radius:99px;background:transparent;color:#fff;font:700 15px/1.2 Inter,system-ui,sans-serif;cursor:pointer}' +
      '.pask .x{position:absolute;top:8px;right:8px;width:44px;height:44px;border:0;border-radius:50%;background:transparent;color:inherit;font-size:18px;cursor:pointer}' +
      '.pask.acct{margin:14px 0}' +
      /* the bar: its lower part is behind the tabs of a phone; --pask, its height above them, lifts the Feedback button and the end of the page clear of it */
      '.pask.bar{position:fixed;z-index:19;left:0;right:0;bottom:0;margin:0;display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:12px 28px;padding:14px 56px calc(14px + var(--tabs) + env(safe-area-inset-bottom)) 16px;border:0;border-top:1px solid rgba(111,211,196,.4);border-radius:0;background:#33233a;box-shadow:0 -8px 28px rgba(0,0,0,.45)}' +
      '.pask.bar .one{padding:0}.pask.bar .bs{margin:0}.pask.bar .bs button{min-height:44px}.pask.bar .er{flex-basis:100%;margin:0;text-align:center}.pask.bar .er:empty{display:none}' +
      '@media(max-width:700px){.pask.bar{justify-content:flex-start;padding-right:16px}.pask.bar .one{flex:1 0 100%;padding-right:40px}.pask.bar .bs{flex:1 0 100%}.pask.bar .bs button{flex:1 1 130px;padding:8px 12px}}' +
      'body.pasked .fbk{bottom:calc(var(--tabs) + 14px + env(safe-area-inset-bottom) + var(--pask,0px))}body.pasked{padding-bottom:calc(var(--tabs) + 76px + env(safe-area-inset-bottom) + var(--pask,0px))!important}' +
      '@media(min-width:900px){.pask.bar{padding-bottom:14px;padding-left:56px}.pask.bar .x{top:calc(50% - 22px);right:16px}body.pasked .fbk{bottom:calc(24px + var(--pask,0px))}}';   // no tabs there
    document.head.append(s);
  }
  function card(html){ css(); const d = document.createElement('section'); d.className = 'pask'; d.setAttribute('aria-label', 'Our privacy page'); d.innerHTML = html; return d; }
  /* on a TV the remote starts on a button, never the agree one, and stays in the bar until it is closed (tv.js) */
  const tv = d => { if (d.isConnected && document.documentElement.classList.contains('tv')) d.querySelector('.bs button:last-child').focus(); };
  /* asks the sum, saves the answer, then says so in the card */
  function answers(d, done){
    d.querySelectorAll('[data-agree]').forEach(b => b.addEventListener('click', () => sum().then(() => { window.WOTW_SHARE.open({why: WHY, onClose: () => { if (d.matches('.bar')) setTimeout(tv, 0, d); }, then: async () => {
      const er = d.querySelector('.er');
      try { const v = await save(b.dataset.agree === 'yes'); done(v); } catch(e){ er.textContent = 'That did not save. Please try again.'; }
    }}); }, () => { d.querySelector('.er').textContent = 'That did not open. Please try again.'; })));
  }
  const BUTTONS = '<div class="bs"><button type="button" data-agree="yes">Yes, I agree</button><button type="button" data-agree="no">No, thank you</button></div><p class="er" role="alert"></p>';

  function home(a){
    const what = a && a.privacy, ask = what === 'ask', note = !!(a && a.tickets_note), told = () => { if (note) window.WOTW_PROG.rpc('tickets_told').catch(() => {}); };
    if (!ask && what !== 'tell' && !note) return;
    try { if (sessionStorage.getItem(LATER)) return; } catch(e){}
    const OK = '<div class="bs"><button type="button" data-ok>OK</button></div>';
    const d = card((ask ? `<p class="one">Please agree to our updated <a href="/privacy#google-use">privacy page</a>.</p>${BUTTONS}`
      : `<p class="one">We've updated our <a href="/privacy">privacy page</a>.</p>${OK}`)
      + '<button type="button" class="x" aria-label="Not now">\u2715</button>');
    let done = false;   // answered, so closing it is no longer "not now"
    const B = document.body, fit = new ResizeObserver(() => { const c = getComputedStyle(d); B.style.setProperty('--pask', d.offsetHeight - parseFloat(c.paddingBottom) + parseFloat(c.paddingTop) + 'px'); });
    const gone = () => { fit.disconnect(); d.remove(); B.classList.remove('pasked'); };
    const later = () => { gone(); if (!done) try { sessionStorage.setItem(LATER, '1'); } catch(e){} };
    d.classList.add('bar');
    d.addEventListener('click', e => {
      if (e.target.closest('[data-ok]')){ gone(); if (done) return; if (what === 'tell') save(true).catch(() => {}); told(); }
      else if (e.target.closest('.x')) later();
    });
    answers(d, () => { done = true; told(); d.innerHTML = `<p class="one" role="status">Saved. You can change this on your <a href="/account">Account page</a>.</p>${OK}`; tv(d); });
    B.append(d); B.classList.add('pasked'); fit.observe(d); tv(d);
  }
  /* Account: always there for someone who joined with Google, so an answer is as easy to take back as to give */
  function account(slot, a){
    if (!slot) return; slot.innerHTML = '';
    const v = a && a.privacy; if (!['ask', 'yes', 'no'].includes(v)) return;
    const d = card(`<b>Our team's private dashboard</b><p>${v === 'yes' ? 'You agreed that our team can see your name and email address there.' : 'Our team can\'t see your name and email address there.'} ${LINK}</p>` +
      (v === 'yes' ? BUTTONS.replace(/<button type="button" data-agree="yes">.*?<\/button>/, '').replace('No, thank you', 'Hide them again') : v === 'no' ? BUTTONS.replace(/<button type="button" data-agree="no">.*?<\/button>/, '') : BUTTONS));
    d.classList.add('acct'); slot.append(d); answers(d, n => account(slot, {privacy: n}));
  }
  window.WOTW_PRIVACY = {account};
  const hi = document.querySelector('main.page .hi'), A = window.WOTW_AUTH;
  if (hi && A && window.WOTW_GATE && window.WOTW_GATE.in) Promise.resolve((window.WOTW_FREE && window.WOTW_FREE.me) || A.account()).then(home, () => {});
})();
