/* Ready-to-paste text for posting an episode on Instagram Reels and YouTube Shorts (admin page only).
   Built from the episode's own words in episodes.json / vedas.json / science.json / eng.json / sci.json / comp.json / num.json / mon.json, so every series reads the same:
   platform voice, kid-friendly, never an individual's name. Hindi where the episode has langs.hi.
   WOTW_UPLOAD.parts(e, lang) -> [{label, text, max}]  (e as prepared by admin.html: series, s, ep, title, nugget, blurb, source) */
(() => {
const SITE = 'https://waysofwise.com';
const SHOW = {whisker: 'The Ways of Whisker', vedas: 'The Way of Vedas', science: 'The Ways of Superstitions', eng: 'The Ways of English', sci: 'The Ways of Science', comp: 'The Ways of Computers', num: 'The Ways of Numbers', mon: 'The Ways of Money'};
const PAGE = {whisker: 'whisker', vedas: 'vedas', science: 'superstitions', eng: 'english', sci: 'science', comp: 'computers', num: 'numbers', mon: 'money'};   // series key -> its page on the site
// tags as words (YouTube tags); Instagram hashtags are the same words without spaces
const TAGS = {
  all: ['kids stories', 'story time', 'animation', 'moral stories', 'kids learning', 'parenting', 'family time', 'short stories'],
  whisker: ['cat stories', 'life lessons', 'wisdom', 'mindful kids', 'cats'],
  vedas: ['vedas', 'indian wisdom', 'indian culture', 'ancient wisdom', 'curious kids'],
  science: ['science for kids', 'critical thinking', 'stem', 'curious kids', 'how do we know'],
  eng: ['english for kids', 'english grammar', 'ncert english', 'learn english', 'grammar for kids'],
  sci: ['science for kids', 'school science', 'ncert science', 'stem', 'curious kids', 'evs'],
  comp: ['computers for kids', 'coding for kids', 'computer basics', 'cbse computer', 'stem', 'curious kids'],
  num: ['maths for kids', 'school maths', 'ncert maths', 'math stories', 'mental maths', 'curious kids'],
  mon: ['money for kids', 'financial literacy', 'saving money', 'money stories', 'finance olympiad', 'curious kids']
};
const HI_TAGS = ['hindi kahani', 'बच्चों की कहानी', 'hindi stories', 'kahani', 'hindi animation'];
const cut = (s, n) => s.length <= n ? s : s.slice(0, n - 1).replace(/\s+\S*$/, '') + '…';
function parts(e, lang){
  const hi = lang === 'hi' && e.langs && e.langs.hi, L = hi ? e.langs.hi : {};
  const show = SHOW[e.series] || 'The Ways of the Wise', title = L.title || e.title, moral = L.nugget || e.nugget || '';
  const where = hi ? `${show} · सीज़न ${e.s}, एपिसोड ${e.ep}` : `${show} · ${window.WOTW.seasonName(e.series, e.s)}, Episode ${e.ep}`;
  const link = `${SITE}/${PAGE[e.series] || e.series}`;
  const tags = [...(TAGS[e.series] || []), ...TAGS.all, ...(hi ? HI_TAGS : [])];
  const hash = n => tags.slice(0, n).map(t => '#' + t.replace(/\s+/g, '')).join(' ');
  const more = hi ? `और कहानियाँ: ${SITE}` : `More stories at ${SITE} (link in bio)`;
  const insta = [`${title} ✨`, moral, hi ? '' : (e.blurb || ''), where, more, hash(5)]/* Instagram takes at most 5 */.filter(Boolean).join('\n\n');
  const ytTitle = cut(`${title} | ${show} #Shorts`, 100);
  const ytDesc = [moral, hi ? '' : (e.blurb || ''), e.source ? (hi ? `प्रेरणा: ${e.source}` : `Inspired by: ${e.source}`) : '',
    hi ? `${where}. बच्चों और परिवारों के लिए छोटी एनिमेटेड कहानियाँ।` : `${where}. Short animated stories for curious kids and their families.`,
    (hi ? 'सारी कहानियाँ यहाँ देखें: ' : 'Watch every episode: ') + link, '#Shorts ' + hash(4)].filter(Boolean).join('\n\n');
  let ytTags = ''; for (const t of [show, title, ...tags]){
    const next = ytTags ? ytTags + ', ' + t : t; if (next.length > 480) break; ytTags = next; }
  return [{label: 'Instagram caption', text: insta, max: 2200}, {label: 'YouTube title', text: ytTitle, max: 100},
    {label: 'YouTube description', text: ytDesc, max: 5000}, {label: 'YouTube tags', text: ytTags, max: 500}];
}
window.WOTW_UPLOAD = {parts, SHOW};
})();
