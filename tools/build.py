"""Build every page except index.html into site/ from tools/products.json and the facts below.

Run: python -I tools/build.py   (after tools/extract.py)
Every link stays on this site; the cart keeps items in the browser until checkout is connected.
"""
import html, json, pathlib, re, sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / 'site'
DATA = {d['file']: d for f in ('products.json', 'products_extra.json')  # extra: tools/extract_store.py
        for d in json.loads((ROOT / 'tools' / f).read_text(encoding='utf-8'))}
E = html.escape
UP = 'https://admin.myfitspark.com/uploads/product/'
SMALL = UP + 'product_small_image/'

CATS = {
    'action': dict(slug='action-cameras', name='Action cameras', line='Real 4K cameras with the accessories in the box.',
                   title='Action cameras: EAGLE i15 Pro Max, Dolphin 1.0, EAGLE i12',
                   facts=[('Accessories in the box', 'Up to 25 pieces with the EAGLE i15 Pro Max: housing, two batteries, a dock and mounts.'),
                          ('The right memory card', 'U3 A2 cards from Lexar or SanDisk. Samsung cards are not supported.'),
                          ('One-year warranty', 'Repairs are handled at the FitSpark service centre in Delhi.')]),
    'dash': dict(slug='dash-cameras', name='Dash cameras', line='Front and rear recording, with ADAS on the Pro models.',
                 title='Dash cameras: DC-102 Pro+, DC-101 ProADAS, DC-101 WiFi Duo',
                 facts=[('Hardwire kit included', 'Worth ₹3,500, free with the DC-102 Pro+ and DC-101 ProADAS for 24-hour parking mode.'),
                        ('Fitted at your door', 'Installation support is ₹999, wired so parking mode works.'),
                        ('The right memory card', 'Lexar Silver Plus or SanDisk Extreme, 128 to 256 GB.')]),
    'projector': dict(slug='projectors', name='Projectors', line='CINEMAGIC, with a fully sealed optical engine.',
                      title='CINEMAGIC projectors: 101, 102 PRO, 103 AIR',
                      facts=[('Sealed optical engine', 'No dust spots and no LCD burnout, running under 30 dB.'),
                             ('True 4K from a FireStick', 'EDID 2.1 passes the 4K signal straight through.'),
                             ('Pick-up and drop warranty', 'Free doorstep pick-up and drop for warranty service across India.')]),
}

