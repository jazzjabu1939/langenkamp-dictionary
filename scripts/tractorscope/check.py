#!/usr/bin/env python3
"""Check the public corpus, generated pages, and built local destinations."""
import json,re
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
ROOT=Path(__file__).resolve().parents[2];d=json.loads((ROOT/'assets/tractorscope/knowledge.json').read_text())
assert d['schema_version']==1 and d['knowledge_version']
source_ids={s['id'] for s in d['sources']}; ids={e['id'] for e in d['entries']}
assert len(source_ids)==len(d['sources']) and len(ids)==len(d['entries'])
for group in ('entries','faqs','workflow'):
 rows=d[group];assert len({r['id'] for r in rows})==len(rows)
 for r in rows:
  assert re.fullmatch('[a-z0-9]+(?:-[a-z0-9]+)*',r['id'])
  assert r['reviewed'] and r['review_state'] and r['applicability']
  assert r['source_ids'] and set(r['source_ids'])<=source_ids
  assert set(r.get('related',[]))<=ids
for e in d['entries']:
 for key in ('term','category','definition','relevance','limitation'):assert e[key]
class Page(HTMLParser):
 def __init__(self,p):super().__init__();self.ids=[];self.links=[];self.feed(p.read_text())
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.append(a['id'])
  if t=='a' and 'href' in a:self.links.append(a['href'])
site=ROOT/'_site';pages=list((site/'projects/tractorscope').glob('*/index.html'))+[site/'projects/tractorscope/index.html',site/'projects/index.html'];cache={}
for path in pages:
 p=Page(path);assert len(p.ids)==len(set(p.ids)),path
 for link in p.links:
  u=urlsplit(link)
  if u.scheme or u.netloc:continue
  if u.path and not (u.path.startswith('/projects/tractorscope/') or u.path.startswith('/assets/tractorscope/') or u.path=='/projects/'):continue
  dest=site/u.path.lstrip('/') if u.path.startswith('/') else path.parent/u.path
  if not u.path:dest=path
  if dest.is_dir():dest=dest/'index.html'
  assert dest.exists(),(path,link)
  if u.fragment:
   if dest not in cache:cache[dest]=Page(dest)
   assert unquote(u.fragment) in cache[dest].ids,(path,link)
for p in list((site/'projects/tractorscope').rglob('*'))+list((site/'assets/tractorscope').glob('*')):
 if p.is_file():
  text=p.read_text()
  assert not re.search(r'/Users/|localhost|127\.0\.0\.1|8694871499|39693|CANVAS_TOKEN|suspect.{0,30}modification',text,re.I),p
assert len(Page(site/'projects/tractorscope/glossary/index.html').ids)>=len(ids)
print(f'PASS: {len(ids)} entries, {len(d["faqs"])} FAQs, schema/references, built internal links/anchors, scoped privacy scan')
