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

/* Sends a page's request with the pass, and never follows a redirect with it: the browser gets the redirect and goes on with
   nothing of ours. So a checked page that redirects ends at Vercel's sign-in and fails its check. */
async function send(route){
  const headers = {...route.request().headers(), ...await entry()};
  try { await route.fulfill({response: await route.fetch({headers, maxRedirects: 0})}); }
  catch(e){ await route.abort().catch(() => {}); }   // the page has moved on or closed, or the address didn't answer: then the page's own check fails
}

exports.closed = closed;
exports.expect = base.expect;
exports.test = base.test.extend({
  context: async ({context}, use) => {
    if (closed) await context.route(u => u.origin === site, send);
    // no check looks at a picture or a font, and each one counts towards the hosting's free monthly requests
    await context.route(u => u.origin === site && /^\/(img|fonts)\/.*\.(webp|png|jpe?g|svg|woff2)$/.test(u.pathname), r => r.abort());
    await use(context);
    await context.unrouteAll({behavior: 'ignoreErrors'});   // pictures and fonts may still be on their way when a check is done
  },
  /* a request to the checked site, by path; redirects are not followed */
  ask: async ({playwright}, use) => {
    const c = await playwright.request.newContext({baseURL: site});
    await use(async (path, o = {}) => c.fetch(path, {maxRedirects: 0, ...o, headers: {...o.headers, ...await entry()}}));
    await c.dispose();
  }
});