# slug, category, name, scraped file, card image, one line, key specs, features to show, review video
PRODUCTS = [
    dict(slug='eagle-i15-pro-max', cat='action', name='EAGLE i15 Pro Max', file='cameras__eagle-i15-pro-max-action-camera-creator-pack',
         img='1750594357_6857f33542463.png', line='Real 4K30, EIS 2.0 and two touch screens.',
         keys=[('Video', '4K30'), ('Stabilisation', 'EIS 2.0'), ('Main screen, touch', '2.0 in'), ('Waterproof, with case', '30 m')],
         pick=[0, 1, 2, 3, 4, 6], yt=('uFrTWZfYYeU', 'EAGLE i15 Pro Max against the DJI Osmo Action 6', 'Kunal Malhotra')),
    dict(slug='dolphin-1', cat='action', name='Dolphin 1.0', file='cameras__dolphin-1-action-camera-creator-pack',
         img='1765886950_69414be606ee7.png', line='EIS 3.0, a borderless 2.2 inch screen and wireless mic support.',
         keys=[('Video', '4K30'), ('Stabilisation', 'EIS 3.0'), ('Main screen, touch', '2.2 in'), ('Waterproof', 'No')],
         pick=[0, 1, 2, 3, 4], yt=('LOsw2ADxVnw', 'Best 4K action camera under ₹12,000', 'Kunal Malhotra')),
    dict(slug='dolphin-2-creator', cat='action', name='Dolphin 2.0 Creator Pack', file='cameras__dolphin-2-action-camera-creator-pack',
         img='1796733700_6b17fb04afd8b.webp', line='Real 4K, Horizon Lock EIS and 30 m waterproofing, with 20+ mounts.',
         keys=[('Video', '4K30'), ('Stabilisation', 'Horizon Lock'), ('Main screen, touch', '2.2 in'), ('Waterproof, with case', '30 m')],
         pick=[0, 2, 3, 4, 6, 7], yt=None),
    dict(slug='dolphin-2-standard', cat='action', name='Dolphin 2.0 Standard Pack', file='cameras__dolphin-2-action-camera-standard-pack',
         img='1796730585_6b17eed9e1edd.webp', line='Real 4K, Horizon Lock EIS and 30 m waterproofing.',
         keys=[('Video', '4K30'), ('Stabilisation', 'Horizon Lock'), ('Main screen, touch', '2.2 in'), ('Waterproof, with case', '30 m')],
         pick=[0, 2, 3, 4, 6, 7], yt=None),
    dict(slug='eagle-i12', cat='action', name='EAGLE i12', file='cameras__eagle-i12-action-camera-bundle-pack',
         img='1757589262_68c2af0e0b5ca.png', line='Real 4K and 20 MP, with a built-in flashlight.',
         keys=[('Video', '4K'), ('Photo', '20 MP'), ('Screen', '2.0 in'), ('Battery', '850 mAh')], pick=[], yt=None),
    dict(slug='wireless-mic', cat='action', name='Wireless MIC WL-101', file='accessories__wireless-mic-for-dolphin-10',
         img='1757590070_68c2b23651199.png', line='A wireless mic made for Dolphin cameras, 1.0 and 2.0.',
         keys=[('Battery', '8 h'), ('Sampling', '48 kHz'), ('Range', '50 Hz to 18 kHz'), ('Works with', 'Dolphin 1.0, 2.0')], pick=[], yt=None),
    dict(slug='dc-102-pro', cat='dash', name='DC-102 Pro+', file='dashcamera__dc-102-pro-dash-cam',
         img='1757598455_68c2d2f760a43.jpg', line='Real 2.7K HDR front, Full HD rear and four ADAS alerts.',
         keys=[('Front video', '2.7K HDR'), ('Sony Starvis IMX335', '5 MP'), ('ADAS alerts', '4'), ('Screen', '3.16 in')],
         pick=[0, 1, 3, 4, 7, 8], yt=('FbMBD14YiU4', 'Best 2.7K dual channel dash cam: DC-102 Pro+', 'Gizmobeep')),
    dict(slug='dc-101-proadas', cat='dash', name='DC-101 ProADAS', file='dashcamera__dc-101-proadas-dash-cam',
         img='1750599947_6858090b02744.png', line='Real 2K front, Full HD rear, GPS and Pro ADAS.',
         keys=[('Front video', '2K'), ('Sensor', '4 MP'), ('ADAS alerts', '4'), ('Screen', '2.7 in')], pick=[0, 1, 3, 4, 6, 9], yt=None),
    dict(slug='dc-101-wifi-duo', cat='dash', name='DC-101 WiFi Duo', file='dashcamera__dc-101-wifi-duo-dash-cam',
         img='1750598693_685804257224a.png', line='Real 2K front, Full HD rear, and the app over WiFi.',
         keys=[('Front video', '2K'), ('Sensor', '4 MP'), ('ADAS alerts', 'None'), ('GPS', 'No')], pick=[0, 1, 2, 3, 6, 9], yt=None),
    dict(slug='cinemagic-101', cat='projector', name='CINEMAGIC 101', file='projector__cinemagic-101-projector',
         img='1757588619_68c2ac8b3a302.png', line='900 ANSI lumens, HDR10 and WiFi 6.',
         keys=[('Brightness, ANSI lumens', '900'), ('Largest picture', '120 in'), ('Speakers', '2 × 5 W'), ('Autofocus', '3 s')],
         pick=[3, 6, 7, 8, 11, 12], yt=None),
    dict(slug='cinemagic-102-pro', cat='projector', name='CINEMAGIC 102 PRO', file='projector__cinemagic-102-pro-projector',
         img='1782813744_6a439430904db.png', line='Native 1080p and 600 ANSI lumens, in a body that tilts.',
         keys=[('Brightness, ANSI lumens', '600'), ('Largest picture', '300 in'), ('Speakers', '2 × 5 W'), ('Weight', '3.2 kg')],
         pick=[0, 1, 2, 3, 4, 6], yt=('Jz4jSDE3Z3Q', 'Lumio Arc 7 against the CINEMAGIC 102 PRO', 'True Techy')),
    dict(slug='cinemagic-103-air', cat='projector', name='CINEMAGIC 103 AIR', file='projector__cinemagic-103-air-projector',
         img='1782814189_6a4395ed256f8.png', line='1.6 kg and 250 ANSI lumens, for any wall in the house.',
         keys=[('Brightness, ANSI lumens', '250'), ('Largest picture', '150 in'), ('Speaker', '1 × 3 W'), ('Weight', '1.6 kg')],
         pick=[0, 1, 2, 3, 4], yt=('XtgxMoiEVHQ', 'CINEMAGIC 103 AIR review', 'Techiebeez India')),
]
for p in PRODUCTS:
    d = DATA[p['file']]
    p.update(price=d['price'], rating=d['rating'], reviews=d['reviews'], data=d)

