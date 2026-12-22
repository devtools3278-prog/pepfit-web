"""Compare public production page content to the locally built approved source."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import URLError
from urllib.parse import urljoin
import re
import sys

ROOT=Path(__file__).resolve().parents[1]/'dist'
DOMAIN='https://pepfit.app'

class Content(HTMLParser):
    def __init__(self):
        super().__init__()
        self.capture=None
        self.parts=[]
        self.links=[]
        self.robots=[]
    def handle_starttag(self, tag, attrs):
        d=dict(attrs)
        if tag in ('title','main','footer'):
            self.capture=tag
        if self.capture in ('main','footer') and tag=='a':
            self.links.append(d.get('href',''))
        if tag=='meta' and d.get('name')=='robots':
            self.robots.append(d.get('content',''))
    def handle_endtag(self, tag):
        if tag==self.capture: self.capture=None
    def handle_data(self, data):
        if self.capture:
            self.parts.append(data)
    def signature(self,route):
        return (' '.join(' '.join(self.parts).split()), tuple(urljoin(DOMAIN+route,x) for x in self.links))

def parse(html):
    doc=Content(); doc.feed(html); return doc

if not ROOT.exists() or 'Disallow: /' in (ROOT/'robots.txt').read_text():
    sys.exit('Build the approved production site first.')
routes=['/','/support/','/privacy/','/terms/','/delete-account/','/consumer-health-privacy/','/methodology/','/medical-disclaimer/','/ai-usage/']
bad=[]
for route in routes:
    local=ROOT/route.strip('/')/'index.html'
    try:
        req=Request(DOMAIN+route,headers={'User-Agent':'PepFit-Website-Verification/1.0','Cache-Control':'no-cache'})
        with urlopen(req, timeout=20) as response:
            html=response.read().decode('utf-8')
        remote=parse(html)
        if any('noindex' in value.lower() for value in remote.robots):
            raise ValueError('public page marked noindex')
        if re.search(r'\bFrameMint\b|Review draft|class="placeholder"|\[[A-Z][A-Z0-9 /,.&-]{3,100}\]',html,re.I):
            raise ValueError('obsolete or draft content is live')
        if remote.signature(route)!=parse(local.read_text()).signature(route):
            raise ValueError('live content differs from approved build')
        print('PASS',route)
    except (URLError, OSError, ValueError) as error:
        bad.append(route); print('FAIL',route,error)
if bad:
    sys.exit(f'{len(bad)} URL(s) failed production verification.')
print(f'{len(routes)} public pages match the production build.')
