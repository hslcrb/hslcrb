"""Render an explicitly dated GitHub calendar snapshot. No network or credentials."""
import datetime as dt
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
source = json.loads((ROOT / 'docs/profile/contributions-2026-12-11.json').read_text())
days = source['days']
assert len({d['date'] for d in days}) == len(days)
first, last = (dt.date.fromisoformat(days[i]['date']) for i in (0, -1))
assert (last-first).days + 1 == len(days)
counts = [0 if d['tooltip'].startswith('No contributions') else int(re.match(r'([\d,]+)', d['tooltip'])[1].replace(',', '')) for d in days]
total = sum(counts)
assert int(re.search(r'[\d,]+', source['heading'])[0].replace(',', '')) == total
assert all(d['level'] in range(5) for d in days)
themes = {
    '': {'bg':'#F4F6FF', 'text':'#142650', 'muted':'#4B608A', 'colors':['#E5EAF8','#D4C8FA','#AA91F0','#7855E8','#49349D']},
    '-dark': {'bg':'#14203D', 'text':'#F4F6FF', 'muted':'#B8C6E8', 'colors':['#253354','#463D78','#7259BA','#A283EE','#D0BAFF']},
}
for suffix, t in themes.items():
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="330" viewBox="0 0 1200 330" role="img" aria-labelledby="title desc">',
         '<title id="title">GitHub contribution calendar, snapshot 2026-12-11</title>',
         f'<desc id="desc">{total:,} contributions in the GitHub displayed calendar from {first} to {last}. This is a dated snapshot, not a live counter. Each cell preserves GitHub\'s displayed intensity level. Contribution counts do not measure code quality.</desc>',
         f'<rect width="1200" height="330" rx="24" fill="{t["bg"]}"/>',
         f'<g font-family="Arial, sans-serif" fill="{t["text"]}">',
         '<text x="40" y="49" font-size="30" font-weight="700">GitHub activity</text>',
         f'<text x="40" y="81" font-size="20" fill="{t["muted"]}">{first.isoformat()} to {last.isoformat()}</text>',
         f'<text x="1158" y="48" text-anchor="end" font-size="38" font-weight="700">{total:,}</text>',
         f'<text x="1158" y="79" text-anchor="end" font-size="20" fill="{t["muted"]}">contributions</text>']
    for n, (day, count) in enumerate(zip(days, counts)):
        date = dt.date.fromisoformat(day['date']); week=n//7; weekday=(date.weekday()+1)%7
        x=64+week*20; y=126+weekday*20
        out.append(f'<rect x="{x}" y="{y}" width="16" height="16" rx="3" fill="{t["colors"][day["level"]]}"><title>{day["date"]}: {html.escape(day["tooltip"])}</title></rect>')
        if date.day==1 or n==0:
            label=date.strftime('%b')
            out.append(f'<text x="{x}" y="114" font-size="17" fill="{t["muted"]}">{label}</text>')
    for i,label in [(1,'M'),(3,'W'),(5,'F')]:
        out.append(f'<text x="32" y="{139+i*20}" font-size="15" fill="{t["muted"]}">{label}</text>')
    out.append(f'<text x="40" y="305" font-size="19" fill="{t["muted"]}">Snapshot 2026-12-11</text>')
    out.append(f'<text x="906" y="305" font-size="17" fill="{t["muted"]}">Less</text>')
    for level,color in enumerate(t['colors']):out.append(f'<rect x="{953+level*24}" y="288" width="18" height="18" rx="3" fill="{color}"/>')
    out.append(f'<text x="1088" y="305" font-size="17" fill="{t["muted"]}">More</text></g></svg>')
    path=ROOT/'images'/f'contributions-2026-12-11{suffix}.svg';path.write_text('\n'.join(out)+'\n')
print(json.dumps({'source':source['source'],'days':len(days),'total':total,'active_days':sum(c>0 for c in counts),'max_day':max(counts),'status':'source total, dates and intensity levels validated'},ensure_ascii=False))