VIDEOS = [('uFrTWZfYYeU', 'EAGLE i15 Pro Max against the DJI Osmo Action 6', 'Kunal Malhotra, 1.53M subscribers'),
          ('LOsw2ADxVnw', 'Best 4K action camera under ₹12,000: Dolphin 1.0', 'Kunal Malhotra, 1.53M subscribers'),
          ('n1MsuOuQ4YY', 'A first accident, caught on a FitSpark dash camera', 'Technical Gyan, 650K subscribers'),
          ('FbMBD14YiU4', 'Best 2.7K dual channel dash cam: DC-102 Pro+', 'Gizmobeep, 320K subscribers'),
          ('Jz4jSDE3Z3Q', 'Lumio Arc 7 against the CINEMAGIC 102 PRO', 'True Techy, 391K subscribers'),
          ('XtgxMoiEVHQ', 'CINEMAGIC 103 AIR review', 'Techiebeez India, 733K subscribers')]

BLOG = [('Best projector for home: a buying guide for HD projectors', '17 March 2026'),
        ('How dash cams improve road safety and driving records', '16 March 2026'),
        ('Car dashboard camera prices: budget dash cams in 2026', '13 March 2026'),
        ('Dash cam features to check before buying in India', '11 March 2026'),
        ('Budget action cameras with 4K features', '7 March 2026'),
        ('What to look for when choosing an action camera', '5 March 2026'),
        ('The best vlogging camera for beginners', '28 February 2026'),
        ('4K action cameras: what to know before buying', '25 February 2026'),
        ('Couch, popcorn, CINEMAGIC: a movie night setup', '9 February 2026')]

NAV = [('action-cameras', 'Action cameras'), ('dash-cameras', 'Dash cameras'), ('projectors', 'Projectors'), ('support', 'Support')]


def head(title, desc, current=''):
    links = ''.join(f'<li><a href="./{s}.html"{" aria-current=\"page\"" if s == current else ""}>{n}</a></li>' for s, n in NAV)
    return f'''<!doctype html>
<html lang="en-IN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{E(title)} | MyFitSpark</title>
  <meta name="description" content="{E(desc)}">
  <link rel="icon" href="https://admin.myfitspark.com/assets/img/favicon/Fav-icon-f.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;500;600&display=swap">
  <link rel="stylesheet" href="./styles.css?v=12">
  <link rel="stylesheet" href="./fx/magnetic.css?v=12">
  <link rel="stylesheet" href="./fx/spotlight.css?v=12">
  <script>(function(h){{h.classList.add('js');try{{if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;if(!sessionStorage.getItem('fs-seen'))h.classList.add('is-covered','is-loading');else if(sessionStorage.getItem('fs-nav'))h.classList.add('is-covered');sessionStorage.removeItem('fs-nav')}}catch(e){{}}}})(document.documentElement);</script>
</head>
<body>
  <div class="curtain" aria-hidden="true"><img class="curtain__logo" src="./logo.svg" alt="" width="220" height="38"><span class="curtain__bar"></span></div>
  <a class="skip" href="#main">Skip to content</a>
  <div class="announce">
    <p class="container announce__inner">Free ₹3,500 hardwire kit with two dash cams. <a href="./dash-cameras.html">Compare dash cams</a></p>
  </div>
  <header class="nav">
    <div class="container nav__inner">
      <a class="nav__brand" href="./" aria-label="MyFitSpark home">
        <span class="nav__logo" aria-hidden="true"></span>
      </a>
      <nav aria-label="Main">
        <ul class="nav__links">{links}</ul>
      </nav>
      <div class="nav__tools">
        <a class="nav__login" href="./login.html">Log in</a>
        <a class="nav__cart" href="./cart.html" aria-label="Cart">
          <svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false"><path d="M6 8h12l-1 12H7L6 8Z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/><path d="M9 8V6a3 3 0 0 1 6 0v2" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>
          <span class="nav__count num" data-cart-count hidden>0</span>
        </a>
      </div>
    </div>
  </header>
  <main id="main">
'''


# The homepage owns the footer and scripts; every page reuses them as they are.
FOOT = (SITE / 'index.html').read_text(encoding='utf-8')
FOOT = FOOT[FOOT.index('  </main>'):]


def page(slug, title, desc, body, current=''):
    (SITE / f'{slug}.html').write_text(head(title, desc, current) + body + FOOT, encoding='utf-8')


