"""src/chNN.src.html -> kit/chNN.html. First line: <!-- TITLE: Chapter N · Name -->. Pages separated by <!--PAGE-->."""
import sys, re
src = open(sys.argv[1]).read()
title = re.search(r'<!-- TITLE: (.*?) -->', src).group(1)
pages = [p.strip() for p in re.sub(r'<!-- TITLE: .*? -->', '', src).split('<!--PAGE-->') if p.strip()]
HEAD = '''<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="katex/katex.min.css">
<script src="katex/katex.min.js"></script><script src="katex/auto-render.min.js"></script>
<link rel="stylesheet" href="pack.css">
</head><body>
'''
out = [HEAD]
for i, p in enumerate(pages, 1):
    out.append(f'''<div class="pg">
<div class="rh"><span><b>Maths · Class 10</b> · Complete Board Pack</span><span>{title}</span></div>
<div class="edge"></div>
{p}
<div class="ft"><span>Momentix · Complete Board Pack · Maths</span><span class="pn">{i}</span></div>
</div>
''')
out.append('''<script>
renderMathInElement(document.body, { delimiters: [{ left: '$', right: '$', display: false }], throwOnError: false });
document.fonts.ready.then(() => { window.READY = true; });
</script>
</body></html>
''')
open(sys.argv[2], 'w').write(''.join(out)); print(len(pages), 'pages')
