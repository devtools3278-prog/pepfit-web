"""Check every generated route; preview validation requires an explicit flag."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import argparse
import re

ROOT=Path(__file__).resolve().parents[1]/'dist'
parser=argparse.ArgumentParser()
parser.add_argument('--preview',action='store_true')
args=parser.parse_args()

class Check(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links=[]; self.ids=set(); self.headings=0; self.duplicate_ids=set()
        self.noindex=False
    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        if tag=='h1': self.headings+=1
        if 'id' in d:
            if d['id'] in self.ids: self.duplicate_ids.add(d['id'])
            self.ids.add(d['id'])
        if tag=='meta' and d.get('name')=='robots' and 'noindex' in d.get('content',''):
            self.noindex=True
        for k in ('src','href'):
            if k in d: self.links.append(d[k])

def dest(link,base):
    u=urlsplit(link)
    if u.netloc and u.netloc!='pepfit.app': return None
    if u.scheme and u.scheme!='https': return None
    if not u.path: return ROOT/'index.html' if u.netloc else base
    t=ROOT/u.path.lstrip('/') if u.path.startswith('/') else base.parent/u.path
    if t.is_dir(): t=t/'index.html'
    return t

required_routes=('privacy','terms','methodology','medical-disclaimer','ai-usage','consumer-health-privacy','delete-account','support')
robots=(ROOT/'robots.txt').read_text()
assert ('Disallow: /' in robots)==args.preview, 'Draft output cannot pass production validation'
if not args.preview:
    assert (ROOT/'sitemap.xml').is_file(), 'Missing public sitemap'
for route in required_routes:
    assert (ROOT/route/'index.html').is_file(), f'Missing required page: {route}'
pages=sorted(ROOT.rglob('*.html'))
external=set()
for p in pages:
    html=p.read_text(); c=Check(); c.feed(html)
    if not args.preview:
        assert not re.search(r'\bFrameMint\b|Review draft|unpublished preview|\[[A-Z][A-Z0-9 /,.&-]{3,100}\]|class="placeholder"',html,re.I), (p,'unpublished or obsolete content')
        assert c.noindex==(p.relative_to(ROOT).as_posix() in ('404.html','404/index.html')), (p,'incorrect indexing policy')
    else:
        assert c.noindex,(p,'preview missing noindex')
    assert c.headings==1, (p,c.headings)
    assert not c.duplicate_ids,(p,c.duplicate_ids)
    assert 'main' in c.ids,p
    for route in required_routes:
        assert f'/{route}/' in c.links,(p,route,'missing shared footer link')
    for link in c.links:
        assert link.strip(),(p,'empty link')
        u=urlsplit(link)
        assert u.scheme in ('','https','mailto'),(p,'unsupported link',link)
        if u.scheme=='https': assert u.netloc and not u.username and not u.password,(p,link)
        target=dest(link,p)
        if target:
            assert target.is_file(),(p,link,target)
            if u.fragment and target.suffix=='.html':
                other=Check();other.feed(target.read_text())
                assert u.fragment in other.ids,(p,link)
        elif u.scheme=='https': external.add(link)
    print(f'PASS {p.relative_to(ROOT)}')
print(f'{len(pages)} HTML files: all internal assets, links and anchors resolve.')
print(f'{len(external)} external HTTPS URLs structurally valid; network availability requires live checks.')
