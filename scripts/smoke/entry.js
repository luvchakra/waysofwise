/* Gets the checks past Vercel's sign-in, which every address of a build has except the live and test site's own.
   Vercel lets our release workflow in by the identity GitHub signs for that run (Vercel: Deployment Protection → Trusted
   Sources), so no key is stored anywhere. The pass lasts minutes, is never printed, and goes to the checked site only. */
const base = require('@playwright/test');
const {ACTIONS_ID_TOKEN_REQUEST_URL: ASK, ACTIONS_ID_TOKEN_REQUEST_TOKEN: WITH, SMOKE_URL} = process.env;
const site = new URL(SMOKE_URL).origin, closed = /-ways-of-wise\.vercel\.app$/.test(new URL(SMOKE_URL).hostname);
let pass = '', until = 0;

async function entry(){
  if (!closed || !ASK) return {};
  if (Date.now() > until){
    const r = await fetch(`${ASK}&audience=${encodeURIComponent('https://github.com/luvchakra')}`, {headers: {Authorization: `Bearer ${WITH}`}});
    if (!r.ok) throw new Error(`GitHub gave no identity token (${r.status})`);
    pass = (await r.json()).value; until = Date.now() + 120000;
    console.log(`::add-mask::${pass}`);
  }
  return {'x-vercel-trusted-oidc-idp-token': pass};
}

/* Sends a page's request with the pass. The browser repeats added headers after a redirect, so when one leads to another
   address (a sign-in page, say) the browser is sent there with nothing of ours. */
async function send(route){
  const headers = {...route.request().headers(), ...await entry()}; let url = route.request().url(), hops = 0;
  for (;;){
    const r = await route.fetch({url, headers, maxRedirects: 0}), to = r.status() >= 300 && r.status() < 400 && r.headers().location;
    if (!to) return hops ? route.continue({headers}) : route.fulfill({response: r});
    url = new URL(to, url).href;
    if (new URL(url).origin !== site || ++hops > 5) return route.fulfill({status: 302, headers: {location: url}});
  }
}

exports.closed = closed;
exports.expect = base.expect;
exports.test = base.test.extend({
  context: async ({context}, use) => {
    if (closed) await context.route(u => u.origin === site, send);
    await use(context);
  },
  /* a request to the checked site, by path; redirects are not followed */
  ask: async ({playwright}, use) => {
    const c = await playwright.request.newContext({baseURL: site});
    await use(async (path, o = {}) => c.fetch(path, {maxRedirects: 0, ...o, headers: {...o.headers, ...await entry()}}));
    await c.dispose();
  }
});