# Brand lines rewritten where the original used dashes or buzzwords; facts unchanged.
REWRITE = {
    ('eagle-i15-pro-max', 0): ('Real 4K with a Sony sensor', 'A Sony sensor, a premium lens assembly and reduced heating.'),
    ('dolphin-1', 2): ('Image stabilisation with EIS 3.0', 'Get super smooth videos.'),
    ('dc-101-wifi-duo', 0): ('Review footage on the dash', 'A bright 2.7 inch screen to navigate menus and play back recordings from your dashboard.'),
    ('cinemagic-101', 3): ('An advanced colour engine that keeps red truly red and black truly black', 'Accurate tones and deeper contrast, with no washed-out pinks or dull greys.'),
    ('cinemagic-101', 6): ('HDMI ARC, USB, Ethernet and 3.5 mm', 'Plug in streaming sticks, consoles and sound systems.'),
    ('cinemagic-101', 7): ('WiFi 6, far ahead of standard 2.4G WiFi', 'Smoother streaming and faster downloads.'),
    ('cinemagic-101', 8): ('A fully sealed optical engine keeps dust out', 'No dust spots and no loss of picture over time, with zero maintenance.'),
}
# Reviews are quoted as written, so ones that break the copy rules are skipped rather than edited.
SKIP = re.compile(r'[–—☀-➿🌀-🫿]|seamless|effortless|best.in.class|elevate|unlock|game changer|say goodbye', re.I)


def first_sentence(t):
    m = re.match(r'(.+?[.!?])(\s|$)', t.strip())
    return (m.group(1) if m else t).strip()


def card(p, h='h3'):
    return f'''
        <article class="card" data-reveal>
          <a class="card__media" href="./{p['slug']}.html" tabindex="-1" aria-hidden="true"><img src="{SMALL}{p['img']}" alt="" loading="lazy"></a>
          <{h} class="card__name"><a class="name-link" href="./{p['slug']}.html">{E(p['name'])}</a></{h}>
          <p class="card__line">{E(p['line'])}</p>
          <p class="card__price num">₹{p['price']}</p>
          <div class="actions actions--centre">
            <a class="btn btn--primary btn--sm" href="./{p['slug']}.html" data-add="{p['slug']}">Add to cart</a>
            <a class="btn btn--outline btn--sm" href="./{p['slug']}.html">See specs</a>
          </div>
        </article>'''


def video(v, lead=False):
    vid, title, by = v
    q = 'maxresdefault'  # 1280x720; every listed video has one
    return f'''
          <a class="video{" video--lead" if lead else ""}" href="https://www.youtube.com/watch?v={vid}">
            <img src="https://i.ytimg.com/vi/{vid}/{q}.jpg" alt="" loading="lazy">
            <span class="video__title">{E(title)}</span>
            <span class="video__by">{E(by)}</span>
          </a>'''


