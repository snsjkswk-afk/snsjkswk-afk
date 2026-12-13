"""Render a looping snake from the public GitHub contribution calendar."""
import json, os, sys, urllib.request
from pathlib import Path
if '--demo' in sys.argv:
    # Decorative starter pattern, replaced on first successful workflow run.
    import math
    days = {(x,y):1+(x//5+y)%4 for x in range(53) for y in range(7)
            if abs(3+2.3*math.sin(x/3)-y)<1.1}
else:
    query = """query($login:String!){user(login:$login){contributionsCollection{
      contributionCalendar{weeks{contributionDays{weekday contributionCount}}}}}}"""
    req = urllib.request.Request('https://api.github.com/graphql',
        data=json.dumps(dict(query=query,variables=dict(login=os.environ['GITHUB_REPOSITORY_OWNER']))).encode(),
        headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json'})
    with urllib.request.urlopen(req, timeout=30) as response:
        weeks=json.load(response)['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
    days={(x,d['weekday']):d['contributionCount'] for x,w in enumerate(weeks[-53:]) for d in w['contributionDays']}
    assert len(days)>350
palette=['#272550','#5547aa','#8062ee','#ad88ff','#e2baff']
path=[(x,y) for x in range(53) for y in (range(7) if x%2==0 else reversed(range(7)))]
# Travel along the shortest grid route to the next active cell.
route=[(-1,3)]
for x,y in path+[(54,3)]:
    if x<53 and not days.get((x,y)): continue
    a,b=route[-1]
    while a<x:
        a+=1
        route.append((a,b))
    while b!=y:
        b+=1 if b<y else -1
        route.append((a,b))
duration=max(9,len(route)*.105)
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 876 140"><rect width="876" height="140" rx="14" fill="#100f2c"/>',
     f'<style>@keyframes eat{{to{{opacity:0}}}} @media(prefers-reduced-motion:reduce){{rect,g{{animation:none!important}}}} @keyframes crawl{{']
for i,(x,y) in enumerate(route):
    out.append(f'{91*i/len(route):.3f}%{{transform:translate({16*x}px,{16*y}px)}}')
out.append('100%{transform:translate(880px,48px)}}</style>')
for x,y in path:
    n=days.get((x,y),0)
    rect=f'<rect x="{16+x*16}" y="{16+y*16}" width="12" height="12" rx="3"'
    out.append(rect+' fill="#272550"/>')
    if n:
        t=91*route.index((x,y))/len(route)
        out.append(f'<rect width="12" height="12" rx="3" x="{16+x*16}" y="{16+y*16}" fill="{palette[min(4,n.bit_length())]}" style="animation:fade{x}_{y} {duration}s linear {-duration*.44}s infinite"/>')
        out.append(f'<style>@keyframes fade{x}_{y}{{0%,{t:.3f}%{{opacity:1}}{t+.2:.3f}%,97%{{opacity:0}}100%{{opacity:1}}}}</style>')
for i,c in reversed(list(enumerate(['#adffff','#71eeff','#56ceff','#669aff','#846fff','#9c74ee']))):
    out.append(f'<g style="animation:crawl {duration}s linear {-duration*(.44-i*.91/len(route))}s infinite" transform="translate({(26-i)*16},48)"><rect x="15" y="15" rx="4" width="14" height="14" fill="{c}"/>')
    if i==0:out.append('<path fill="#191442" d="M24 18h2v2h-2zM24 24h2v2h-2z"/>')
    out.append('</g>')
Path('assets/snake.svg').write_text(''.join(out)+'</svg>')
