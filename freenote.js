/* A quiet note for Pilots (free access with an end date): when the free period ends, and what members get.
   Calm on the account page all along; on the home page only in the last 7 days and for a while after it ends,
   and it can be closed (it comes back once for the last day). Uses my_account(): tier_name is set while the
   invite is active, tier_until is its end date (kept after it passes, so an ended Pilot can be told too).
   Payments aren't connected yet, so it promises no prices or dates.
   Everyone is free until 31 March 2027 (the founder, 2026-12-25): until END no Pilot is told that their free access ends sooner,
   and every [data-free] element (the small line at the bottom of pages) shows; after it they go by themselves. */
(function(){
  const DAY = 864e5, END = new Date('2027-03-31T18:30:00Z');   // the end of 31 March 2027 in India
  const now = () => Date.now() < +END;
  if (!now()){
    const gone = () => document.querySelectorAll('[data-free]').forEach(e => { e.hidden = true; });
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', gone); else gone();
  }
  const fmt = d => new Date(d).toLocaleDateString(undefined, {day: 'numeric', month: 'long'});
  const PERKS = 'Members get every story in every series, to watch or just listen, new stories as they come out, and never any ads.';
  function info(a){
    if (!a || !a.signed_in || a.is_admin || !a.tier_until) return null;
    const paid = a.membership_status === 'active' && (!a.member_until || new Date(a.member_until) > new Date());
    if (paid) return null;
    if (now() && new Date(a.tier_until) <= END) return null;
    const until = new Date(a.tier_until), left = Math.ceil((until - Date.now()) / DAY);
    if (a.tier_name && left > 0){
      const stage = left <= 1 ? 'last' : left <= 7 ? 'week' : 'later';
      const title = stage === 'last' ? (until - Date.now() < 12 * 36e5 ? 'Today is your last free day' : 'Your free access ends tomorrow')
        : stage === 'week' ? `Your free access ends in ${left} days` : `Free until ${fmt(until)}`;
      const body = stage === 'later' ? `Enjoy every story as a Pilot. ${PERKS}`
        : `On ${fmt(until)}, members-only episodes lock again. ${PERKS}`;
      return {stage, until: until.toISOString(), title, body};
    }
    if (!a.tier_name && left <= 0 && left > -30)
      return {stage: 'ended', until: until.toISOString(), title: `Your free access ended on ${fmt(until)}`,
        body: `Thank you for being a Pilot! The free episodes are still here for you. ${PERKS}`};
    return null;
  }
  function css(){
    if (document.getElementById('fn-css')) return;
    const s = document.createElement('style'); s.id = 'fn-css';
    s.textContent = '.fnote{position:relative;display:flex;gap:12px;align-items:flex-start;margin:14px 0;padding:14px 44px 14px 14px;border-radius:18px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1);color:var(--ink,#f6eadb);text-align:left}' +
      '.fnote.week,.fnote.last,.fnote.ended{background:rgba(255,209,102,.1);border-color:rgba(255,209,102,.35)}.fnote.later{padding-right:14px}' +
      '.fnote i{flex:none;font-style:normal;font-size:22px;line-height:1.2}.fnote b{display:block;font:800 16px/1.25 "Baloo 2",Inter,sans-serif;margin-bottom:3px}' +
      '.fnote p{margin:0;font-size:13.5px;line-height:1.45;color:var(--mute,#c7b3a8)}' +
      '.fnote button{position:absolute;top:8px;right:8px;width:32px;height:32px;border:0;border-radius:50%;background:transparent;color:var(--mute,#c7b3a8);font-size:18px;cursor:pointer}' +
      '.fnote button:hover{background:rgba(255,255,255,.08)}' +
      '.fnote.oncard{background:rgba(32,12,30,.4);border-color:rgba(255,255,255,.28);color:#fff;margin:14px 0 4px;padding-right:14px}.fnote.oncard p{color:rgba(255,255,255,.88)}';
    document.head.appendChild(s);
  }
  function el(n, closable){
    const esc = t => String(t).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
    const d = document.createElement('aside'); d.className = 'fnote ' + n.stage; d.setAttribute('aria-label', 'Your free access');
    d.innerHTML = `<i aria-hidden="true">${n.stage === 'ended' ? '\u{1F49B}' : '\u{1F31F}'}</i><div><b>${esc(n.title)}</b><p>${esc(n.body)}</p></div>` +
      (closable ? '<button type="button" aria-label="Close">✕</button>' : '');
    return d;
  }
  /* home and other pages: last 7 days and after it ends, closable (a closed note stays closed for that stage) */
  async function banner(after){
    const A = window.WOTW_AUTH; if (!A || !after) return;
    const me = window.WOTW_FREE.me = A.account().catch(() => null);   // privacyask.js uses the same answer
    const n = info(await me); if (!n || n.stage === 'later') return;
    const key = 'wotw.freenote.' + n.until.slice(0, 10) + '.' + n.stage;
    try { if (localStorage.getItem(key)) return; } catch(e){}
    css(); const d = el(n, true); after.insertAdjacentElement('afterend', d);
    d.querySelector('button').addEventListener('click', () => { d.remove(); try { localStorage.setItem(key, '1'); } catch(e){} });
  }
  /* account page: always, not closable */
  function card(slot, a){ if (!slot) return; slot.innerHTML = ''; const n = info(a); if (!n) return; css(); const d = el(n, false); d.classList.add('oncard'); slot.appendChild(d); }
  window.WOTW_FREE = {END, now, info, banner, card};
  // home page: under the greeting, for signed-in viewers
  const hi = document.querySelector('main.page .hi');
  if (hi && window.WOTW_GATE && window.WOTW_GATE.in) banner(hi);
})();
