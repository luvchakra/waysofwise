/* What kind of place a visitor came from, for the one record saved when they join (supabase/040_member_sources.sql, /privacy).
   Runs on the public pages only (home, parents, privacy, terms, account, invite) and inside share links (api/e.js), and only for
   someone signed out. Never load it on a page with stories. The four values stay in this tab (sessionStorage) and nothing is sent
   from here: auth.js sends them with a sign-up. Never kept: the full address someone came from, a search, or an ad's id.
   Link tags: utm_source, utm_medium, utm_campaign; only a-z 0-9 -, at most 40 characters; anything else is ignored. */
(function(){
  var K = 'wotw.from', TAG = /^[a-z0-9-]{1,40}$/, PAGES = ['/', '/parents', '/privacy', '/terms', '/account', '/invite', '/e'];
  var CODES = ['google', 'search', 'ai', 'youtube', 'instagram', 'facebook', 'linkedin', 'whatsapp', 'x', 'reddit', 'email', 'wonderapps', 'share', 'other', 'direct'];
  var SITES = [   // the first match wins
    [/(^|\.)(chatgpt|openai|claude|perplexity|copilot\.microsoft|gemini\.google)\./, 'ai'],
    [/^mail\.|android\.gm$|(^|\.)outlook\./, 'email'],
    [/(^|\.)google\.|googlequicksearchbox/, 'google'],
    [/(^|\.)(bing|duckduckgo|yahoo|ecosia|yandex|baidu)\.|^search\.brave\./, 'search'],
    [/(^|\.)(youtube\.com|youtu\.be)$/, 'youtube'],
    [/(^|\.)instagram\.com$/, 'instagram'],
    [/(^|\.)(facebook\.com|fb\.com)$/, 'facebook'],
    [/(^|\.)(linkedin\.com|lnkd\.in)$/, 'linkedin'],
    [/(^|\.)(whatsapp\.com|wa\.me)$/, 'whatsapp'],
    [/(^|\.)(twitter\.com|x\.com|t\.co)$/, 'x'],
    [/(^|\.)reddit\.com$/, 'reddit'],
    [/(^|\.)wonderapps\.biz$/, 'wonderapps']
  ];
  try {
    if (sessionStorage.getItem(K)) return;   // the first page of this visit already said
    for (var i = 0; i < localStorage.length; i++) if (/^sb-.*-auth-token$/.test(localStorage.key(i))) return;   // signed in
    var q = new URLSearchParams(location.search), tag = function(k){ var v = q.get('utm_' + k) || ''; return TAG.test(v) ? v : ''; };
    var page = location.pathname.replace(/\.html$/, '').replace(/^\/index$/, '/').replace(/^\/e\/.*/, '/e'), from = '', own = false;
    try { from = document.referrer ? new URL(document.referrer).hostname : ''; } catch(e){}
    if (from === location.hostname){ own = true; from = ''; }   // sent on from a page that needs a sign-in: that one was the first
    if (/^accounts\.google\.|\.supabase\.co$/.test(from)) from = '';   // the way back from signing in
    var s = tag('source'), m = tag('medium'), c = tag('campaign');
    s = {ig: 'instagram', fb: 'facebook'}[s] || s;   // the tags those two add by themselves
    if (q.get('utm_content') === 'link_in_bio'){ m = 'profile'; c = 'bio'; }
    if (s) s = CODES.indexOf(s) >= 0 ? s : 'other';
    else if (page === '/e' && /^[a-z0-9]{8}$/.test(q.get('r') || '')){ s = 'share'; m = 'member'; c = (/^\/e\/([a-z0-9-]{1,40})$/.exec(location.pathname) || [])[1] || ''; }   // which story, never who
    else if (from){ s = 'other'; for (var n = 0; n < SITES.length; n++) if (SITES[n][0].test(from)){ s = SITES[n][1]; break; }
      if (s === 'wonderapps'){ m = /^(www\.)?wonderapps\.biz$/.test(from) ? 'ad' : ''; c = ''; } }   // its links to us carry no tags
    else s = 'direct';
    sessionStorage.setItem(K, JSON.stringify({source: s, medium: m, campaign: c, landing: own || PAGES.indexOf(page) < 0 ? 'other' : page}));
  } catch(e){}   // storage is blocked: nothing is known, nothing breaks
})();
