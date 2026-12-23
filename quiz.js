/* Sums the children answer while an episode plays (The Ways of Numbers from episode 2).
   An episode lists its sums in its series JSON: "quiz": [{"t0", "t1", "ans", "q", "opts"}].
     t0  every choice is on screen (seconds into the video)      t1  where the video shows the right answer
   The video itself waits 10 seconds with "Waiting for your answer..." (so a downloaded Reel works on its own).
   Here, between t0 and t1, three tap targets sit exactly over the choices A, B, C drawn in the picture
   (QUIZ_BOX, fractions of the 1080x1920 frame; they must match the video's own layout).
   A tap jumps straight to t1 and says right or wrong; a right answer gets applause and confetti.
   Seeking back before a sum lets the child answer it again. Nothing is stored or sent anywhere. */
(function(){
 'use strict';
 const QUIZ_BOX = [[160 / 1080, 638 / 1920, 864 / 1080, 742 / 1920],
                   [160 / 1080, 760 / 1920, 864 / 1080, 864 / 1920],
                   [160 / 1080, 882 / 1920, 864 / 1080, 986 / 1920]];
 const L = 'ABC';
 const css = `
.qz{position:absolute;z-index:3;pointer-events:none}
.qz button{position:absolute;pointer-events:auto;border:0;border-radius:999px;background:transparent;cursor:pointer;
 box-shadow:0 0 0 3px rgba(255,211,74,.95),0 0 18px 4px rgba(255,211,74,.55);animation:qzp 1.3s ease-in-out infinite;
 font:700 clamp(14px,4.2vw,20px)/1.1 Kalam,Inter,system-ui,sans-serif;color:transparent;-webkit-tap-highlight-color:transparent}
.qz button:active{transform:scale(.97)}
.aonly .qz button{background:#fff6e2;color:#2a1a10;text-align:left;padding-left:12%}
.qz .qzh{position:absolute;left:0;right:0;text-align:center;font:700 clamp(12px,3.4vw,16px)/1.2 Inter,system-ui,sans-serif;
 color:#ffe9a0;text-shadow:0 2px 6px #000}
@keyframes qzp{0%,100%{box-shadow:0 0 0 3px rgba(255,211,74,.95),0 0 10px 2px rgba(255,211,74,.4)}50%{box-shadow:0 0 0 4px #ffd34a,0 0 26px 8px rgba(255,211,74,.7)}}
.qzf{position:absolute;z-index:4;left:50%;top:36%;transform:translate(-50%,-50%) scale(.6);opacity:0;pointer-events:none;
 padding:16px 26px;border-radius:22px;text-align:center;max-width:78%;box-shadow:0 12px 34px rgba(0,0,0,.5);
 font:800 clamp(20px,6vw,30px)/1.2 Inter,system-ui,sans-serif;transition:transform .35s cubic-bezier(.2,1.6,.4,1),opacity .3s}
.qzf small{display:block;margin-top:6px;font:600 clamp(13px,3.6vw,17px)/1.35 Inter,system-ui,sans-serif}
.qzf.on{opacity:1;transform:translate(-50%,-50%) scale(1)}
.qzf.ok{background:#2f9e55;color:#fff}
.qzf.no{background:#24151f;color:#fff6ea;border:2px solid rgba(240,169,72,.7)}
.qzc{position:absolute;inset:0;z-index:4;pointer-events:none;width:100%;height:100%}`;
 let styled = false;
 function style(){ if (styled) return; styled = true; const s = document.createElement('style'); s.textContent = css; document.head.appendChild(s); }

 // the picture inside the stage (the video is letterboxed: object-fit contain, 9:16)
 function picture(st){
  const w = st.clientWidth, h = st.clientHeight, pw = Math.min(w, h * 9 / 16), ph = pw * 16 / 9;
  return {x: (w - pw) / 2, y: (h - ph) / 2, w: pw, h: ph};
 }

 let AC = null;
 function ctx(){ try { AC = AC || new (window.AudioContext || window.webkitAudioContext)(); if (AC.state === 'suspended') AC.resume(); return AC; } catch(e){ return null; } }
 function tone(a, f, t, d, g){ const o = a.createOscillator(), v = a.createGain(); o.type = 'triangle'; o.frequency.value = f; v.gain.setValueAtTime(0, t); v.gain.linearRampToValueAtTime(g, t + 0.01); v.gain.exponentialRampToValueAtTime(0.0001, t + d); o.connect(v).connect(a.destination); o.start(t); o.stop(t + d + 0.05); }
 // applause: many short claps (filtered noise bursts) over two seconds, with a bright little "tada"
 function applause(){
  const a = ctx(); if (!a) return; const t = a.currentTime + 0.02, sr = a.sampleRate, n = Math.floor(sr * 2.4);
  const b = a.createBuffer(1, n, sr), x = b.getChannelData(0);
  for (let k = 0; k < 70; k++){
   const at = Math.floor((Math.random() * 1.9 + Math.random() * 0.2) * sr), len = Math.floor(sr * 0.05), g = 0.25 + Math.random() * 0.35;
   for (let i = 0; i < len && at + i < n; i++) x[at + i] += (Math.random() * 2 - 1) * g * Math.exp(-i / (sr * 0.012));
  }
  for (let i = 0; i < n; i++) x[i] *= Math.min(1, (n - i) / (sr * 0.6));
  const s = a.createBufferSource(), bp = a.createBiquadFilter(), v = a.createGain();
  bp.type = 'bandpass'; bp.frequency.value = 1800; bp.Q.value = 0.6; v.gain.value = 0.5;
  s.buffer = b; s.connect(bp).connect(v).connect(a.destination); s.start(t);
  [523.25, 659.25, 783.99, 1046.5].forEach((f, i) => tone(a, f, t + i * 0.08, 0.9, 0.12));
 }
 function softNo(){ const a = ctx(); if (!a) return; const t = a.currentTime + 0.02; tone(a, 392, t, 0.35, 0.1); tone(a, 330, t + 0.22, 0.5, 0.1); }

 function confetti(st){
  const c = document.createElement('canvas'); c.className = 'qzc'; st.appendChild(c);
  const r = st.getBoundingClientRect(), dpr = Math.min(2, window.devicePixelRatio || 1);
  c.width = r.width * dpr; c.height = r.height * dpr; const g = c.getContext('2d'); g.scale(dpr, dpr);
  const cols = ['#ffd34a', '#46c36a', '#3a9ad9', '#e2463c', '#c95bc2', '#ff9f6b'];
  const P = Array.from({length: 140}, () => ({x: r.width / 2 + (Math.random() - 0.5) * 60, y: r.height * 0.36, vx: (Math.random() - 0.5) * 9,
   vy: -4 - Math.random() * 9, s: 5 + Math.random() * 6, a: Math.random() * 6, va: (Math.random() - 0.5) * 0.4, c: cols[Math.floor(Math.random() * cols.length)]}));
  const t0 = performance.now();
  (function f(now){
   const el = (now - t0) / 1000; g.clearRect(0, 0, r.width, r.height);
   for (const p of P){ p.vy += 0.28; p.vx *= 0.99; p.x += p.vx; p.y += p.vy; p.a += p.va;
    g.save(); g.globalAlpha = Math.max(0, 1 - Math.max(0, el - 1.8) / 0.8); g.translate(p.x, p.y); g.rotate(p.a); g.fillStyle = p.c; g.fillRect(-p.s / 2, -p.s / 4, p.s, p.s / 2); g.restore(); }
   if (el < 2.6 && c.isConnected) requestAnimationFrame(f); else c.remove();
  })(t0);
 }

 function feedback(st, right, q){
  st.querySelectorAll('.qzf').forEach(n => n.remove());
  const f = document.createElement('div'); f.className = 'qzf ' + (right ? 'ok' : 'no'); f.setAttribute('role', 'status');
  const opt = (q.opts && q.opts[q.ans]) ? ` (${q.opts[q.ans]})` : '';
  f.innerHTML = right ? '&#127881; Shabash! That\'s right!<small>Well done, you solved it!</small>'
                      : `Good try!<small>The right answer is ${L[q.ans]}${opt}. Let's see why.</small>`;
  f.querySelector('small').textContent = right ? 'Well done, you solved it!' : `The right answer is ${L[q.ans]}${opt}. Let's see why.`;
  st.appendChild(f); requestAnimationFrame(() => f.classList.add('on'));
  setTimeout(() => { f.classList.remove('on'); setTimeout(() => f.remove(), 400); }, right ? 2600 : 3200);
 }

 function attach(st, v, e){
  const Q = (e && Array.isArray(e.quiz)) ? e.quiz.filter(q => q && q.t1 > q.t0) : [];
  st.querySelectorAll('.qz,.qzf,.qzc').forEach(n => n.remove());
  if (!Q.length) return;
  style();
  const done = Q.map(() => false);
  let shown = -1;
  const box = document.createElement('div'); box.className = 'qz'; box.hidden = true; st.appendChild(box);
  const place = () => { const p = picture(st); Object.assign(box.style, {left: p.x + 'px', top: p.y + 'px', width: p.w + 'px', height: p.h + 'px'}); };
  const show = i => {
   shown = i; box.innerHTML = ''; place();
   const q = Q[i];
   QUIZ_BOX.forEach((b, j) => {
    const btn = document.createElement('button'); btn.type = 'button';
    btn.style.left = b[0] * 100 + '%'; btn.style.top = b[1] * 100 + '%'; btn.style.width = (b[2] - b[0]) * 100 + '%'; btn.style.height = (b[3] - b[1]) * 100 + '%';
    const label = (q.opts && q.opts[j]) || '';
    btn.textContent = L[j] + '   ' + label; btn.setAttribute('aria-label', `Answer ${L[j]}${label ? ': ' + label : ''}`);
    btn.addEventListener('click', ev => { ev.stopPropagation(); answer(i, j); });
    box.appendChild(btn);
   });
   const h = document.createElement('div'); h.className = 'qzh'; h.textContent = document.documentElement.classList.contains('tv') ? 'Pick with the arrows, then press OK' : 'Tap your answer!';
   h.style.top = (1128 / 1920 * 100) + '%'; box.appendChild(h);
   box.hidden = false;
  };
  const hide = () => { if (shown < 0) return; shown = -1; box.hidden = true; box.innerHTML = ''; };
  const answer = (i, j) => {
   if (done[i]) return; done[i] = true; hide();
   const q = Q[i], right = j === q.ans;
   feedback(st, right, q);
   if (!v.muted) (right ? applause : softNo)();
   if (right) confetti(st);
   try { v.currentTime = q.t1 + 0.05; } catch(err){}
   if (v.paused) v.play().catch(() => {});
  };
  const tick = () => {
   if (!v.isConnected){ box.remove(); return; }
   const t = v.currentTime;
   Q.forEach((q, i) => { if (t < q.t0 - 0.5) done[i] = false; });   // went back before the sum: it can be answered again
   const i = Q.findIndex((q, k) => !done[k] && t >= q.t0 && t < q.t1 - 0.1);
   if (i !== shown){ if (i < 0) hide(); else show(i); }
  };
  v.addEventListener('timeupdate', tick); v.addEventListener('seeked', tick);
  window.addEventListener('resize', () => { if (shown >= 0) place(); });
 }
 window.WOTW_QUIZ = {attach, QUIZ_BOX};
})();
