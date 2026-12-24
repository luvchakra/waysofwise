/* TV mode: the whole site with a TV remote (arrow keys, OK, Back, play/pause). config.js loads this file and tv.css only
   when the site runs inside the Android TV app (tv-app/), or on any computer after opening /?tv=1 (/?tv=0 turns it off).
   Browsing pages: the arrows move a bright highlight to the nearest tile in that direction, OK opens it.
   Player: OK plays or pauses, left and right skip 10 s, up opens the suggested stories, down opens the controls.
   Back never walks the browser history (that could loop between pages): it goes up one level, player -> the page it was
   opened from -> Home -> out of the app.
   For the app: window.wotwBack() answers true when the page used the Back press, false when the app should close;
   window.wotwRemote('playpause' | 'play' | 'pause' | 'next' | 'prev' | 'forward' | 'rewind') for the media buttons.
   The app offers window.WOTWTV.playing(bool) (keeps the screen on) and .keyboard() (opens the on-screen keyboard). */
(function(){
 'use strict';
 const D = document, H = D.documentElement, path = location.pathname.replace(/\.html$/, '').replace(/\/index$/, '/');
 const HOME = path === '/', PLAYER = path === '/season', APP = window.WOTWTV;
 H.classList.add('tv-' + (path.slice(1).replace(/\W/g, '') || 'home'));
 const $ = s => D.querySelector(s), store = (k, v) => { try { if (v === undefined) return sessionStorage.getItem(k); sessionStorage.setItem(k, v); } catch(e){} };
 const FOCUS = 'a[href],button:not([disabled]),input:not([disabled]),select,textarea';
 const seen = el => { const r = el.getBoundingClientRect(); return r.width > 1 && r.height > 1 && (!el.checkVisibility || el.checkVisibility({visibilityProperty: true})); };
 const typing = el => !!el && el.matches('input:not([type=checkbox]):not([type=radio]),textarea');
 // an open menu, sheet or dialog keeps the highlight inside it
 const LAYERS = '.lgm,.sheet.on,.drawer.on,#wotw-hint';
 const layer = () => [...D.querySelectorAll(LAYERS)].filter(seen).pop();
 const spots = root => [...(root || D).querySelectorAll(FOCUS)].filter(seen);

 function focus(el, calm){
  if (!el) return false;
  el.focus({preventScroll: true});
  el.scrollIntoView(calm === 'start' ? {block: 'nearest'} : {block: 'center', inline: 'center', behavior: calm ? 'auto' : 'smooth'});
  return true;
 }
 /* the nearest thing in a direction. Left/right stay on the same line; up/down take the nearest row, then the closest in it */
 function near(from, dir, list){
  const a = from.getBoundingClientRect(), flat = dir === 'left' || dir === 'right', mid = (a.left + a.right) / 2;
  let c = list.filter(e => e !== from && !e.contains(from) && !from.contains(e)).map(e => ({e, r: e.getBoundingClientRect()}));
  if (flat){
   c = c.filter(({r}) => Math.min(a.bottom, r.bottom) - Math.max(a.top, r.top) > Math.min(a.height, r.height) * 0.3)
    .map(x => ({...x, d: dir === 'right' ? x.r.left - a.right : a.left - x.r.right})).filter(x => x.d > -8);
   return c.sort((x, y) => x.d - y.d)[0]?.e;
  }
  c = c.map(x => ({...x, d: dir === 'down' ? x.r.top - a.bottom : a.top - x.r.bottom})).filter(x => x.d > -8);
  if (!c.length) return;
  const row = Math.min(...c.map(x => x.d)) + 40, gap = r => Math.max(0, r.left - mid, mid - r.right);
  return c.filter(x => x.d <= row).sort((x, y) => gap(x.r) - gap(y.r))[0].e;
 }
 function move(dir){
  const box = layer(), at = D.activeElement, list = spots(box);
  if (!at || at === D.body || !seen(at) || (box && !box.contains(at))) return focus((box && list[0]) || first() || list[0]);
  const to = near(at, dir, list); if (to) return focus(to);
  if (box || dir === 'left' || dir === 'right') return;
  scrollBy({top: (dir === 'down' ? 0.6 : -0.6) * innerHeight, behavior: 'smooth'});   // text pages: nothing left to select, so scroll
 }

 /* where the highlight starts: the place it was on this page before, else the page's main button */
 const start = () => HOME ? (H.classList.contains('out') ? '.hero2 .cta .si' : '#feat') : {'/account': '#email', '/library': 'main .card a, main a[href]'}[path] || '#play, main a[href]';
 const first = () => [...D.querySelectorAll(start())].find(seen) || spots($('main'))[0];
 const SPOT = 'wotw.tv.at:' + path;
 const mark = el => el.id ? '#' + CSS.escape(el.id) : el.getAttribute('href') ? `[href="${CSS.escape(el.getAttribute('href'))}"]` : '';
 let touched = false;
 function begin(){
  const was = store(SPOT), t0 = Date.now();
  (function look(){
   if (touched || (D.activeElement && D.activeElement !== D.body)) return;
   const el = was && [...D.querySelectorAll(was)].find(seen), late = Date.now() - t0 > 2500;   // the lists arrive a moment after the page
   if (el) return void focus(el, true);
   const f = first(); if (f && (!was || late)) return void focus(f, 'start');
   if (Date.now() - t0 < 10000) setTimeout(look, 120);
  })();
 }
 D.addEventListener('focusin', ev => { if (!PLAYER && !layer()){ const m = mark(ev.target); if (m) store(SPOT, m); } });
 // a story picked with the remote starts at once, and the player remembers which page to go back to
 D.addEventListener('click', ev => {
  const a = ev.target.closest && ev.target.closest('a[href]'); if (!a) return;
  const h = a.getAttribute('href'), to = !PLAYER && /^#s\d+$/.test(h) && $(h + ' .ep');   // a season chip: straight to that season's first episode
  if (to){ ev.preventDefault(); focus(to); return; }
  if (/^\/season\b/.test(new URL(a.href, location.href).pathname)){ store('wotw.play', '1'); if (!PLAYER) store('wotw.tv.from', location.pathname); }
 }, true);

 /* ---------- the player ---------- */
 const P = () => window.WOTW_PLAYER, B = () => D.body;
 const playing = () => B().classList.contains('vplay'), shown = () => B().classList.contains('tvui');
 const slideNow = () => { const p = P(), f = $('#feed'); return p && f.querySelector(`.slide[data-i="${p.cur()}"]`); };
 const atEnd = () => { const f = $('#feed'), p = P(); return !!p && p.count() > 0 && Math.round(f.scrollTop / f.clientHeight) >= p.count(); };
 const sums = () => { const q = slideNow()?.querySelector('.qz:not([hidden])'); return q && q.querySelector('button') ? q : null; };
 const inUi = () => { const a = D.activeElement; return !!a && a !== D.body && !a.matches('.tap') && seen(a); };
 let hideT = 0;
 function hide(){ if (layer() || sums() || atEnd()) return arm(); if (D.activeElement && D.activeElement !== D.body) D.activeElement.blur(); B().classList.remove('tvui'); }
 function arm(){ clearTimeout(hideT); if (playing()) hideT = setTimeout(hide, 5000); }
 function show(){ B().classList.add('tvui'); arm(); }
 const left = () => spots(slideNow()?.querySelector('.rail')), bottom = () => slideNow()?.querySelector('.ppb');
 const stories = () => spots($('#sug .row'));
 const nextStory = () => { const p = P(), l = [...D.querySelectorAll('#sug .row > a')]; return (l[p.cur() + 1] && seen(l[p.cur() + 1])) ? l[p.cur() + 1] : stories()[0]; };
 function playerKey(k){
  const p = P(); if (!p) return;
  const box = layer() || sums();
  if (box){
   show(); const list = spots(box), i = list.indexOf(D.activeElement);
   if (k === 'ok'){ if (i >= 0) list[i].click(); else focus(list[0]); }
   else if (k === 'down' || k === 'up') focus(list[i < 0 ? 0 : Math.max(0, Math.min(list.length - 1, i + (k === 'down' ? 1 : -1)))]);
   return;
  }
  if (atEnd()){
   const l = spots($('.fin-s')), i = l.indexOf(D.activeElement);
   if (k === 'up') p.go(p.count() - 1); else if (k === 'ok' && i >= 0) l[i].click(); else focus(l[0], true);
   return;
  }
  const at = D.activeElement, st = slideNow(), was = shown(); show();
  if (!inUi() || !was){
   if (k === 'ok'){ if (st?.querySelector('.nextin')) p.go(p.cur() + 1); else p.toggle(); }
   else if (k === 'left' || k === 'right') p.seekBy(k === 'left' ? -10 : 10, k === 'left' ? 'l' : 'r');
   else focus(k === 'up' ? nextStory() : bottom());
   return;
  }
  if (k === 'ok') return at.click();
  const L = left(), R = stories();
  if (L.includes(at)){
   if (k === 'right') focus(nextStory()); else if (k === 'left') return;
   else { const n = L[L.indexOf(at) + (k === 'down' ? 1 : -1)]; focus(n || (k === 'down' ? bottom() : at)); }
  } else if (R.includes(at)){
   if (k === 'left') focus(L[0] || bottom()); else if (k === 'right') return;
   else { const n = R[R.indexOf(at) + (k === 'down' ? 1 : -1)]; focus(n || (k === 'down' ? bottom() : at)); }
  } else {   // the play button and the seek bar
   if (k === 'left' || k === 'right') p.seekBy(k === 'left' ? -10 : 10, k === 'left' ? 'l' : 'r');
   else if (k === 'up') focus(L[L.length - 1] || nextStory());
   else if (at.closest('.netoff')) focus(bottom());
  }
 }
 function remote(name){
  const p = P(), m = p && p.media(); if (!m) return false;
  touched = true; show();
  if (name === 'playpause' || (name === 'play' && m.paused) || (name === 'pause' && !m.paused)) p.toggle();
  else if (name === 'next') p.go(p.cur() + 1);
  else if (name === 'prev') p.go(p.cur() - 1);
  else if (name === 'forward') p.seekBy(10, 'r');
  else if (name === 'rewind') p.seekBy(-10, 'l');
  return true;
 }
 function playerStart(){
  B().classList.add('tvui');
  $('header.top .ttl').insertAdjacentHTML('beforeend', '<p class="tvkeys"><b>OK</b> play or pause <b>&#9664; &#9654;</b> 10 seconds <b>&#9650;</b> more stories</p>');
  let was = false, menu = false, quiz = null, stuck = null;
  new MutationObserver(() => {
   const now = playing(), open = !!$('#feed .lgm'), q = sums();
   if (now !== was){ was = now; if (APP && APP.playing) APP.playing(now); show(); }
   if (menu && !open && !inUi()) focus(left().pop(), true);   // a menu closed: back to the button that opened it
   menu = open;
   if (q && q !== quiz) focus(q.querySelector('button'), true); else if (!q && quiz && !inUi()) D.activeElement?.blur?.();
   quiz = q;
   const nr = $('#feed .netoff .nrt'); if (nr && nr !== stuck){ show(); focus(nr, true); } stuck = nr;   // a story that won't load: Try again is ready for OK
  }).observe(B(), {subtree: true, childList: true, attributes: true, attributeFilter: ['class', 'hidden']});
  // the last page (season complete): its button is ready for OK
  $('#feed').addEventListener('scroll', () => { if (atEnd()){ const b = spots($('.fin-s'))[0]; if (b && D.activeElement !== b) b.focus({preventScroll: true}); } }, {passive: true});
 }

 /* ---------- Back ---------- */
 function back(){
  touched = true;
  const at = D.activeElement, box = layer();
  if (typing(at)){ at.blur(); D.activeElement === D.body && focus(at.closest('form')?.querySelector('button.go, button:not([type=button])')); return true; }
  if (box){
   if (box.matches('.lgm')) box.remove(); else if (box.matches('.sheet,.drawer')) box.classList.remove('on'); else box.querySelector('.x')?.click();
   return true;
  }
  if (PLAYER){
   if (playing() && shown() && inUi()){ hide(); return true; }
   location.replace(store('wotw.tv.from') || $('#bk')?.getAttribute('href') || '/'); return true;
  }
  if (!HOME){ location.replace('/'); return true; }
  if (scrollY > innerHeight){ focus(first()); scrollTo({top: 0, behavior: 'smooth'}); return true; }
  return false;
 }
 window.wotwBack = back; window.wotwRemote = remote;

 const DIR = {ArrowLeft: 'left', ArrowRight: 'right', ArrowUp: 'up', ArrowDown: 'down'};
 const MEDIA = {MediaPlayPause: 'playpause', MediaPlay: 'play', MediaPause: 'pause', MediaStop: 'pause', MediaTrackNext: 'next', MediaTrackPrevious: 'prev', MediaFastForward: 'forward', MediaRewind: 'rewind', ChannelUp: 'next', ChannelDown: 'prev'};
 addEventListener('keydown', ev => {
  if (ev.ctrlKey || ev.metaKey || ev.altKey) return;
  const k = ev.key, at = D.activeElement, stop = () => { ev.preventDefault(); ev.stopImmediatePropagation(); };
  if (MEDIA[k]){ if (remote(MEDIA[k])) stop(); return; }
  if (['Escape', 'GoBack', 'BrowserBack'].includes(k) || (k === 'Backspace' && !typing(at))){ stop(); back(); return; }
  if (typing(at)){
   if (k === 'Enter' && APP && APP.keyboard && !at.dataset.tvkb){ stop(); at.dataset.tvkb = '1'; APP.keyboard(); return; }   // OK on an empty box opens the keyboard; its own Enter then submits
   if (k !== 'ArrowUp' && k !== 'ArrowDown') return;
  }
  if (DIR[k]){ touched = true; stop(); if (PLAYER) playerKey(DIR[k]); else move(DIR[k]); return; }
  if (PLAYER && (k === 'Enter' || k === ' ')){ touched = true; stop(); if (!ev.repeat) playerKey('ok'); }
  else if (k === 'Enter' && ev.repeat) stop();   // holding OK must not open things twice
  else if (k === 'Enter' && at && at.matches('input[type=checkbox],input[type=radio]')){ stop(); at.click(); }   // the browser would send the form instead of ticking the box
 }, true);
 D.addEventListener('focusout', ev => { if (ev.target.dataset) delete ev.target.dataset.tvkb; });

 function ready(){ if (PLAYER) playerStart(); else begin(); }
 if (D.readyState === 'loading') D.addEventListener('DOMContentLoaded', ready); else ready();
})();
