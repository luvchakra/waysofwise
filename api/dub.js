/* POST /api/dub {job: 'ep01-hi', n: 3, voice: 'rohan'}  (admins only, Authorization: Bearer <admin sign-in>;
   or Claude's worker, header X-Worker-Token, see api/worker.js)
   Makes one line of a dub with Sarvam Bulbul and saves it to R2 as <lang>/work/<episode>/<role>-<voice>/lNN.wav.
   The job (lines, moods, pace, pitch, voices to try) is dubs/<job>.json. The API key is the one saved on the
   admin page (Voices tab); the server asks the database for it with the admin's own sign-in, so it never
   reaches the page. GET /api/dub?job=ep01-hi lists the job for the admin page. */
const fs = require('fs'), path = require('path');
const {rpc, bearer, presign} = require('../lib/shared.js');
const {guard} = require('../lib/alert.js');
const job = id => { if (!/^[a-z0-9-]{3,40}$/.test(id || '')) return null; try { return JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'dubs', id + '.json'), 'utf8')); } catch(e){ return null; } };

module.exports = guard('dub', async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  // Either an admin's sign-in (the Voices tab) or Claude's worker token (see api/worker.js).
  const w = String(req.headers['x-worker-token'] || ''), t = w ? '' : bearer(req);
  let admin = false;
  if (w){ try { admin = w.length >= 32 && (await rpc('worker_ok', {p_token: w})) === true; } catch(e){} }
  else if (t){ try { admin = (await rpc('is_admin', {}, t)) === true; } catch(e){} }
  else return res.status(401).json({error: 'sign in first'});
  if (!admin) return res.status(403).json({error: 'admins only'});
  if (req.method === 'GET'){ const j = job(req.query.job); return j ? res.status(200).json(j) : res.status(404).json({error: 'no such job'}); }
  if (req.method !== 'POST') return res.status(405).end();
  const b = typeof req.body === 'string' ? JSON.parse(req.body || '{}') : (req.body || {});
  const j = job(b.job); if (!j) return res.status(404).json({error: 'no such job'});
  const line = j.lines.find(l => l.n === Number(b.n)); if (!line) return res.status(400).json({error: 'no such line'});
  const voice = String(b.voice || ''); if (!(j.cast[line.role] || []).includes(voice)) return res.status(400).json({error: 'voice not in this job'});
  let key = ''; try { key = w ? await rpc('worker_voice_key', {p_token: w}) : await rpc('admin_voice_key', {}, t); } catch(e){ return res.status(502).json({error: 'could not read the voice settings'}); }
  if (!key) return res.status(400).json({error: 'save the Sarvam API key first'});
  const pitch = Math.max(-0.5, Math.min(0.5, (line.pitch || 0) + ((j.role_pitch || {})[line.role] || 0)));
  const ask = body => fetch('https://api.sarvam.ai/text-to-speech', {method: 'POST', headers: {'api-subscription-key': key, 'Content-Type': 'application/json'}, body: JSON.stringify(body)});
  const base = {text: line.text, target_language_code: j.language_code, speaker: voice, model: j.model, pace: line.pace, speech_sample_rate: 24000};
  let r = await ask({...base, pitch, temperature: line.temperature}), txt = await r.text();
  // a model that does not take pitch or temperature answers 400/422: ask again with the plain settings
  if (r.status === 400 || r.status === 422){ r = await ask({...base, temperature: line.temperature}); txt = await r.text(); }
  if (r.status === 400 || r.status === 422){ r = await ask(base); txt = await r.text(); }
  if (!r.ok) return res.status(502).json({error: `Sarvam said ${r.status}: ${txt.slice(0, 300)}`});
  let audio; try { audio = Buffer.from(JSON.parse(txt).audios[0], 'base64'); } catch(e){ return res.status(502).json({error: 'unexpected answer from Sarvam'}); }
  const E = process.env, k = `${j.lang}/work/${j.episode}/${line.role}-${voice}/l${String(line.n).padStart(2, '0')}.wav`;
  const put = await fetch(presign({accountId: E.R2_ACCOUNT_ID, accessKeyId: E.R2_ACCESS_KEY_ID, secret: E.R2_SECRET_ACCESS_KEY, bucket: E.R2_BUCKET, key: k, expires: 300, method: 'PUT'}), {method: 'PUT', body: audio, headers: {'Content-Type': 'audio/wav'}});
  if (!put.ok) return res.status(502).json({error: 'could not save the audio (' + put.status + ')'});
  const listen = presign({accountId: E.R2_ACCOUNT_ID, accessKeyId: E.R2_ACCESS_KEY_ID, secret: E.R2_SECRET_ACCESS_KEY, bucket: E.R2_BUCKET, key: k, expires: 3600});
  return res.status(200).json({ok: true, key: k, bytes: audio.length, listen});
});
