import sys,re
here=int(sys.argv[1]); src=open('hub/whisker.html').read()
HUB='https://claude.ai/artifact/7pXq1MiUiW5LX5GK6ioovQ'
PAGES={1:'https://claude.ai/artifact/53T6LkxXFBYGXeXi91iCEX',2:'https://claude.ai/artifact/6tMLdYYpkoJoWE8pfYz3WM',3:'https://claude.ai/artifact/3KqthGQJd7tkbsxaCqD5SP',4:'https://claude.ai/artifact/FmAKuyfJrAzT6dYS94Cpgd'}
def rep(a,b,cnt=1):
    global src
    assert src.count(a)==cnt,(a,src.count(a)); src=src.replace(a,b)
rep('<a class="pg pg0" href="index.html">&#8962; The Ways of the Wise</a><a class="pg" href="vedas.html">The Way of Vedas &rarr;</a>',
    f'<a class="pg pg0" href="{HUB}">&#8962; The Ways of the Wise</a>')
# styles for link tabs and link buttons
rep('.fin button{', '.seas a{border-radius:99px;padding:5px 11px;font:600 13px/1 Inter,system-ui,sans-serif;background:rgba(20,10,18,.6);color:var(--ink);text-decoration:none;backdrop-filter:blur(4px)}\n.fin a.btn{display:inline-block;text-decoration:none}\n.fin button,.fin a.btn{')
rep("const PER = 24,", f"const HERE = {here}, PAGES = {{{','.join(f'{k}: {v!r}' for k,v in PAGES.items())}}};\nconst PER = 24,")
rep("let ALL = [], EPS = [], SEASON = 1,", "let ALL = [], EPS = [], SEASON = HERE,")
rep("function seasons(){ return [...new Set(ALL.map(seasonOf))].sort((a, b) => a - b); }",
    "function seasons(){ return Object.keys(PAGES).map(Number).sort((a, b) => a - b); }\nconst goSeason = (x, label) => x === HERE ? `<button data-season=\"${x}\">${label}</button>` : `<a class=\"btn\" href=\"${esc(PAGES[x])}\">${label}</a>`;")
rep("""? `<p class="nx">${ALL.filter(e => seasonOf(e) === nx).length} episodes in Season ${nx}</p><button data-season="${nx}">Start Season ${nx}</button>`""",
    """? `<p class="nx">Season ${nx} continues on its own page.</p>` + goSeason(nx, `Start Season ${nx}`)""")
rep("""+ `<button data-season="${seasons()[0]}">Watch from Season ${seasons()[0]}</button>`;""",
    """+ goSeason(seasons()[0], `Watch from Season ${seasons()[0]}`);""")
rep("""ss.map(x => `<button data-season="${x}" aria-pressed="${x === SEASON}">Season ${x}</button>`).join('')""",
    """ss.map(x => x === HERE ? `<button data-season="${x}" aria-pressed="true">Season ${x}</button>` : `<a href="${esc(PAGES[x])}">Season ${x}</a>`).join('')""")
rep("grid.innerHTML = ss.map(x => {", "grid.innerHTML = [HERE].map(x => {")
rep("if (x !== SEASON || !EPS.length){ SEASON = x; render(); }", "if (x !== HERE){ return; } if (!EPS.length){ SEASON = HERE; render(); }")
rep("SEASON = h ? seasonOf(h) : 1;", "SEASON = HERE;")
rep("const PER = 24,", "const PER = 12,")
rep("${n} stories from the alley: muddy puddles, empty bowls, moons in every puddle, and one small lesson at a time.", "${n} stories from the alley, one small lesson at a time.")
rep("<title>The Ways of Whisker</title>", f"<title>The Ways of Whisker · Season {here}</title>")
open(f'p{here}/index.html','w').write(src)
