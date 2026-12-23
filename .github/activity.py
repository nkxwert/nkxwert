"""Render aggregate public GitHub activity without embedding API responses."""
from datetime import date
import json
from pathlib import Path
import re
import sys

assets = Path(__file__).resolve().parents[1] / 'assets'
user = json.load(sys.stdin)['data']['user']
repos = user['repositories']
if repos['pageInfo']['hasNextPage']:
    raise ValueError('Paginate repositories before publishing totals')
projects = {r['name']: r for r in repos['nodes']}
cal = user['contributionsCollection']['contributionCalendar']
days = [day for week in cal['weeks'] for day in week['contributionDays']][-21:]
if len(days) != 21:
    raise ValueError('Incomplete contribution calendar')
levels = ['NONE', 'FIRST_QUARTILE', 'SECOND_QUARTILE', 'THIRD_QUARTILE', 'FOURTH_QUARTILE']

def box(x,y,w,h,r,c):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" class="{c}"/>'

def text(x,y,value,size,weight=600,c='ink',align='start'):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" class="{c}" text-anchor="{align}">{value}</text>'

svg = ['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 291" width="720" height="291">
<style>
text{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Arial,sans-serif}
.bg{fill:#eff8ff}.panel{fill:#dff1ff}.ink{fill:#12344e}.muted{fill:#355d79}.accent{fill:#116ba6}
.l0{fill:#cceaff}.l1{fill:#92d6ff}.l2{fill:#51b9fa}.l3{fill:#1c8bd1}.l4{fill:#0c598f}
@media(prefers-color-scheme:dark){
.bg{fill:#102639}.panel{fill:#18364e}.ink{fill:#ebf7ff}.muted{fill:#bdddf3}.accent{fill:#8cd5ff}
.l0{fill:#234968}.l1{fill:#176190}.l2{fill:#2189c6}.l3{fill:#54baff}.l4{fill:#b1e8ff}}
</style>''',box(0,0,720,291,27,'bg'),box(26,22,42,42,15,'l0'),
    '<path d="M34 43h7l5-11 5 22 4-11h5" fill="none" stroke="#368dc7" stroke-width="3" stroke-linejoin="round"/>',
    text(82,52,'GitHub activity',28,700),
    text(692,50,date.fromisoformat(days[-1]['date']).isoformat(),18,500,'muted','end')]
stats = [(len(projects),'Public repos'),
         (sum(r['stargazerCount'] for r in projects.values() if not r['isFork']),'Stars earned'),
         (len({r['primaryLanguage']['name'] for r in projects.values() if r['primaryLanguage']}),'Languages'),
         (cal['totalContributions'],'Contribs · 1 yr')]
for i,(number,label) in enumerate(stats):
    x,y = 24 + (i%2)*161, 84 + (i//2)*96
    svg.extend([box(x,y,153,88,17,'panel'),text(x+16,y+39,f'{number:,}',32,700,'accent'),
                text(x+16,y+69,label,18,500,'muted')])
svg.append(text(372,107,'Last 21 days',21))
for i,day in enumerate(days[:7]):
    name = date.fromisoformat(day['date']).strftime('%a')
    svg.append(text(392+i*47,136,name,15,550,'muted','middle'))
for i,day in enumerate(days):
    level = levels.index(day['contributionLevel'])
    svg.append(box(372+(i%7)*47,146+(i//7)*42,40,37,10,f'l{level}'))
(assets/'activity.svg').write_text('\n'.join(svg+['</svg>','']))
for repo in ('Blrome','Activity-tracker'):
    if repo not in projects:
        continue
    path = assets / (repo.lower()+'.svg')
    stars = int(projects[repo]['stargazerCount'])
    value = str(stars) if stars < 100 else '99+'
    result,n = re.subn(r'(<g id="stars"><text [^>]+>)[^<]*(</text>)',
                       lambda m:m[1]+value+m[2],path.read_text())
    if n != 1:
        raise ValueError('Missing stars field')
    path.write_text(result)
