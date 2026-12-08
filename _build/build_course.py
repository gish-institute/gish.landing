"""Build a course landing page from template.html in the course folder.
Reuses course 1's CSS and JS, embeds the logo plus cover.webp, poster.webp and instructor.jpg when the template asks for them.
usage: python build_course.py <course folder name>     e.g. python build_course.py sexuality-masterclass-4
"""
import sys, os, re, base64
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # .../landing
name = sys.argv[1]
src = open(os.path.join(base, 'sexuality-masterclass-1', 'index.html'), encoding='utf-8').read()
d = os.path.join(base, name)
tpl = open(os.path.join(d, 'template.html'), encoding='utf-8').read()

style = re.search(r'<style>\n(.*?)</style>', src, re.S).group(1)
style = re.sub(r'  --cover:url\("data:[^"]+"\);\n', '', style)
script = [m for m in re.findall(r'<script>\n(.*?)</script>', src, re.S) if '(function(){' in m][0]
logo = re.search(r'data:image/png;base64,[A-Za-z0-9+/=]+', src).group(0)

def uri(fname, mime):
    p = os.path.join(d, fname)
    return f'data:{mime};base64,' + base64.b64encode(open(p, 'rb').read()).decode() if os.path.exists(p) else None

out = tpl.replace('/*__BASE_STYLE__*/', style).replace('/*__BASE_SCRIPT__*/', script).replace('__LOGO__', logo)
for marker, fname, mime in [('__COVER__', 'cover.webp', 'image/webp'), ('__POSTER__', 'poster.webp', 'image/webp'), ('__INSTRUCTOR__', 'instructor.jpg', 'image/jpeg'),
                            ('__POSTER01__', 'poster-01.webp', 'image/webp'), ('__POSTER02__', 'poster-02.webp', 'image/webp')]:
    if marker in out:
        u = uri(fname, mime)
        assert u, f'missing {fname}'
        out = out.replace(marker, u)
left = re.findall(r'__[A-Z]+__', re.sub(r'data:[^"]+', '', out))
assert not left, left
open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(out)
print('ok', len(out.encode()) // 1024, 'KB')
