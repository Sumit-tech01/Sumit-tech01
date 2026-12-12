"""Rebuild the public GitHub activity graphic from GitHub's REST API (Python 3.10+)."""
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlencode, quote
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.error import HTTPError
import json, os
OWNER = 'Sumit-tech01'
IST = timezone(timedelta(hours=5, minutes=30))
OUTPUT = Path('assets/dashboard.svg')

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

def get(path, **params):
    headers = {'Accept':'application/vnd.github+json', 'User-Agent':'Sumit-tech01-profile'}
    if os.getenv('GITHUB_TOKEN'):
        headers['Authorization'] = 'Bearer ' + os.environ['GITHUB_TOKEN']
    url = 'https://api.github.com/' + path + '?' + urlencode(params)
    request = Request(url, headers=headers)
    with build_opener(NoRedirect()).open(request, timeout=30) as response:
        return json.load(response)

def pages(path, search=False, **params):
    rows = []
    for number in range(1, 101):
        result = get(path, page=number, per_page=100, **params)
        if search:
            if result['incomplete_results'] or result['total_count'] > 1000:
                raise ValueError('Incomplete PR search. Preserving the previous graphic.')
            batch = result['items']
        else:
            batch = result
        rows.extend(batch)
        if len(batch) < 100 or (search and len(rows) == result['total_count']):
            if search and len(rows) != result['total_count']:
                raise ValueError('PR results changed during pagination')
            return rows
    raise ValueError('Pagination limit reached')

def collect(today):
    repos = pages(f'users/{OWNER}/repos', type='owner', sort='full_name')
    if not repos or any(r['private'] or r['owner']['login'].lower()!=OWNER.lower() for r in repos):
        raise ValueError('Expected public repositories owned by the profile')
    commits = []
    for repo in repos:
        if repo['fork']:
            continue
        try:
            log = pages('repos/'+OWNER+'/'+quote(repo['name'],safe='')+'/commits', author=OWNER)
        except HTTPError as err:
            if err.code == 409 and repo['size'] == 0 and b'empty' in err.read().lower():
                continue
            raise
        commits.extend((entry['sha'], entry['commit']['author']['date']) for entry in log)
    query = f'author:{OWNER} is:pr is:public -user:{OWNER} created:>={today.year-1}-12-31'
    prs = pages('search/issues', search=True, q=query)
    return {'repos':repos, 'commits':commits, 'prs':prs, 'as_of':today.isoformat()}

def chart(data):
    current = datetime.fromisoformat(data['as_of']).date()
    def months(timestamps):
        dates = [datetime.fromisoformat(t.replace('Z','+00:00')).astimezone(IST).date() for t in timestamps]
        return Counter(day.month for day in dates if day.year == current.year and day <= current)
    commits = months(dict(data['commits']).values())
    prs = {pr['html_url']:pr for pr in data['prs'] if months([pr['created_at']])}
    pulls = months(pr['created_at'] for pr in prs.values())
    upstream = len({pr['repository_url'] for pr in prs.values()})
    repo_count = len(data['repos'])
    total, external = sum(commits.values()), sum(pulls.values())
    lime, ice, white, muted = '#CAFF58','#72EBF5','#F4F9F7','#B0C5CF'
    parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 364" width="1200" height="364" role="img" aria-labelledby="title desc">
<title id="title">Public GitHub activity through {current:%d %b %Y}</title>
<desc id="desc">{repo_count} public repositories including forks. This year, {total} distinct commits authored on default branches of my public non-forks and {external} public pull requests opened in {upstream} external repositories. Dates in India Standard Time.</desc>
<defs><linearGradient id="bg"><stop stop-color="#0d161c"/><stop offset="1" stop-color="#0a1017"/></linearGradient>
<linearGradient id="c" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{lime}"/><stop offset="1" stop-color="#81c552"/></linearGradient>
<linearGradient id="p" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{ice}"/><stop offset="1" stop-color="#30abc9"/></linearGradient></defs>
<style>text{{font-family:Menlo,Consolas,'Liberation Mono',monospace}}.value{{font-family:Inter,Arial,sans-serif;font-size:60px;font-weight:700;letter-spacing:-2px}}.bar{{transform-origin:0 300px;animation:grow .8s cubic-bezier(.2,.7,.4,1) backwards}}@keyframes grow{{from{{transform:scaleY(.02)}}to{{transform:scaleY(1)}}}}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<rect width="1200" height="364" rx="22" fill="url(#bg)"/>
<path d="M42 66H1158 M42 300H1158" stroke="#35434e" stroke-width="1.4"/>''']
    def text(x,y,string,color=white,size=22,anchor='start',style=''):
        parts.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}" {style}>{string}</text>')
    parts.append(f'<path d="M44 35h11l5-11 10 26 8-15h12" fill="none" stroke="{lime}" stroke-width="3.5" stroke-linejoin="round"/>')
    text(107,44,'GITHUB ACTIVITY',white,23,style='letter-spacing="2"')
    text(1156,44,f'01 JAN  –  {current:%d %b %Y}'.upper(),muted,22,'end')
    for j,(x,n,caption,col) in enumerate([(43,repo_count,'Public repos',white),(336,total,'Commits',lime),(629,external,'External PRs',ice),(922,upstream,'Upstream repos',white)]):
        if j:
            parts.append(f'<path d="M{x-35} 92v77" stroke="#34434c" stroke-width="1.5"/>')
        text(x,134,str(n),col,60,style='class="value"')
        text(x,167,caption,muted,23)
    peak=max([commits[i]+pulls[i] for i in range(1,13)]+[1])
    for m,name in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(),1):
        x=83+94*(m-1)
        text(x,338,name,muted if m<=current.month else '#61707c',21,'middle')
        if m>current.month:
            continue
        height=0
        for count,code in [(commits[m],'c'),(pulls[m],'p')]:
            if count:
                h=round(90*count/peak,2)
                height+=h
                parts.append(f'<rect class="bar" style="animation-delay:{m*.055:.3f}s" x="{x-29}" y="{300-height:.2f}" width="58" height="{h}" rx="1.8" fill="url(#{code})"><title>{name} | {count} {"commits" if code=="c" else "external PRs"}</title></rect>')
        if height:
            text(x,round(290-height,2),str(commits[m]+pulls[m]),white,20,'middle')
        else:
            parts.append(f'<path d="M{x-20} 299h40" stroke="#576973" stroke-width="2"/>')
    return '\n'.join(parts) + '\n</svg>\n'

if __name__ == '__main__':
    print('Reading public activity for', OWNER)
    svg = chart(collect(datetime.now(IST).date()))
    OUTPUT.parent.mkdir(exist_ok=True)
    OUTPUT.write_text(svg, encoding='utf-8')
