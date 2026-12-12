#!/usr/bin/env python3
"""Refresh only public GitHub data. Standard library only; no private project data."""
import os, json, urllib.request, urllib.parse, re, datetime, html
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
USER='Sumit-tech01'
TOKEN=os.environ.get('GITHUB_TOKEN','')
def request(path, payload=None):
    headers={'Accept':'application/vnd.github+json','User-Agent':'sumit-profile-dashboard','X-GitHub-Api-Version':'2022-11-28'}
    if TOKEN: headers['Authorization']='Bearer '+TOKEN
    if payload is not None: headers['Content-Type']='application/json'
    req=urllib.request.Request('https://api.github.com'+path,headers=headers,data=json.dumps(payload).encode() if payload is not None else None)
    with urllib.request.urlopen(req,timeout=40) as res: return json.load(res)
def pages(path, search=False):
    result=[]
    for p in range(1,11):
        data=request(path+('&' if '?' in path else '?')+f'per_page=100&page={p}')
        if search and data.get('incomplete_results'): raise RuntimeError('Incomplete search; preserving existing snapshot')
        items=data['items'] if search else data
        result.extend(items)
        if len(items)<100:return result
    if not search: raise RuntimeError('Repository pagination exceeds configured bound')
    raise RuntimeError('Search exceeds configured bound')
def cell(v):return html.escape(str(v or '—')).replace('|','&#124;').replace('\n',' ')
def link(label,url):return f'[{cell(label).replace("[","&#91;").replace("]","&#93;")}]({url})'
def block(text, key, content):
    pattern=rf'<!-- {key}:START -->.*?<!-- {key}:END -->'
    updated,count=re.subn(pattern,lambda _:f'<!-- {key}:START -->\n{content}\n<!-- {key}:END -->',text,flags=re.S)
    if count!=1: raise RuntimeError(f'Invalid marker {key}')
    return updated

def dashboard(repos, opened, merged, closed, updated):
    tiles=[('PUBLIC REPOSITORIES',repos),('OPEN UPSTREAM PRs',opened),('MERGED UPSTREAM PRs',merged),('CLOSED UNMERGED',closed)]
    s=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="180" viewBox="0 0 1000 180" role="img">','<title>Public GitHub engineering dashboard</title>','<rect width="1000" height="180" rx="14" fill="#0b1420"/>','<text x="25" y="30" fill="#b8fb6d" font-size="14" font-family="monospace">PUBLIC ENGINEERING SIGNAL / '+html.escape(updated)+'</text>']
    for i,(label,value) in enumerate(tiles):
        x=24+i*240
        s.append(f'<rect x="{x}" y="49" width="232" height="108" rx="10" fill="#111f2e" stroke="#2d4454"/><text x="{x+13}" y="78" fill="#a9c5d2" font-family="monospace" font-size="12">{label}</text><text x="{x+13}" y="132" fill="#f0f6ff" font-family="sans-serif" font-size="40" font-weight="bold">{value}</text><path d="M{x+13} 144 h55" stroke="#53e0d4" stroke-width="3"/>')
    return ''.join(s)+'</svg>\n'

def main():
    repos=pages(f'/users/{USER}/repos?type=owner&sort=full_name')
    repos=[r for r in repos if not r.get('private') and r.get('visibility','public')=='public']
    query=urllib.parse.urlencode({'q':f'author:{USER} is:pr is:public','sort':'updated','order':'desc'})
    prs=pages('/search/issues?'+query,True)
    upstream=[p for p in prs if p['repository_url'].split('/')[-2].lower()!=USER.lower()]
    # A closed PR is not necessarily merged. Search API supplies merged_at.
    def state(p):return 'Merged' if p['pull_request'].get('merged_at') else 'Open' if p['state']=='open' else 'Closed / unmerged'
    if any('merged_at' not in p['pull_request'] for p in upstream if p['state']=='closed'):raise RuntimeError('Merge metadata missing; preserving snapshot')
    opened=sum(state(p)=='Open' for p in upstream);merged=sum(state(p)=='Merged' for p in upstream);closed=len(upstream)-opened-merged
    date=datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    path=ROOT/'README.md'; text=path.read_text()
    rows=['| Upstream project | Pull request | State |','|---|---|---|']
    for p in upstream:
        repo='/'.join(p['repository_url'].split('/')[-2:]);rows.append(f'| {cell(repo)} | {link("#"+str(p["number"])+" · "+p["title"],p["html_url"])} | {state(p)} |')
    rows.append(f'\n*Public upstream PR search · {date} UTC. Open is not merged.*')
    text=block(text,'UPSTREAM','\n'.join(rows))
    own=[p for p in prs if p not in upstream]; ownrows=['| Repository | Pull request | State |','|---|---|---|']
    for p in own:ownrows.append(f'| {cell(p["repository_url"].split("/")[-1])} | {link("#"+str(p["number"])+" · "+p["title"],p["html_url"])} | {state(p)} |')
    text=block(text,'OWN_PRS','\n'.join(ownrows))
    sections=[]
    for label,items in [('Original / non-fork repositories',[r for r in repos if not r.get('fork')]),('Forks',[r for r in repos if r.get('fork')])]:
        sections += [f'**{label} ({len(items)})**','', '| Repository | Description | Primary language |','|---|---|---|']
        for r in sorted(items,key=lambda x:x['name'].lower()):sections.append(f'| {link(r["name"],r["html_url"])} | {cell(r.get("description"))} | {cell(r.get("language"))} |')
        sections.append('')
    text=block(text,'REPOS','\n'.join(sections).strip())
    # Everything fetched successfully before writing. No private repos or PRs are emitted.
    path.write_text(text)
    (ROOT/'assets'/'dashboard.svg').write_text(dashboard(len(repos),opened,merged,closed,date))
if __name__=='__main__':main()
