/* Branding: the name, words, colours and fonts the site starts from, and how Admin -> Branding changes them.
   Used by the admin page (window.WOTW_BRAND), the server (api/, lib/) and the build (lib/brand-build.js). No libraries.
   The settings are saved in Supabase (036_branding.sql), only the ones that differ from DEFAULTS. How they reach people:
     pages, app install, link previews  lib/brand-build.js writes them into the files on every deploy; saving starts one
     emails                             supabase/functions/send-email reads them when it sends
   So write a page as usual, with the name, address and colours below: the build changes them. Don't edit DEFAULTS without
   changing the pages too (production/tools/brand_check.js compares them on every PR). */
(function(root, make){ if (typeof module === 'object' && module.exports) module.exports = make(); else root.WOTW_BRAND = make(); })(typeof self !== 'undefined' ? self : this, function(){
  const DEFAULTS = {
    name: 'The Ways of the Wise', short_name: 'Ways of Wise', legal_name: 'The Ways of the Wise',
    headline: 'Little stories.', headline2: 'Big wisdom.',
    tagline: 'Short animated stories for kids and families, from old wisdom to school lessons.',
    description: 'Short animated stories for ages 2 to 16: wisdom from the Tao and the Vedas, superstitions put to the test, and school English, science, computers, maths and money told as stories.',
    support_email: 'hello@waysofwise.com', email_logo: true, share_own: false,
    colors: {bg: '#170f19', card: '#2a1d2c', text: '#f6eadb', muted: '#c7b3a8', accent: '#f29a2e', button: '#ffd166', button_ink: '#3a2400', second: '#8e7dff',
      email_bg: '#fff7ec', email_link: '#c2410c'},
    fonts: {name: 'Yatra One', heading: 'Baloo 2', note: 'Kalam', text: 'Inter'}
  };
  const FONTS = ['Yatra One', 'Baloo 2', 'Fredoka', 'Kalam', 'Inter'];   // the ones in /fonts, so no visitor's browser asks another company
  const TEXTS = {name: 60, short_name: 30, legal_name: 80, headline: 40, headline2: 40, tagline: 140, description: 300, support_email: 120};
  /* Straight quotes become curly and a few characters are refused (the database checks too), so a name is safe
     anywhere in a page: text, attribute or script. */
  const tidy = s => String(s ?? '').replace(/\s+/g, ' ').trim().replace(/(^|[\s(])"/g, '$1\u201C').replace(/"/g, '\u201D').replace(/(^|[\s(])'/g, '$1\u2018').replace(/'/g, '\u2019');
  const UNSAFE = /[<>"'`\\{}$\u0000-\u001f\u2028\u2029]/;

  /* saved settings -> everything filled in. A new name also becomes the short and legal name unless they have their own. */
  function merge(s){
    s = s || {}; const b = {...DEFAULTS};
    if (s.name && s.name !== DEFAULTS.name) b.name = b.short_name = b.legal_name = s.name;
    for (const k in DEFAULTS) if (k !== 'colors' && k !== 'fonts' && s[k] !== undefined && s[k] !== null && s[k] !== '') b[k] = s[k];
    b.colors = {...DEFAULTS.colors, ...s.colors}; b.fonts = {...DEFAULTS.fonts, ...s.fonts};
    return b;
  }
  /* the other way: only what differs from the defaults */
  function diff(b){
    const o = {}, base = merge({name: b.name});
    for (const k in base){
      if (k === 'colors' || k === 'fonts'){ const d = {}; for (const c in base[k]) if (b[k] && b[k][c] && b[k][c] !== DEFAULTS[k][c]) d[c] = b[k][c]; if (Object.keys(d).length) o[k] = d; }
      else if (b[k] !== undefined && b[k] !== '' && b[k] !== (k === 'name' ? DEFAULTS.name : base[k])) o[k] = b[k];
    }
    return o;
  }

  const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
  const mix = (a, b, t) => { const x = rgb(a), y = rgb(b); return '#' + x.map((v, i) => Math.round(v + (y[i] - v) * t).toString(16).padStart(2, '0')).join(''); };
  const lum = h => { const [r, g, b] = rgb(h).map(v => (v /= 255) <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4); return .2126 * r + .7152 * g + .0722 * b; };
  const contrast = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); };

  /* emails: the colours in the templates -> the saved ones (send-email has the same list) */
  const EMAIL = {'#fff7ec': 'email_bg', '#c2410c': 'email_link', '#2a1b2e': 'card', '#f6eadb': 'text', '#ffd166': 'button', '#3a2400': 'button_ink'};
  const emailColors = (html, b) => String(html).replace(/#[0-9a-f]{6}\b/gi, h => { const k = EMAIL[h.toLowerCase()]; return k && b.colors[k] !== DEFAULTS.colors[k] ? b.colors[k] : h; });
  const LOGO_STYLE = 'width:40px;height:40px;border:0;vertical-align:middle;margin:0 10px 0 0';

  return {DEFAULTS, FONTS, TEXTS, UNSAFE, tidy, merge, diff, rgb, mix, contrast, emailColors, LOGO_STYLE};
});
