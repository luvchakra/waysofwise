// stats: the database counts behind GET https://waysofwise.com/api/stats (api/stats.js adds the episode counts).
// The caller signs every request; the public key to check it with is this function's secret WONDERAPPS_STATS_PUBLIC_KEY
// (base64, base64url, hex or PEM). Until it is set, everyone is refused. The signature is checked here, not on Vercel,
// because this is the place that can read the database: no database key has to be stored anywhere else.
//   Authorization: Bearer <unix seconds>.<base64url Ed25519 signature of "GET /api/stats <unix seconds>">
// Answers 200 with public.site_stats() (supabase/032_site_stats.sql), or 401. Deploy with verify_jwt off.
const json = (b: unknown, status = 200) => new Response(JSON.stringify(b), { status, headers: { "Content-Type": "application/json", "Cache-Control": "no-store" } });

function serviceKey(): string {
  const k = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY");
  if (k) return k;
  try { const m = JSON.parse(Deno.env.get("SUPABASE_SECRET_KEYS") || "{}"); return m.default || Object.values(m)[0] as string || ""; } catch { return ""; }
}
const bytes = (s: string) => Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/").replace(/=+$/, "")), (c) => c.charCodeAt(0));

// The 32 key bytes, from the raw key or from the usual "SPKI" wrapping (12 fixed bytes, then the key)
function publicKey(text: string): Uint8Array | null {
  const s = text.replace(/-----[^-]+-----/g, "").replace(/\s+/g, "");
  if (/^[0-9a-f]{64}$/i.test(s)) return Uint8Array.from(s.match(/../g)!, (h) => parseInt(h, 16));
  let b: Uint8Array; try { b = bytes(s); } catch { return null; }
  if (b.length === 32) return b;
  return b.length === 44 && [...b.slice(0, 12)].join() === "48,42,48,5,6,3,43,101,112,3,33,0" ? b.slice(12) : null;
}

async function signed(header: string): Promise<boolean> {
  const raw = Deno.env.get("WONDERAPPS_STATS_PUBLIC_KEY") || "", m = /^Bearer (\d{10})\.([A-Za-z0-9_-]{86})(?:==)?$/.exec(header);
  if (!raw || !m) return false;
  const age = Date.now() / 1000 - Number(m[1]);
  if (age > 300 || age < -60) return false;   // 5 minutes old at most; a clock may run a minute fast
  const key = publicKey(raw);
  if (!key) { console.error("WONDERAPPS_STATS_PUBLIC_KEY is not an Ed25519 public key"); return false; }
  try {
    const k = await crypto.subtle.importKey("raw", key, { name: "Ed25519" }, false, ["verify"]);
    return await crypto.subtle.verify({ name: "Ed25519" }, k, bytes(m[2]), new TextEncoder().encode(`GET /api/stats ${m[1]}`));
  } catch { return false; }
}

Deno.serve(async (req: Request) => {
  if (req.method !== "GET") return json({ error: "method" }, 405);
  if (!(await signed(req.headers.get("authorization") || ""))) return json({ error: "not allowed" }, 401);
  const k = serviceKey();
  const r = await fetch(`${Deno.env.get("SUPABASE_URL")}/rest/v1/rpc/site_stats`, { method: "POST", headers: { apikey: k, Authorization: `Bearer ${k}`, "Content-Type": "application/json" }, body: "{}" });
  if (!r.ok) { console.error("site_stats", r.status, await r.text()); return json({ error: "counts unavailable" }, 502); }
  return json(await r.json());
});
