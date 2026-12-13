"""Read products that have no scraped markdown (the Dolphin 2.0 packs) from the store's embedded Next.js data
into tools/products_extra.json, in the same shape tools/extract.py writes. build.py merges both files.

Run: python -I tools/extract_store.py
"""
import json, pathlib, re, sys, urllib.request

sys.stdout.reconfigure(encoding='utf-8')
ROOT = pathlib.Path(__file__).resolve().parent.parent
UP = 'https://admin.myfitspark.com/uploads/'
PAGES = ['cameras/dolphin-2-action-camera-creator-pack', 'cameras/dolphin-2-action-camera-standard-pack']


def payload(html):
    chunks = re.findall(r'self\.__next_f\.push\(\[1,"(.*?)"\]\)</script>', html, re.S)
    return ''.join(json.loads('"' + c + '"') for c in chunks)


def obj_at(s, i):
    """The JSON object that opens at s[i] ('{'), decoded."""
    return json.JSONDecoder().raw_decode(s, i)[0]


def parse(path):
    req = urllib.request.Request('https://myfitspark.com/' + path, headers={'User-Agent': 'Mozilla/5.0'})
    s = payload(urllib.request.urlopen(req, timeout=30).read().decode('utf-8'))
    slug = path.rsplit('/', 1)[1]
    p = obj_at(s, s.rfind('{"id"', 0, s.find(f'"slug":"{slug}","sku"')))  # the product record, not a breadcrumb
    hl = (p.get('product_highlights') or {}).get('cards') or []
    feats = [dict(kicker=c['badge'], title=m['title'], text=m['description'].replace('—', ', '),  # house style: no dashes
                  img=UP + 'product_highlights/' + m['image'])
             for c in hl for m in c['modal_content']]
    cmp_ = obj_at(s, s.find('{"compare_category"'))
    mine = next(x for x in cmp_['products'] if x['product_slug'] == slug)
    specs = [[r['category_name'], ', '.join(v for v in (r['name'], r['value']) if v)] for r in mine['compare_data']
             # the store copies the Creator Pack's contents onto the Standard Pack: drop a pack row naming another pack
             if not (r['category_name'].startswith('Pack') and r['name'].split()[0].lower() not in p['name'].lower())]
    inr = lambda v: f"{int(float(v)):,}"
    return dict(file=path.replace('/', '__'), url='https://myfitspark.com/' + path, h1=p['name'],
                price=inr(p['price']), mrp=inr(p['mrp']), rating='0', reviews='0',
                slider=[], overview=[UP + 'product/overviewImages/' + o['image'] for o in p.get('overview_images') or []],
                main=[], features=feats, fimgs=[[f['title'], f['img']] for f in feats], specs=specs, reviews_list=[])


out = [parse(p) for p in PAGES]
assert all(d['features'] and d['specs'] for d in out), 'store page shape changed'
(ROOT / 'tools/products_extra.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
for d in out:
    print(d['file'], d['price'], d['mrp'], 'feats', len(d['features']), 'specs', len(d['specs']))
