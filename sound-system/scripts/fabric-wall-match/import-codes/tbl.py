import re,html,sys
t=open(sys.argv[1],encoding='utf-8',errors='replace').read()
m=re.search(r'(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)',t)
print('# query time on page:',m.group(1) if m else None)
rows=re.findall(r'<tr[^>]*>(.*?)</tr>',t,flags=re.S)
def clean(c):
    c=re.sub(r'<br\s*/?>',' / ',c); c=re.sub(r'<[^>]+>',' ',c); return re.sub(r'\s+',' ',html.unescape(c)).strip()
for r in rows:
    cells=[clean(c) for c in re.findall(r'<td[^>]*>(.*?)</td>',r,flags=re.S)]
    if cells and re.match(r'\d{4}\.\d\d\.\d\d\.\d\d-\d',cells[0]) and len(cells)>=4:
        print(' | '.join(cells))