def product(p):
    d, c = p['data'], CATS[p['cat']]
    keys = ''.join(f'<div><dt>{E(k)}</dt><dd class="num">{E(v)}</dd></div>' for k, v in p['keys'])
    feats = [dict(zip(('title', 'text'), REWRITE.get((p['slug'], i)) or (d['features'][i]['title'], first_sentence(d['features'][i]['text']))), img=d['features'][i]['img']) for i in p['pick']]
    if feats:
        rows = ''.join(f'''
          <article class="feature" data-reveal>
            <img class="feature__img" src="{f['img']}" alt="{E(f['title'])}" loading="lazy">
            <div class="feature__copy">
              <h3 class="feature__title">{E(f['title'])}</h3>
              <p>{E(f['text'])}</p>
            </div>
          </article>''' for f in feats)
        overview = f'<div class="features">{rows}\n        </div>'
    else:  # these two pages tell their story only in captioned images
        imgs = [(a, u) for a, u in d['fimgs'] if a][:6]
        overview = '<div class="gallery">' + ''.join(f'\n          <img src="{u}" alt="{E(a)}" loading="lazy" data-reveal>' for a, u in imgs) + '\n        </div>'
    specs = ''.join(f'\n          <div><dt>{E(k)}</dt><dd>{E(v)}</dd></div>' for k, v in d['specs'])
    revs = [r for r in d['reviews_list'] if 80 < len(r['text']) < 700 and not SKIP.search(r['title'] + r['text'])][:3]
    reviews = ''.join(f'''
          <figure class="review">
            <h3 class="review__title">{E(r['title'])}</h3>
            <blockquote>{"".join(f"<p>{E(x.strip())}</p>" for x in r["text"].split(chr(10)) if x.strip())}</blockquote>
            <figcaption>{E(r['name'])}</figcaption>
          </figure>''' for r in revs)
    vid = f'''
    <section class="section" aria-labelledby="watch-title">
      <div class="container">
        <h2 id="watch-title" class="section-title">Reviewed on camera</h2>
        <div class="watch">{video((p['yt'][0], p['yt'][1], p['yt'][2]), lead=True)}
        </div>
      </div>
    </section>''' if p['yt'] else ''
    sibs = [x for x in PRODUCTS if x['cat'] == p['cat'] and x is not p][:4]  # cards--4 is the widest grid rule
    body = f'''    <section class="phero" aria-labelledby="ptitle">
      <div class="container phero__inner">
        <div class="phero__media"><img src="{SMALL}{p['img']}" alt="{E(p['name'])}" fetchpriority="high"></div>
        <div class="phero__copy">
          <p class="crumb"><a href="./{c['slug']}.html">{c['name']}</a></p>
          <h1 id="ptitle" class="page-title">{E(p['name'])}</h1>
          <p class="lede">{E(p['line'])}</p>
          <p class="phero__price num">₹{p['price']}</p>
          <div class="actions">
            <a class="btn btn--primary" href="./cart.html" data-add="{p['slug']}" data-go="cart">Add to cart</a>
            <a class="btn btn--outline" href="#specs" data-scroll>See the specs</a>
          </div>
          <p class="phero__note">{f"Rated {p['rating']} from {p['reviews']} reviews" if p['reviews'] != '0' else 'New launch'}. Free shipping across India.</p>
        </div>
      </div>
    </section>

    <nav class="subnav" aria-label="On this page">
      <div class="container subnav__inner">
        <span class="subnav__name">{E(p['name'])}</span>
        <ul class="subnav__links">
          <li><a href="#overview" data-scroll>Overview</a></li>
          <li><a href="#specs" data-scroll>Specs</a></li>{'''
          <li><a href="#reviews" data-scroll>Reviews</a></li>''' if revs else ''}
        </ul>
        <a class="btn btn--primary btn--sm" href="./cart.html" data-add="{p['slug']}" data-go="cart">Add to cart</a>
      </div>
    </nav>

    <section class="section" id="overview" aria-labelledby="overview-title">
      <div class="container">
        <h2 id="overview-title" class="visually-hidden">Overview</h2>
        <dl class="keys">{keys}</dl>
        {overview}
      </div>
    </section>
{vid}
    <section class="section section--soft" id="specs" aria-labelledby="specs-title">
      <div class="container split">
        <h2 id="specs-title" class="section-title">Specs</h2>
        <dl class="spec-table">{specs}
        </dl>
      </div>
    </section>
''' + (f'''
    <section class="section" id="reviews" aria-labelledby="reviews-title">
      <div class="container">
        <h2 id="reviews-title" class="section-title">Rated {p['rating']} from {p['reviews']} reviews</h2>
        <div class="reviews">{reviews}
        </div>
      </div>
    </section>
''' if revs else '') + f'''
    <section class="section section--rule" aria-labelledby="more-title">
      <div class="container">
        <h2 id="more-title" class="section-title">More {c['name'].lower()}</h2>
        <div class="cards cards--{len(sibs)}">{"".join(card(x) for x in sibs)}
        </div>
      </div>
    </section>
'''
    page(p['slug'], f"{p['name']}: {p['line'].rstrip('.')}", f"{p['name']}. {p['line']} ₹{p['price']}, free shipping across India.", body, c['slug'])


def category(key):
    c = CATS[key]
    items = [p for p in PRODUCTS if p['cat'] == key]
    facts = ''.join(f'\n          <div class="band__item"><h3 class="band__title">{E(t)}</h3><p>{E(x)}</p></div>' for t, x in c['facts'])
    vids = [v for v in VIDEOS if any(p['yt'] and p['yt'][0] == v[0] for p in items)]
    vsec = f'''
    <section class="section" aria-labelledby="cat-vids">
      <div class="container">
        <h2 id="cat-vids" class="section-title">Reviewed on camera</h2>
        <div class="vgrid">{"".join(video(v) for v in vids)}
        </div>
      </div>
    </section>''' if vids else ''
    body = f'''    <section class="phead" aria-labelledby="ctitle">
      <div class="container">
        <h1 id="ctitle" class="page-title">{c['name']}</h1>
        <p class="lede">{E(c['line'])}</p>
      </div>
    </section>
    <section class="section section--tight" aria-label="{c['name']}">
      <div class="container">
        <div class="cards cards--{len(items)}">{"".join(card(p, 'h2') for p in items)}
        </div>
      </div>
    </section>
    <section class="band" aria-labelledby="cat-facts">
      <div class="container">
        <h2 id="cat-facts" class="visually-hidden">Good to know</h2>
        <div class="band__grid">{facts}
        </div>
      </div>
    </section>{vsec}
'''
    page(c['slug'], c['title'], f"{c['name']} from MyFitSpark. {c['line']} Free shipping across India.", body, c['slug'])


