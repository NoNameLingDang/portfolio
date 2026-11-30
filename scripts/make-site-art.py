import re, os, shutil, json, base64
SRC = 'dist'
import os as _os
OUT = '/private/tmp/claude-501/-Users-stephanie/a3cabe53-564c-424c-bd4f-315ce5b02e8a/scratchpad/site-art'
_os.makedirs(_os.path.dirname(OUT), exist_ok=True)
shutil.rmtree(OUT, ignore_errors=True)
pages = ['index.html', 'about/index.html', 'works/lark-project/index.html', 'works/lark-tasks-ai/index.html',
         'works/lark-people/index.html', 'works/yida-data/index.html', 'works/lark-people-hrms/index.html', 'works/lark-project-ltc/index.html']
ref_re = re.compile(r'''(?P<pre>(?:href|src)=["']|url\(["']?)(?P<p>/(?!/)[^"')\s#?]*)''')
def norm(p):
    p = p.lstrip('/')
    if p == '': return 'index.html'
    if os.path.isdir(os.path.join(SRC, p)): return p.rstrip('/') + '/index.html'
    return p
seen, queue, text = set(), list(pages), {}
while queue:
    f = queue.pop()
    if f in seen or not os.path.exists(os.path.join(SRC, f)): continue
    seen.add(f)
    if f.endswith(('.html', '.css', '.js')):
        s = open(os.path.join(SRC, f), encoding='utf-8', errors='replace').read()
        depth = f.count('/')
        for m in ref_re.finditer(s): queue.append(norm(m.group('p')))
        if not f.endswith('.js'):
            s = ref_re.sub(lambda m: m.group('pre') + '../' * depth + norm(m.group('p')), s)
            s = re.sub(r'href="/#', 'href="' + '../' * depth + 'index.html#', s)
        text[f] = s.replace('_astro/', 'assets/')
files = []
for f in seen:
    out_f = f.replace('_astro/', 'assets/')
    dst = os.path.join(OUT, out_f); os.makedirs(os.path.dirname(dst), exist_ok=True)
    if f in text: open(dst, 'w', encoding='utf-8').write(text[f])
    else: shutil.copy(os.path.join(SRC, f), dst)
    if out_f != 'index.html': files.append(out_f)
def js_bundle(path, seen=None):
    seen = seen if seen is not None else set()
    if path in seen or not os.path.exists(path): return ''
    seen.add(path)
    code = open(path, encoding='utf-8').read()
    out = ''
    for m in re.finditer(r'import"\./([^"]+)";', code):
        out += js_bundle(os.path.join(os.path.dirname(path), m.group(1)), seen)
    code = re.sub(r'import"\./[^"]+";', '', code)
    return out + '(()=>{' + code + '\n})();\n'
for root, _, fs in os.walk(OUT):
    for f in fs:
        if not f.endswith('.html'): continue
        hp = os.path.join(root, f); h = open(hp, encoding='utf-8').read(); d = os.path.dirname(hp)
        bundles = []
        h = re.sub(r'<script type="module" src="([^"]+)"></script>',
                   lambda m: bundles.append(js_bundle(os.path.normpath(os.path.join(d, m.group(1))))) or '', h)
        if bundles:
            h = h.replace('</body>', '<script>' + ''.join(bundles).replace('</script', '<\\/script') + '</script></body>', 1)
        def inline_css(m):
            cp = os.path.normpath(os.path.join(d, m.group(1))); css = open(cp, encoding='utf-8').read()
            css = re.sub(r'url\((["\']?)(\.\.?/[^)"\']+)\1\)',
                         lambda u: 'url(' + os.path.relpath(os.path.normpath(os.path.join(os.path.dirname(cp), u.group(2))), d) + ')', css)
            return '<style>' + css + '</style>'
        h = re.sub(r'<link rel="stylesheet" href="([^"]+)">', inline_css, h)
        h = re.sub(r'url\(((?:\.\./)*ltc-case/fonts/[^)]+\.woff2)\)',
                   lambda m: 'url(data:font/woff2;base64,' + base64.b64encode(open(os.path.normpath(os.path.join(d, m.group(1))), 'rb').read()).decode() + ')', h)
        open(hp, 'w', encoding='utf-8').write(h)
shutil.rmtree(os.path.join(OUT, 'assets'), ignore_errors=True)
print('ok')
