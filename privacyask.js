/* The updated privacy page (Kunal, 2026-12-29). my_account().privacy says what to show (supabase/044_privacy_answers.sql):
     ask    joined with Google only: may their name and email show in the owner's dashboard (users_list)? Until yes they stay out
     tell   joined before the change with an email: told once, on Home
     yes/no already answered: Account shows the answer and can change it
   and tickets_note (supabase/046_customer_tickets.sql): one short note, with nothing to agree to, that feedback is shared with WonderApps.
   Every answer goes through the grown-up sum in share.js, because children use the account too. Closing the card only puts
   it off until the next visit. Nothing on the site depends on the answer. */
(function(){
  const LATER = 'wotw.privacyask', WHY = 'This is about your account, so a grown-up needs to answer.';
  const TICKETS = 'What you send in Feedback / complaints is now shared, without your name or email address, with WonderApps, who run this site.';
  const LINK = '<a href="/privacy">Read the privacy page</a>';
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
      '.pask b{display:block;padding-right:36px;font:800 19px/1.25 "Baloo 2",Inter,sans-serif}.pask p{margin:6px 0 0;font-size:15px;line-height:1.5}.pask a{color:#8fe3d6}' +
      '.pask .bs{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}.pask .bs button{min-height:46px;padding:8px 20px;border:2px solid #6fd3c4;border-radius:99px;background:transparent;color:#fff;font:700 15px/1.2 Inter,system-ui,sans-serif;cursor:pointer}' +
      '.pask .x{position:absolute;top:8px;right:8px;width:44px;height:44px;border:0;border-radius:50%;background:transparent;color:inherit;font-size:18px;cursor:pointer}' +
      '.pask.acct{margin:14px 0}';
    document.head.append(s);
  }
  function card(html){ css(); const d = document.createElement('section'); d.className = 'pask'; d.setAttribute('aria-label', 'Our privacy page'); d.innerHTML = html; return d; }
  /* asks the sum, saves the answer, then says so in the card */
  function answers(d, done){
    d.querySelectorAll('[data-agree]').forEach(b => b.addEventListener('click', () => sum().then(() => window.WOTW_SHARE.ask(async () => {
      const er = d.querySelector('.er');
      try { const v = await save(b.dataset.agree === 'yes'); done(v); } catch(e){ er.textContent = 'That did not save. Please try again.'; }
    }, WHY), () => { d.querySelector('.er').textContent = 'That did not open. Please try again.'; })));
  }
  const BUTTONS = '<div class="bs"><button type="button" data-agree="yes">Yes, I agree</button><button type="button" data-agree="no">No, thank you</button></div><p class="er" role="alert"></p>';

  function home(after, a){
    const what = a && a.privacy, note = !!(a && a.tickets_note), told = () => { if (note) window.WOTW_PROG.rpc('tickets_told').catch(() => {}); };
    if (note && what !== 'tell'){   // on its own, also under the question to Google members: that one asks something, this one doesn't
      const n = card(`<b>A change to our privacy page</b><p>${TICKETS} ${LINK}</p><div class="bs"><button type="button">OK</button></div>`);
      after.insertAdjacentElement('afterend', n); n.querySelector('button').addEventListener('click', () => { n.remove(); told(); });
    }
    if (what !== 'ask' && what !== 'tell') return;
    try { if (sessionStorage.getItem(LATER)) return; } catch(e){}
    const d = card((what === 'ask'
      ? `<b>We have updated our privacy page</b><p>Do you agree to it, and to our team seeing your name and email address from Google in our private dashboard? The stories work the same either way. ${LINK}</p>${BUTTONS}`
      : `<b>We have updated our privacy page</b><p>Our team can see each account's name, email address and activity totals in our private dashboard. ${note ? TICKETS + ' ' : ''}${LINK}</p><div class="bs"><button type="button" data-ok>OK</button></div>`)
      + '<button type="button" class="x" aria-label="Ask me later">\u2715</button>');
    after.insertAdjacentElement('afterend', d);
    d.querySelector('.x').addEventListener('click', () => { d.remove(); try { sessionStorage.setItem(LATER, '1'); } catch(e){} });
    const ok = d.querySelector('[data-ok]'); if (ok) ok.addEventListener('click', () => { d.remove(); save(true).catch(() => {}); told(); });
    answers(d, v => { d.innerHTML = `<b>Thank you</b><p role="status">${v === 'yes' ? 'Your answer is saved.' : 'Our team will not see your name and email address there.'} You can change this any time on your <a href="/account">Account page</a>.</p>`; });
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
  if (hi && A && window.WOTW_GATE && window.WOTW_GATE.in) Promise.resolve((window.WOTW_FREE && window.WOTW_FREE.me) || A.account()).then(a => home(hi, a), () => {});
})();
