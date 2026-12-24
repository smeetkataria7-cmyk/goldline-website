import re,html,json,sys
SRC='/home/user/goldline-repo/'
pages={'printers':'printers','computers':'computers','apple':'apple','samsung':'samsung-smart','targus':'targus-bags','seagate':'seagate-page'}
out={}
def clean(s): return html.unescape(re.sub(r'<[^>]+>','',s)).replace('\xa0',' ').strip()
for key,f in pages.items():
    t=open(SRC+f+'.aspx.html',errors='ignore').read()
    toks=[]
    for m in re.finditer(r'(?s)(?P<grp><h1>(.{2,80}?)\s*-\s*\(Showing \d+ products\))|(?P<card><div class="(?:[a-z]+_)?note_detail">.*?conditionapply)',t):
        if m.group('grp'):
            toks.append(('g',clean(m.group(2))))
        else:
            c=m.group('card')
            name=clean(re.search(r'<h2>(.*?)</h2>',c,re.S).group(1))
            col=re.search(r'<h6>(.*?)</h6>',c,re.S); col=clean(col.group(1)).strip('()') if col else ''
            img=re.search(r'<img src="([^"]+)"',c); img=img.group(1) if img else ''
            specs=[clean(x).lstrip('→').strip() for x in re.findall(r'<h6>(&rarr;.*?)</h6>',c,re.S)]
            specs=[s for s in specs if s and 'Cash on Delivery' not in s]
            toks.append(('c',dict(name=name,color=col,img=img,specs=specs)))
    groups=[];cur=None
    for k,v in toks:
        if k=='g': cur={'title':v,'items':[]}; groups.append(cur)
        elif cur: cur['items'].append(v)
    out[key]=groups
    print(key,[(g['title'],len(g['items'])) for g in groups],file=sys.stderr)
json.dump(out,open('products.json','w'),indent=1)
