"""Parse scraped product pages (scraped/pages/*.md) into tools/products.json."""
import json, re, sys, pathlib
sys.stdout.reconfigure(encoding='utf-8')
ROOT = pathlib.Path(__file__).resolve().parent.parent
IMG = re.compile(r'!\[([^\]]*)\]\((https://admin\.myfitspark\.com/uploads/[^)]+)\)')

def words(s): return set(re.findall(r'[a-z0-9]+', s.lower())) - {'the','a','and','with','of','to','for','your','in','dash','cam','camera','dashcam','every'}

def parse(path):
    t = path.read_text(encoding='utf-8')
    src = re.search(r'source: (\S+)', t).group(1)
    d = {'file': path.stem, 'url': src}
    d['h1'] = re.sub(r'[*!]|\[.*', '', re.search(r'^# (.+)$', t, re.M).group(1)).strip()
    prices = re.findall(r'₹ ([\d,]+)', t)
    d['price'], d['mrp'] = prices[0], prices[1]
    m = re.search(r'\[(\d\.\d).*?\[(\d+) Reviews', t, re.S); d['rating'], d['reviews'] = m.groups()
    d['slider'] = list(dict.fromkeys(u for a, u in IMG.findall(t) if '/slider_images/' in u))
    d['overview'] = list(dict.fromkeys(u for a, u in IMG.findall(t) if '/overviewImages/' in u))
    d['main'] = [u for a, u in IMG.findall(t) if '/product_main_image/' in u]
    # features: "#### kicker\n\n### heading\n\nparagraph"
    lines = t.split('\n')
    feats = []
    for i, ln in enumerate(lines):
        if ln.startswith('#### ') and i + 2 < len(lines) and lines[i + 2].startswith('### '):
            para = next((l for l in lines[i + 3:i + 8] if l.strip() and not l.startswith(('!', '#'))), '')
            feats.append({'kicker': ln[5:].strip(), 'title': lines[i + 2][4:].strip(), 'text': para.strip(), 'line': i})
    fimgs = [(i, a, u) for i, l in enumerate(lines) for a, u in IMG.findall(l) if '/feature_image/' in u]
    used = set()
    for f in feats:
        key = words(f['kicker'] + ' ' + f['title'])
        best = max(fimgs, key=lambda x: (len(key & words(x[1])), -abs(x[0] - f['line'])), default=None)
        if best and best[2] not in used and (key & words(best[1])):
            f['img'] = best[2]
        else:  # nearest unused image after the text
            f['img'] = next((u for i, a, u in fimgs if i > f['line'] and u not in used), None)
        used.add(f['img']); del f['line']
    d['features'] = feats
    d['fimgs'] = [[a, u] for i, a, u in fimgs]
    spec = re.search(r'Specs\n\n\|.*?\n\| --- \| --- \|\n((?:\|.*\|\n?)+)', t)
    d['specs'] = [[c.strip() for c in r.strip('|').split('|', 1)] for r in spec.group(1).strip().split('\n')] if spec else []
    revs = []
    sec = t[t.find('\n## Reviews'):]
    sec = sec[:sec.find('[See All Reviews]')] if '[See All Reviews]' in sec else sec
    for block in re.split(r'^### ', sec, flags=re.M)[1:]:
        lines = block.split('\n')
        m = re.match(r'(.+?) \d+ days ago', lines[0])
        if not m:
            continue
        title, body = '', []
        for ln in lines[1:]:
            if ln.strip() == '##### Recommend':  # a badge, not the review's title
                continue
            if ln.startswith('##### ') and not title:
                title = re.sub(r'^5\.0 out of 5 stars ', '', ln[6:]).strip()
            elif re.fullmatch(r'[A-Z]{1,2}', ln.strip()) or ln.startswith('!['):
                break
            elif ln.strip() and ln.strip() != 'Review:':
                body.append(ln.strip())
        if title and body:
            revs.append({'name': m.group(1).strip(), 'title': title, 'text': '\n'.join(body)})
    d['reviews_list'] = revs
    return d

out = [parse(p) for p in sorted((ROOT / 'scraped/pages').glob('*__*.md'))]
(ROOT / 'tools/products.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
for d in out:
    print(d['file'], d['price'], d['mrp'], d['rating'], d['reviews'], 'slides', len(d['slider']), 'feats', len(d['features']), 'noimg', sum(1 for f in d['features'] if not f['img']), 'specs', len(d['specs']), 'revs', len(d['reviews_list']))