FAQ = [('How do I pay?', 'Orders are prepaid through a secure gateway: card, EMI on cards, net banking, wallets and UPI.'),
       ('When does my order ship?', 'Within two working days, and it arrives in five to seven. The tracking ID comes by email.'),
       ('Can I cancel or return an order?', 'Orders cannot be cancelled once placed, and there are no returns. A unit that arrives defective is replaced if you report it within 24 hours, and one that stops working within seven days is replaced with a fresh unit after inspection.'),
       ('What does the warranty cover?', 'Manufacturing defects for one year from the invoice date. Accessories are not covered, and you need the invoice.'),
       ('How do I send a product for repair?', 'Ship action cameras and dash cams to the service centre in Delhi. Projectors are picked up from your door, in their original box.'),
       ('Which memory card should I use?', 'For action cameras, a U3 A2 card from Lexar or SanDisk. For dash cams, Lexar Silver Plus or SanDisk Extreme, 128 to 256 GB.'),
       ('Does the wireless mic work with every camera?', 'No. The WL-101 pairs only with the Dolphin 1.0.')]


def field(id_, label, kind='text', auto='', opts=None):
    if opts:
        o = ''.join(f'<option>{E(x)}</option>' for x in opts)
        return f'\n            <div class="field"><label for="{id_}">{label}</label><select id="{id_}" name="{id_}" required><option value="">Choose one</option>{o}</select></div>'
    if kind == 'textarea':
        return f'\n            <div class="field field--wide"><label for="{id_}">{label}</label><textarea id="{id_}" name="{id_}" rows="5" required></textarea></div>'
    a = f' autocomplete="{auto}"' if auto else ''
    return f'\n            <div class="field"><label for="{id_}">{label}</label><input id="{id_}" name="{id_}" type="{kind}"{a} required></div>'


def form(name, fields, button):
    # data-endpoint stays empty until a real backend exists; main.js then explains how to reach support instead
    return f'''<form class="form" data-endpoint="" novalidate>
          <div class="form__grid">{"".join(fields)}
          </div>
          <button class="btn btn--primary" type="submit">{button}</button>
          <p class="form__help" id="{name}-help" aria-live="polite"></p>
        </form>'''


