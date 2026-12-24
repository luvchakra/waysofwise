/* Crash alerts for the server: guard('video', handler) wraps a function in /api. When it throws, or answers 500 or above,
   the admins get an email (supabase/functions/send-email, kind "site_error"; config.js does the same for errors in the
   browser). Only on the live site, never slower than 2.5 s, and the viewer's answer never depends on it. No personal
   details are sent: only which function, the message and the code line. The email service limits how many go out. */
const {SB_URL} = require('./shared.js');
const SEEN = new Map(); // the same problem is reported once per 10 minutes per server instance

async function report(place, message, stack){
  if (process.env.VERCEL_ENV !== 'production') return;
  const k = place + '|' + message, now = Date.now(); if (SEEN.get(k) > now) return;
  if (SEEN.size > 200) SEEN.clear();
  SEEN.set(k, now + 600000);
  const c = new AbortController(), t = setTimeout(() => c.abort(), 2500);
  try {
    await fetch(`${SB_URL}/functions/v1/send-email`, {method: 'POST', signal: c.signal, headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({kind: 'site_error', source: 'server', message: String(message).slice(0, 300), place, stack: String(stack || '').slice(0, 800)})});
  } catch(e){} finally { clearTimeout(t); }
}

function guard(name, handler){
  const place = '/api/' + name;
  return async (req, res) => {
    let code = 200, pending = null;
    const status = res.status;
    if (status) res.status = function(c){ code = c; return status.call(res, c); };
    // the report goes out before the answer: the server may be paused as soon as the answer is sent
    for (const m of ['json', 'send']){
      const answer = res[m]; if (!answer) continue;
      res[m] = function(body){
        if (code < 500 || pending) return answer.call(res, body);
        pending = report(place, `answered ${code}: ${body && body.error || (typeof body === 'string' ? body : '')}`).then(() => answer.call(res, body));
        return res;
      };
    }
    try { await handler(req, res); if (pending) await pending; }
    catch(e){
      console.error(place, e);
      await report(place, String(e && e.message || e), e && e.stack);
      if (res.headersSent) return res.end();
      pending = Promise.resolve(); // already reported: answer straight away
      res.status(500).json({error: 'something went wrong on our side'});
    }
  };
}

module.exports = {guard, report};
