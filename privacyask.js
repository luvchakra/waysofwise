/* The updated privacy page (the founder, 2026-12-29: "a single line", the link and the options; "a pop-up when the user opens the page",
   "without a question mark"). One pop-up on Home, never two, a <dialog> so the phone's Back button and Esc close it.
   my_account() says what to show (supabase/044_privacy_answers.sql, 046_customer_tickets.sql):
     privacy ask    joined with Google only: do they agree to the updated page? Until yes, name and email stay out of the owner's list (users_list)
     privacy tell   joined before the change with an email: told once
     tickets_note   hasn't been told yet that the page says feedback is shared with WonderApps: told once
     privacy yes/no already answered: Account shows the answer in full and can change it
   The line for Google members links to the sentence on /privacy that says how a Google member's name and email are used (#google-use): the line
   itself doesn't, so keep that sentence plain. An answer goes through the grown-up sum in share.js, because children use the
   account too. Only the agree button is a yes: closing the pop-up puts it off until the next visit. Nothing on the site depends on the answer. */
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
      '.pask.pop{position:fixed;inset:0;margin:auto;box-sizing:border-box;width:min(500px,calc(100% - 32px));height:fit-content;max-height:88vh;overflow:auto;padding:26px 22px 22px;border-radius:26px;background:#24182a;box-shadow:0 12px 48px rgba(0,0,0,.55)}.pask.pop:focus{outline:0}.pask.pop::backdrop{background:rgba(10,5,12,.65)}' +
      '.pask.pop .one{font-size:18px;line-height:1.45}.pask.pop a{white-space:nowrap}.pask.pop .bs{margin-top:20px}.pask.pop .bs button{flex:1 1 140px}.pask.pop .er:empty{display:none}';
    document.head.append(s);
  }
  function card(html, tag){ css(); const d = document.createElement(tag || 'section'); d.className = 'pask'; d.setAttribute('aria-label', 'Our privacy page'); d.innerHTML = html; return d; }
  /* opens the pop-up; a TV remote needs a button to start from, and it is never the agree one */
  function pop(d){
    if (!d.isConnected) return; if (!d.open) d.showModal();
    (document.documentElement.classList.contains('tv') ? d.querySelector('.bs button:last-child') : d).focus();
  }
  /* asks the sum, saves the answer, then says so in the card. A pop-up covers everything, so it steps aside for the sum and comes back after it */
  function answers(d, done){
    d.querySelectorAll('[data-agree]').forEach(b => b.addEventListener('click', () => sum().then(() => { if (d.open) d.close(); window.WOTW_SHARE.open({why: WHY, onClose: () => { if (d.showModal) setTimeout(pop, 0, d); }, then: async () => {
      const er = d.querySelector('.er');
      try { const v = await save(b.dataset.agree === 'yes'); done(v); } catch(e){ er.textContent = 'That did not save. Please try again.'; }
    }}); }, () => { d.querySelector('.er').textContent = 'That did not open. Please try again.'; })));
  }
  const BUTTONS = '<div class="bs"><button type="button" data-agree="yes">Yes, I agree</button><button type="button" data-agree="no">No, thank you</button></div><p class="er" role="alert"></p>';

  function home(a){
    const what = a && a.privacy, ask = what === 'ask', note = !!(a && a.tickets_note), told = () => { if (note) window.WOTW_PROG.rpc('tickets_told').catch(() => {}); };
    if (!ask && what !== 'tell' && !note || !window.HTMLDialogElement) return;
    try { if (sessionStorage.getItem(LATER)) return; } catch(e){}
    const OK = '<div class="bs"><button type="button" data-ok>OK</button></div>';
    const d = card((ask ? `<p class="one">Please agree to our updated <a href="/privacy#google-use">privacy page</a>.</p>${BUTTONS}`
      : `<p class="one">We've updated our <a href="/privacy">privacy page</a>.</p>${OK}`)
      + '<button type="button" class="x" aria-label="Not now">\u2715</button>', 'dialog');
    const outside = e => { const r = d.getBoundingClientRect(); return e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom; };
    let done = false;   // answered, so closing it is no longer "not now"
    const later = () => { d.remove(); if (!done) try { sessionStorage.setItem(LATER, '1'); } catch(e){} };
    d.classList.add('pop'); d.tabIndex = -1; d.addEventListener('cancel', later);
    d.addEventListener('click', e => {
      if (e.target.closest('[data-ok]')){ d.remove(); if (done) return; if (what === 'tell') save(true).catch(() => {}); told(); }
      else if (e.target.closest('.x') || e.target === d && outside(e)) later();   // the cross, or the dark part around it
    });
    answers(d, () => { done = true; told(); d.innerHTML = `<p class="one" role="status">Saved. You can change this on your <a href="/account">Account page</a>.</p>${OK}`; pop(d); });
    document.body.append(d); pop(d);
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