def support():
    faq = ''.join(f'\n          <details class="faq"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in FAQ)
    warranty = form('warranty', [field('w-name', 'Full name', auto='name'), field('w-email', 'Email', 'email', 'email'),
                                 field('w-phone', 'Mobile number', 'tel', 'tel'),
                                 field('w-cat', 'Product', opts=['Action camera', 'Dash camera', 'Projector']),
                                 field('w-from', 'Bought from', opts=['myfitspark.com', 'Amazon', 'A shop']),
                                 field('w-date', 'Invoice date', 'date'), field('w-order', 'Order number')], 'Register warranty')
    contact = form('contact', [field('c-name', 'Name', auto='name'), field('c-email', 'Email', 'email', 'email'),
                               field('c-msg', 'How can we help?', 'textarea')], 'Send message')
    body = f'''    <section class="phead" aria-labelledby="stitle">
      <div class="container">
        <h1 id="stitle" class="page-title">Support</h1>
        <p class="lede">Call or write, Monday to Friday, 10 am to 6 pm.</p>
        <div class="actions">
          <a class="btn btn--primary" href="tel:+918882555953">Call +91 88825 55953</a>
          <a class="btn btn--outline" href="mailto:support@myfitspark.com">Email support</a>
        </div>
      </div>
    </section>
    <section class="section section--tight" id="faq" aria-labelledby="faq-title">
      <div class="container split">
        <h2 id="faq-title" class="section-title">Questions</h2>
        <div class="faqs">{faq}
        </div>
      </div>
    </section>
    <section class="section section--soft" id="warranty" aria-labelledby="war-title">
      <div class="container split">
        <div>
          <h2 id="war-title" class="section-title">Register your warranty</h2>
          <p class="aside">One year from the invoice date, wherever you bought it.</p>
        </div>
        {warranty}
      </div>
    </section>
    <section class="section" id="contact" aria-labelledby="con-title">
      <div class="container split">
        <div>
          <h2 id="con-title" class="section-title">Write to us</h2>
          <p class="aside">Dash cam installation at your door is ₹999. Ask here to book it.</p>
        </div>
        {contact}
      </div>
    </section>
'''
    page('support', 'Support, warranty and contact', 'FitSpark support: FAQ, warranty registration and contact. Monday to Friday, 10 am to 6 pm.', body, 'support')


def about():
    body = '''    <section class="story story--page" aria-labelledby="atitle">
      <img class="story__photo" src="https://admin.myfitspark.com/uploads/page/1759927997_68e65ebdb6c30.png" alt="A snowboarder carving down a slope between snow-covered pines" fetchpriority="high">
      <div class="container story__inner">
        <h1 id="atitle" class="story__title">True specs.<br>Nothing fake.</h1>
        <p class="story__text">Started in Delhi in 2019, against inflated spec sheets.</p>
      </div>
    </section>
    <section class="section" aria-labelledby="how-title">
      <div class="container split">
        <h2 id="how-title" class="section-title">Quality first</h2>
        <div class="prose">
          <p>We spend on the parts a listing cannot show: chipsets, sensors, lenses and batteries. Then we print only the numbers the product really delivers.</p>
          <p>The first products were fitness bands and smartwatches, then earphones and speakers. Today it is action cameras, dash cams and home projectors, each one measured against the best known brands in its category.</p>
        </div>
      </div>
    </section>
    <section class="section section--soft" aria-labelledby="facts-title">
      <div class="container">
        <h2 id="facts-title" class="section-title">By the numbers</h2>
        <dl class="keys keys--3">
          <div><dt>Defect ratio</dt><dd class="num">&lt; 1%</dd></div>
          <div><dt>Designs exclusive to FitSpark</dt><dd class="num">100%</dd></div>
          <div><dt>Average rating</dt><dd class="num">4.6+</dd></div>
        </dl>
      </div>
    </section>
    <section class="section" aria-labelledby="aim-title">
      <div class="container split">
        <h2 id="aim-title" class="section-title">Where we are going</h2>
        <div class="prose">
          <p>To be the first choice in the mid-premium segment of every category we make, at a price that still makes sense in India.</p>
          <div class="actions"><a class="btn btn--primary" href="./action-cameras.html">See the cameras</a></div>
        </div>
      </div>
    </section>
'''
    page('about', 'About FitSpark', 'FitSpark India makes action cameras, dash cams and projectors with honest specs. Founded in Delhi in 2019.', body)


def videos():
    body = f'''    <section class="phead" aria-labelledby="vtitle">
      <div class="container">
        <h1 id="vtitle" class="page-title">Reviewed on camera</h1>
        <p class="lede">Independent creators testing FitSpark products on their own channels.</p>
      </div>
    </section>
    <section class="section section--tight" aria-label="Videos">
      <div class="container">
        <div class="vgrid">{"".join(video(v) for v in VIDEOS)}
        </div>
      </div>
    </section>
'''
    page('videos', 'Video reviews', 'YouTube reviews of FitSpark action cameras, dash cams and CINEMAGIC projectors.', body)


def blog():
    rows = ''.join(f'\n          <li class="post"><span class="post__title">{E(t)}</span><span class="post__date">{d}</span></li>' for t, d in BLOG)
    body = f'''    <section class="phead" aria-labelledby="btitle">
      <div class="container">
        <h1 id="btitle" class="page-title">Journal</h1>
        <p class="lede">Buying guides for cameras, dash cams and projectors.</p>
      </div>
    </section>
    <section class="section section--tight" aria-label="Posts">
      <div class="container">
        <ul class="posts">{rows}
        </ul>
      </div>
    </section>
'''
    page('blog', 'Journal: buying guides', 'Guides to choosing an action camera, a dash cam or a home projector in India.', body)


POLICIES = [
    ('shipping', 'Shipping', ['Shipping is free on every order.', 'Orders ship within two working days and arrive in five to seven.', 'Each order goes to one address, and the tracking ID comes by email.', 'A GST invoice is issued for business orders.', 'Orders cannot be cancelled once placed.'], '/shipping'),
    ('returns', 'Returns and replacements', ['There are no returns or refunds.', 'A product that arrives defective is replaced if you report it within 24 hours.', 'A product that stops working within seven days is replaced with a fresh unit after inspection, which takes about 72 hours.'], '/refund-policy'),
    ('warranty-policy', 'Warranty', ['One year from the invoice date, for manufacturing defects.', 'Accessories are not covered, and the invoice is required.', 'Action cameras and dash cams are sent to the Delhi service centre at your cost.', 'Projectors are picked up from your door, in their original packaging.', 'Repaired parts are covered for 30 days or the rest of the warranty, whichever is longer.', 'Physical, water and power surge damage is not covered.'], '/warranty-policy'),
    ('privacy', 'Privacy', ['The policy took effect on 1 April 2025.', 'The site uses Google Analytics and advertising partners.'], '/privacy-policy'),
    ('terms', 'Terms', ['Disputes fall under the courts of Delhi.'], '/terms-condition'),
]


def policies():
    secs = ''.join(f'''
          <section class="policy" id="{s}" aria-labelledby="{s}-t">
            <h2 id="{s}-t" class="policy__title">{t}</h2>
            <ul>{"".join(f"<li>{E(x)}</li>" for x in pts)}</ul>
          </section>''' for s, t, pts, u in POLICIES)
    toc = ''.join(f'<li><a href="#{s}" data-scroll>{t}</a></li>' for s, t, _, _ in POLICIES)
    body = f'''    <section class="phead" aria-labelledby="poltitle">
      <div class="container">
        <h1 id="poltitle" class="page-title">Policies</h1>
        <p class="lede">The short version, with a link to the full text.</p>
      </div>
    </section>
    <section class="section section--tight" aria-label="Policies">
      <div class="container split">
        <nav class="toc" aria-label="Policies"><ul>{toc}</ul></nav>
        <div class="policies">{secs}
        </div>
      </div>
    </section>
'''
    page('policies', 'Shipping, returns, warranty and privacy', 'FitSpark shipping, returns, warranty, privacy and terms, in short.', body)


def catalog():
    # The cart reads product details from here; the page only stores slugs and quantities.
    cat = {p['slug']: dict(name=p['name'], price=int(p['price'].replace(',', '')), img=SMALL + p['img'],
                           url=f"./{p['slug']}.html") for p in PRODUCTS}
    (SITE / 'catalog.js').write_text('window.FS_CATALOG = ' + json.dumps(cat, ensure_ascii=False) + ';' + chr(10), encoding='utf-8')


def cart_page():
    body = '''    <section class="phead" aria-labelledby="carttitle">
      <div class="container">
        <h1 id="carttitle" class="page-title">Your cart</h1>
        <p class="lede">Free shipping across India on every order.</p>
      </div>
    </section>
    <section class="section section--tight" aria-label="Cart contents">
      <div class="container cart" data-cart>
        <div class="cart__items">
          <ul class="cart__list" data-cart-list></ul>
          <div class="cart__empty" data-cart-empty>
            <p class="cart__empty-text">Your cart is empty.</p>
            <noscript><p class="cart__empty-text">The cart needs JavaScript. You can still buy on myfitspark.com.</p></noscript>
            <div class="actions">
              <a class="btn btn--primary" href="./action-cameras.html">Action cameras</a>
              <a class="btn btn--outline" href="./dash-cameras.html">Dash cameras</a>
              <a class="btn btn--outline" href="./projectors.html">Projectors</a>
            </div>
          </div>
        </div>
        <aside class="summary" aria-labelledby="sumtitle" data-cart-summary hidden>
          <h2 id="sumtitle" class="summary__title">Order summary</h2>
          <dl class="summary__rows">
            <div><dt>Subtotal</dt><dd class="num" data-cart-subtotal>₹0</dd></div>
            <div><dt>Shipping</dt><dd>Free</dd></div>
            <div class="summary__total"><dt>Total</dt><dd class="num" data-cart-total>₹0</dd></div>
          </dl>
          <button class="btn btn--primary summary__checkout" type="button" data-checkout>Check out</button>
          <p class="summary__help" data-checkout-help aria-live="polite">Prepaid by card, EMI, net banking, wallet or UPI.</p>
        </aside>
      </div>
    </section>
'''
    page('cart', 'Your cart', 'Your MyFitSpark cart. Free shipping across India.', body)


def login_page():
    login = form('login', [field('l-email', 'Email', 'email', 'email'), field('l-pass', 'Password', 'password', 'current-password')], 'Log in')
    join = form('join', [field('j-name', 'Full name', auto='name'), field('j-email', 'Email', 'email', 'email'),
                         field('j-phone', 'Mobile number', 'tel', 'tel'), field('j-pass', 'Password', 'password', 'new-password')], 'Create account')
    body = f'''    <section class="phead" aria-labelledby="logtitle">
      <div class="container">
        <h1 id="logtitle" class="page-title">Your account</h1>
        <p class="lede">Track orders and keep your warranty in one place.</p>
      </div>
    </section>
    <section class="section section--tight" aria-label="Log in or create an account">
      <div class="container auth">
        <div class="auth__panel" data-reveal>
          <h2 class="auth__title">Log in</h2>
          {login}
          <p class="auth__aside"><a class="text-link" href="./support.html">Forgot your password?</a></p>
        </div>
        <div class="auth__panel auth__panel--soft" data-reveal>
          <h2 class="auth__title">New to FitSpark?</h2>
          {join}
        </div>
      </div>
    </section>
'''
    page('login', 'Log in or create an account', 'Log in to MyFitSpark or create an account.', body)


if __name__ == '__main__':
    for p in PRODUCTS:
        product(p)
    for k in CATS:
        category(k)
    support(); about(); videos(); blog(); policies(); cart_page(); login_page(); catalog()
    print('built', len(PRODUCTS) + len(CATS) + 7, 'pages')
