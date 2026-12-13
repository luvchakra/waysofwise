import sys
CSS = """
/* full screen: after a few quiet seconds every control fades away and only the video shows; a tap brings them back */
body.fs header.top,body.fs .rail,body.fs .meta,body.fs .bar,body.fs .shade,body.fs .big,body.fs .hint{transition:opacity .9s ease,visibility .9s}
body.fs.calm header.top,body.fs.calm .rail,body.fs.calm .meta,body.fs.calm .bar,body.fs.calm .shade,body.fs.calm .big,body.fs.calm .hint,body.fs.calm .clock{opacity:0!important;visibility:hidden;pointer-events:none!important}
body.fs.calm,body.fs.calm .tap{cursor:none}
"""
JS = """<script>
{ // full screen calm mode
 const B = document.body, IDLE = 2500; let t;
 const busy = () => document.querySelector('.drawer.on, .igd.on, .bar.drag');
 const calm = () => { if (B.classList.contains('fs') && !busy()) B.classList.add('calm'); else arm(); };
 const arm = () => { clearTimeout(t); t = setTimeout(calm, IDLE); };
 const wake = () => { B.classList.remove('calm'); if (B.classList.contains('fs')) arm(); };
 document.addEventListener('fullscreenchange', () => { B.classList.toggle('fs', !!document.fullscreenElement); B.classList.remove('calm'); if (document.fullscreenElement){ document.activeElement?.blur?.(); arm(); } else clearTimeout(t); });
 // while hidden, the first tap only brings the controls back
 document.addEventListener('click', ev => { if (B.classList.contains('calm')){ ev.stopPropagation(); ev.preventDefault(); } wake(); }, true);
 document.addEventListener('pointermove', ev => { if (ev.pointerType === 'mouse') wake(); }, {passive: true});
 document.addEventListener('keydown', wake);
}
</script>
"""
for p in sys.argv[1:]:
    s = open(p).read()
    if 'full screen calm mode' in s: print('already', p); continue
    assert s.count('<link rel="stylesheet" href="ig.css">') == 1 and s.count('</body>') == 1
    s = s.replace('</style>\n<link rel="stylesheet" href="ig.css">', CSS + '</style>\n<link rel="stylesheet" href="ig.css">')
    assert 'full screen: after' in s
    s = s.replace('</body>', JS + '</body>')
    open(p, 'w').write(s); print('ok', p)
