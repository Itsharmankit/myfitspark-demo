"""Build every page into site/ from tools/products.json, tools/content.py and the facts below.

Run: python tools/build.py   (then tools/images.py if a product or its pictures changed)
The cart keeps items in the browser; an order goes to FitSpark as a WhatsApp message the buyer sends.
"""
import html, json, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from content import BEST, COMPARE, FEATS, SHOTS, POSTS

sys.stdout.reconfigure(encoding='utf-8')
ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / 'site'
DATA = {d['file']: d for f in ('products.json', 'products_extra.json')  # extra: tools/extract_store.py
        for d in json.loads((ROOT / 'tools' / f).read_text(encoding='utf-8'))}
E = html.escape
V = 17  # bump when CSS or JS changes, so browsers load the new files
UP = 'https://admin.myfitspark.com/uploads/product/'
SMALL = UP + 'product_small_image/'

CATS = {
    'action': dict(slug='action-cameras', name='Action cameras', line='Real 4K cameras with the accessories in the box.',
                   title='Action cameras: EAGLE and Dolphin',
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
         img='1750594357_6857f33542463.png', line='Real 4K30, EIS 2.0 and two screens.',
         keys=[('Video', '4K30'), ('Stabilisation', 'EIS 2.0'), ('Main screen, touch', '2.0 in'), ('Waterproof, with case', '30 m')], yt=('uFrTWZfYYeU', 'EAGLE i15 Pro Max against the DJI Osmo Action 6', 'Kunal Malhotra')),
    dict(slug='dolphin-1', cat='action', name='Dolphin 1.0', file='cameras__dolphin-1-action-camera-creator-pack',
         img='1765886950_69414be606ee7.png', line='EIS 3.0, a borderless 2.2 inch screen and wireless mic support.',
         keys=[('Video', '4K30'), ('Stabilisation', 'EIS 3.0'), ('Main screen, touch', '2.2 in'), ('Waterproof', 'No')], yt=('LOsw2ADxVnw', 'Best 4K action camera under ₹12,000', 'Kunal Malhotra')),
    dict(slug='dolphin-2-creator', cat='action', name='Dolphin 2.0 Creator Pack', file='cameras__dolphin-2-action-camera-creator-pack',
         img='1796733700_6b17fb04afd8b.webp', line='Real 4K and Horizon Lock EIS, with a wireless mic, dual charging dock and spare battery.',
         keys=[('Video', '4K30'), ('Stabilisation', 'Horizon Lock'), ('Main screen, touch', '2.2 in'), ('Waterproof, with case', '30 m')], yt=None),
    dict(slug='dolphin-2-standard', cat='action', name='Dolphin 2.0 Standard Pack', file='cameras__dolphin-2-action-camera-standard-pack',
         img='1796730585_6b17eed9e1edd.webp', line='Real 4K, Horizon Lock EIS and 30 m waterproofing.',
         keys=[('Video', '4K30'), ('Stabilisation', 'Horizon Lock'), ('Main screen, touch', '2.2 in'), ('Waterproof, with case', '30 m')], yt=None),
    dict(slug='eagle-i12', cat='action', name='EAGLE i12', file='cameras__eagle-i12-action-camera-bundle-pack',
         img='1757589262_68c2af0e0b5ca.png', line='Real 4K and 20 MP, with a built-in flashlight.',
         keys=[('Video', '4K'), ('Photo', '20 MP'), ('Screen', '2.0 in'), ('Battery', '850 mAh')], yt=None),
    dict(slug='wireless-mic', cat='action', name='Wireless MIC WL-101', file='accessories__wireless-mic-for-dolphin-10',
         img='1757590070_68c2b23651199.png', line='A wireless mic made for Dolphin cameras, 1.0 and 2.0.',
         keys=[('Battery', '8 h'), ('Sampling', '48 kHz'), ('Range', '50 Hz to 18 kHz'), ('Works with', 'Dolphin 1.0, 2.0')], yt=None),
    dict(slug='dc-102-pro', cat='dash', name='DC-102 Pro+', file='dashcamera__dc-102-pro-dash-cam',
         img='1757598455_68c2d2f760a43.jpg', line='Real 2.7K HDR front, Full HD rear and four ADAS alerts.',
         keys=[('Front video', '2.7K HDR'), ('Sony Starvis IMX335', '5 MP'), ('ADAS alerts', '4'), ('Screen', '3.16 in')], yt=('FbMBD14YiU4', 'Best 2.7K dual channel dash cam: DC-102 Pro+', 'Gizmobeep')),
    dict(slug='dc-101-proadas', cat='dash', name='DC-101 ProADAS', file='dashcamera__dc-101-proadas-dash-cam',
         img='1750599947_6858090b02744.png', line='Real 2K front, Full HD rear, GPS and Pro ADAS.',
         keys=[('Front video', '2K'), ('Sensor', '4 MP'), ('ADAS alerts', '4'), ('Screen', '2.7 in')], yt=None),
    dict(slug='dc-101-wifi-duo', cat='dash', name='DC-101 WiFi Duo', file='dashcamera__dc-101-wifi-duo-dash-cam',
         img='1750598693_685804257224a.png', line='Real 2K front, Full HD rear, and the app over WiFi.',
         keys=[('Front video', '2K'), ('Sensor', '4 MP'), ('ADAS alerts', 'None'), ('GPS', 'No')], yt=None),
    dict(slug='cinemagic-101', cat='projector', name='CINEMAGIC 101', file='projector__cinemagic-101-projector',
         img='1757588619_68c2ac8b3a302.png', line='900 ANSI lumens, HDR10 and WiFi 6.',
         keys=[('Brightness, ANSI lumens', '900'), ('Largest picture', '120 in'), ('Speakers', '2 × 5 W'), ('Autofocus', '3 s')], yt=None),
    dict(slug='cinemagic-102-pro', cat='projector', name='CINEMAGIC 102 PRO', file='projector__cinemagic-102-pro-projector',
         img='1782813744_6a439430904db.png', line='Native 1080p and 600 ANSI lumens, in a body that tilts.',
         keys=[('Brightness, ANSI lumens', '600'), ('Largest picture', '300 in'), ('Speakers', '2 × 5 W'), ('Weight', '3.2 kg')], yt=('Jz4jSDE3Z3Q', 'Lumio Arc 7 against the CINEMAGIC 102 PRO', 'True Techy')),
    dict(slug='cinemagic-103-air', cat='projector', name='CINEMAGIC 103 AIR', file='projector__cinemagic-103-air-projector',
         img='1782814189_6a4395ed256f8.png', line='1.6 kg and 250 ANSI lumens, for any wall in the house.',
         keys=[('Brightness, ANSI lumens', '250'), ('Largest picture', '150 in'), ('Speaker', '1 × 3 W'), ('Weight', '1.6 kg')], yt=('XtgxMoiEVHQ', 'CINEMAGIC 103 AIR review', 'Techiebeez India')),
]
# The store's spec text, tidied: typing slips, stray marks and one wrong unit (it lists the 68.2 mm camera as "6.82 mm")
TIDY = [('<br>', '. '), ('\\*', ' × '), ('6.82*4.59*3.24mm', '68.2 × 45.9 × 32.4 mm'), ('Watreproof', 'waterproof'), ('30M, With', '30 m, with'),
        ('Upto', 'Up to'), ('upto', 'up to'), ('256GB, U3 V2 Micro SD Card*', '256 GB, U3 micro SD card'), ('MIC*', 'mic'), ('MIC', 'mic'),
        ('Latest Taiwanese Chipset', 'Sunplus chipset'), ('800*480', '800 × 480'), ('(1080p', '(1080p)'), ('))', ')'), ('130°F', '130° F'), ('120°R', '120° R'),
        ('Kgs', 'kg'), ('Supports, Only', 'Only the'), ('  ', ' ')]


def tidy(v):
    for a, b in TIDY:
        v = v.replace(a, b)
    return v


for p in PRODUCTS:
    d = DATA[p['file']]
    d['specs'] = [(tidy(k), tidy(v)) for k, v in d['specs']]
    p.update(price=d['price'], rating=d['rating'], reviews=d['reviews'], data=d)
BY = {p['slug']: p for p in PRODUCTS}

VIDEOS = [('n1MsuOuQ4YY', 'A first accident, caught on a FitSpark dash camera', 'Technical Gyan, 650K subscribers'),
          ('uFrTWZfYYeU', 'EAGLE i15 Pro Max against the DJI Osmo Action 6', 'Kunal Malhotra, 1.53M subscribers'),
          ('LOsw2ADxVnw', 'Best 4K action camera under ₹12,000: Dolphin 1.0', 'Kunal Malhotra, 1.53M subscribers'),
          ('FbMBD14YiU4', 'Best 2.7K dual channel dash cam: DC-102 Pro+', 'Gizmobeep, 320K subscribers'),
          ('Jz4jSDE3Z3Q', 'Lumio Arc 7 against the CINEMAGIC 102 PRO', 'True Techy, 391K subscribers'),
          ('XtgxMoiEVHQ', 'CINEMAGIC 103 AIR review', 'Techiebeez India, 733K subscribers')]

NAV = [('action-cameras', 'Action cameras'), ('dash-cameras', 'Dash cameras'), ('projectors', 'Projectors'), ('videos', 'Video reviews'), ('support', 'Support')]
# The homepage scenes, all shot for the Dolphin 2.0: feature picture, tab, headline, sentence,
# and where the next scene opens from (the lens, the headlight, the headlamp) on wide and small screens
HERO = [
    (4, 'Dive', 'Take it 30 metres down.', 'Dolphin 2.0 is waterproof to 30 m in its sealed case.', '55% 64%', '83% 64%'),
    (2, 'Off road', 'Rough road, level video.', 'Horizon Lock EIS helps keep the frame level.', '41% 48%', '75% 48%'),
    (1, 'Night', 'Shoot it in real 4K.', '30 frames a second, through a Sony sensor.', '25% 8%', '44% 8%'),
]

# Demo contact details. An 8-digit number and example.com reach nobody; WhatsApp without a number lets the sender pick a chat
WA = 'https://wa.me/'
BAG = '<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false"><path d="M6 8h12l-1 12H7L6 8Z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/><path d="M9 8V6a3 3 0 0 1 6 0v2" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'


def head(title, desc, current='', extra=''):
    links = ''.join(f'<li><a href="./{s}.html"{" aria-current=\"page\"" if s == current else ""}>{n}</a></li>' for s, n in NAV)
    return f'''<!doctype html>
<html lang="en-IN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{E(title)}</title>
  <meta name="description" content="{E(desc)}">
  <meta name="robots" content="noindex">
  <link rel="icon" href="./img/icon.png">
  <link rel="preload" as="font" type="font/woff2" href="./vendor/archivo.woff2" crossorigin>{extra}
  <link rel="stylesheet" href="./styles.css?v={V}">
  <script>document.documentElement.classList.add('js')</script>
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <p class="announce">Free ₹3,500 hardwire kit with the <a href="./dc-102-pro.html">DC-102 Pro+</a> and <a href="./dc-101-proadas.html">DC-101 ProADAS</a></p>
  <header class="nav">
    <div class="container nav__inner">
      <a class="nav__brand" href="./" aria-label="MyFitSpark home"><span class="logo" aria-hidden="true"></span></a>
      <nav class="nav__menu" id="menu" aria-label="Main">
        <ul class="nav__links">{links}<li><a href="./login.html"{" aria-current=\"page\"" if current == "login" else ""} data-account-link>Log in</a></li></ul>
      </nav>
      <a class="nav__cart" href="./cart.html" aria-label="Cart">{BAG}<span class="nav__count num" data-cart-count hidden>0</span></a>
      <button class="nav__toggle" type="button" aria-expanded="false" aria-controls="menu">Menu</button>
    </div>
  </header>
  <main id="main">
'''


FOOT = f'''  </main>

  <footer class="footer">
    <div class="container">
      <div class="footer__cols">
        <div class="footer__brand">
          <span class="logo" role="img" aria-label="MyFitSpark"></span>
          <p>True specs. Nothing fake.</p>
          <address>FitSpark India Pvt. Ltd.<br>Khasra no. 703/2, Rajinder Lakra Marg,<br>Mundka, Delhi 110041</address>
        </div>
        <div>
          <h2 class="footer__head">Shop</h2>
          <ul>
            <li><a href="./action-cameras.html">Action cameras</a></li>
            <li><a href="./dash-cameras.html">Dash cameras</a></li>
            <li><a href="./projectors.html">Projectors</a></li>
            <li><a href="./wireless-mic.html">Wireless mic</a></li>
          </ul>
        </div>
        <div>
          <h2 class="footer__head">Help</h2>
          <ul>
            <li><a href="./support.html#faq">Questions</a></li>
            <li><a href="./support.html#warranty">Register a warranty</a></li>
            <li><a href="tel:+9199999999">+91 9999 9999</a></li>
            <li><a href="mailto:fitspark@example.com">fitspark@example.com</a></li>
          </ul>
        </div>
        <div>
          <h2 class="footer__head">FitSpark</h2>
          <ul>
            <li><a href="./about.html">Our story</a></li>
            <li><a href="./blog.html">Journal</a></li>
            <li><a href="https://www.instagram.com/my_fitspark/">Instagram</a></li>
            <li><a href="https://www.facebook.com/myfitspark/">Facebook</a></li>
          </ul>
        </div>
      </div>
      <div class="footer__legal">
        <p>Demo design for FitSpark. This is not the official store, and orders are not real.</p>
        <ul>
          <li><a href="./policies.html#shipping">Shipping</a></li>
          <li><a href="./policies.html#returns">Returns</a></li>
          <li><a href="./policies.html#warranty-policy">Warranty policy</a></li>
          <li><a href="./policies.html#privacy">Privacy</a></li>
          <li><a href="./policies.html#terms">Terms</a></li>
        </ul>
      </div>
    </div>
  </footer>

  <script src="./vendor/gsap.min.js" defer></script>
  <script src="./vendor/ScrollTrigger.min.js" defer></script>
  <script src="./vendor/SplitText.min.js" defer></script>
  <script src="./vendor/Flip.min.js" defer></script>
  <script src="./vendor/lenis.min.js" defer></script>
  <script src="./catalog.js?v={V}" defer></script>
  <script src="./main.js?v={V}" defer onerror="document.documentElement.classList.remove('js')"></script>
</body>
</html>
'''


def page(slug, title, desc, body, current='', extra=''):
    (SITE / f'{slug}.html').write_text(head(title, desc, current, extra) + body + FOOT, encoding='utf-8')


# Reviews are quoted as written, so ones that break the copy rules are skipped rather than edited.
SKIP = re.compile(r'[–—☀-➿🌀-🫿]|seamless|effortless|best.in.class|elevate|unlock|game changer|say goodbye', re.I)


def webp_size(path):
    """width and height of a lossy WebP, from its header, so the page keeps the space before the picture loads"""
    b = path.read_bytes()[:30]
    assert b[12:16] == b'VP8 ', path
    w, h = (int.from_bytes(b[i:i + 2], 'little') & 0x3fff for i in (26, 28))
    return f'width="{w}" height="{h}"'


# The photograph at the top of each category page and on its homepage tile: which product's picture it comes from
CAT_PHOTO = {'action': ('eagle-i12', 'feat10'), 'dash': ('dc-101-wifi-duo', 'feat0'), 'projector': ('cinemagic-101', 'slide0')}


def feat_path(p, i):
    """Where a feature picture lives; the two Dolphin 2.0 packs share theirs."""
    slug = 'dolphin-2' if p['slug'].startswith('dolphin-2') else p['slug']
    return f'f/{slug}-{i}.webp'


def cat_pic(key, sizes):
    return (f'<img src="./img/cat/{key}-s.webp" srcset="./img/cat/{key}-s.webp 700w, ./img/cat/{key}.webp 1400w" sizes="{sizes}" '
            f'width="1400" height="1050" alt="">')


def rated(p):
    return f"Rated {p['rating']} from {p['reviews']} reviews" if p['reviews'] != '0' else 'New, not yet reviewed'


def pic(slug, n=1, sizes='(max-width: 40rem) 45vw, 22rem', alt='', lazy=True):
    return (f'<img src="./img/p/{slug}-{n}-s.webp" srcset="./img/p/{slug}-{n}-s.webp 600w, ./img/p/{slug}-{n}.webp 1200w" sizes="{sizes}" '
            f'width="1200" height="900" alt="{E(alt)}"{" loading=\"lazy\"" if lazy else ""}>')


def compare(key):
    """One table, every model. On phones main.js shows two columns and lets the reader pick which."""
    slugs, rows = COMPARE[key]
    assert all(len(r) == len(slugs) for _, r in rows), key
    heads = ''.join(f'''
              <th scope="col">
                <a class="cmp__model" href="./{s}.html">{pic(s, sizes='(max-width: 60rem) 45vw, 18rem')}<span>{E(BY[s]['name'].replace(' Standard Pack', ''))}</span></a>
                <span class="cmp__price num">₹{BY[s]['price']}</span>
              </th>''' for s in slugs)
    body = ''.join(f'\n            <tr><th scope="row">{E(k)}</th>' + ''.join(f'<td>{E(v)}</td>' for v in r) + '</tr>' for k, r in rows)
    buy = ''.join(f'<td><a class="btn btn--primary btn--sm" href="./{s}.html" data-add="{s}">Add to cart</a></td>' for s in slugs)
    return f'''<div class="cmp-wrap"><table class="cmp" data-compare>
            <caption class="visually-hidden">{CATS[key]['name']} side by side</caption>
            <thead><tr><td></td>{heads}
            </tr></thead>
            <tbody>{body}
            <tr class="cmp__buy"><td></td>{buy}</tr>
            </tbody>
          </table></div>'''


def rupees(p):
    return int(p['price'].replace(',', ''))


def card(p, h='h3'):
    return f'''
          <article class="card" data-reveal>
            <a class="card__media" href="./{p['slug']}.html" tabindex="-1" aria-hidden="true">{pic(p['slug'])}</a>
            <{h} class="card__name"><a href="./{p['slug']}.html">{E(p['name'])}</a></{h}>
            <p class="card__best">{E(BEST[p['slug']])}</p>
            <p class="card__line">{E(p['line'])}</p>
            <p class="card__price num">₹{p['price']} <span class="card__rated">{rated(p)}</span></p>
            <a class="btn btn--primary btn--sm" href="./{p['slug']}.html" data-add="{p['slug']}">Add to cart</a>
          </article>'''


def video(v, lead=False, h='h3'):
    vid, title, by = v
    return f'''
          <article class="video{" video--lead" if lead else ""}">
            <a class="video__thumb" href="https://www.youtube.com/watch?v={vid}" data-yt="{vid}" aria-label="Play {E(title)}"><img src="./img/v/{vid}.webp" width="1280" height="720" alt="" loading="lazy"></a>
            <{h} class="video__title">{E(title)}</{h}>
            <p class="video__by">{E(by)}</p>
          </article>'''


def product(p):
    d, c, slug = p['data'], CATS[p['cat']], p['slug']
    keys = ''.join(f'<div><dt>{E(k)}</dt><dd class="num">{E(v)}</dd></div>' for k, v in p['keys'])
    overview = '<div class="features">' + ''.join(f'''
          <article class="feature" data-reveal>
            <img class="feature__img" src="./img/{feat_path(p, i)}" {webp_size(SITE / 'img' / feat_path(p, i))} alt="" loading="lazy">
            <h3 class="feature__title">{E(t)}</h3>
            <p>{E(x)}</p>
          </article>''' for i, t, x in FEATS[slug]) + '\n        </div>'
    shots = range(1, 5)
    thumbs = ''.join(f'<li><a href="./img/p/{slug}-{n}.webp" data-shot{" aria-current=\"true\"" if n == 1 else ""} aria-label="Photo {n} of {len(shots)}">'
                     f'<img src="./img/p/{slug}-{n}-s.webp" width="600" height="450" alt=""></a></li>' for n in shots)
    specs = ''.join(f'\n          <div><dt>{E(k)}</dt><dd>{E(v)}</dd></div>' for k, v in d['specs'])
    revs = [{**r, 'text': r['text'].replace('\\*Review:\\*', '').replace('\\*', '').strip()} for r in d['reviews_list'] if 80 < len(r['text']) < 420 and not SKIP.search(r['title'] + r['text'])][:3]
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
        <div class="watch">{video(p['yt'], lead=True)}
        </div>
      </div>
    </section>''' if p['yt'] else ''
    sibs = [x for x in PRODUCTS if x['cat'] == p['cat'] and x is not p][:3]
    body = f'''    <section class="phero" aria-labelledby="ptitle">
      <div class="container phero__inner">
        <div class="gallery">
          <div class="gallery__main">{pic(slug, sizes='(max-width: 60rem) 100vw, 50vw', alt=p['name'], lazy=False)}</div>
          <ul class="gallery__thumbs" aria-label="Photos">{thumbs}</ul>
        </div>
        <div class="phero__copy">
          <p class="crumb"><a href="./{c['slug']}.html">{c['name']}</a></p>
          <h1 id="ptitle" class="page-title">{E(p['name'])}</h1>
          <p class="lede">{E(p['line'])}</p>
          <p class="phero__best"><strong>Best for</strong> {E(BEST[slug][0].lower() + BEST[slug][1:])}</p>
          <p class="phero__price num">₹{p['price']} <span class="card__rated">{rated(p)}</span></p>
          <a class="btn btn--primary btn--wide" href="./cart.html" data-add="{slug}">Add to cart</a>
          <ul class="terms">
            <li>Free shipping. Arrives five to seven days after it ships.</li>
            <li>One-year warranty on manufacturing defects.</li>
            <li><strong>No returns or cancellations.</strong> Report a defect within 24 hours of delivery and it is replaced. <a href="./policies.html#returns">Read the policy</a></li>
          </ul>
        </div>
      </div>
    </section>

    <nav class="subnav" aria-label="On this page">
      <div class="container subnav__inner">
        <span class="subnav__name">{E(p['name'])}</span>
        <ul class="subnav__links">
          <li><a href="#overview">Overview</a></li>
          <li><a href="#specs">Specs</a></li>{'''
          <li><a href="#reviews">Reviews</a></li>''' if revs else ''}
        </ul>
        <span class="subnav__price num">₹{p['price']}</span>
        <a class="btn btn--primary btn--sm" href="./cart.html" data-add="{slug}">Add to cart</a>
      </div>
    </nav>

    <section class="section" id="overview" aria-labelledby="overview-title">
      <div class="container">
        <h2 id="overview-title" class="visually-hidden">Overview</h2>
        <dl class="keys">{keys}</dl>
        {overview}
      </div>
    </section>
{creator_pack(own=True) if slug == 'dolphin-2-creator' else ''}{vid}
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
        <div class="cards">{"".join(card(x) for x in sibs)}
        </div>
      </div>
    </section>
'''
    page(slug, f"{p['name']}: ₹{p['price']} | MyFitSpark", f"{p['name']}. {p['line']} ₹{p['price']}, free shipping across India.", body, c['slug'])


def category(key):
    c = CATS[key]
    items = sorted((p for p in PRODUCTS if p['cat'] == key), key=lambda p: (p['slug'] == 'wireless-mic', rupees(p)))
    facts = ''.join(f'\n          <div><h3 class="band__title">{E(t)}</h3><p>{E(x)}</p></div>' for t, x in c['facts'])
    vids = [v for v in VIDEOS if any(p['yt'] and p['yt'][0] == v[0] for p in items)]
    vsec = f'''
    <section class="section" aria-labelledby="cat-vids">
      <div class="container">
        <h2 id="cat-vids" class="section-title">Reviewed on camera</h2>
        <div class="vgrid">{"".join(video(v) for v in vids)}
        </div>
      </div>
    </section>''' if vids else ''
    body = f'''    <section class="cathead cat--{key}" aria-labelledby="ctitle">
      {cat_pic(key, '(max-width: 60rem) 100vw, 56vw')}
      <div class="container">
        <div class="cathead__copy">
          <h1 id="ctitle" class="page-title">{c['name']}</h1>
          <p class="lede">{E(c['line'])}</p>
        </div>
      </div>
    </section>
    <section class="section" aria-label="{c['name']}">
      <div class="container">
        <div class="cards">{"".join(card(p, 'h2') for p in items)}
        </div>
      </div>
    </section>
    <section class="section section--rule" aria-labelledby="cat-cmp">
      <div class="container">
        <h2 id="cat-cmp" class="section-title">Side by side</h2>
        {compare(key)}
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
    page(c['slug'], f"{c['title']} | MyFitSpark", f"{c['name']} from MyFitSpark. {c['line']} Free shipping across India.", body, c['slug'])


QUOTES = [('The 4K footage looks crisp and detailed, and the stabilization is genuinely great while riding.', 'Anil', 'eagle-i15-pro-max'),
          ('One of the best action camera under 15000/- day quality is superb and even night quality is also great.', 'Aikant', 'dolphin-1'),
          ('Number plates and road details are reasonably clear, which is important in a dash cam.', 'Vanshika', 'dc-102-pro'),
          ('Reviewing it after using for 4months It’s reliable with good wide angle view. Go for it. Best in this price range', 'Shivansh G', 'dc-101-proadas'),
          ('Most brands inflate their specs, but this one actually delivers real-world performance.', 'Atul Nayar', 'cinemagic-103-air'),
          ('Gets the job done. Customer support are responsive and attend to your queries. Sound is very impressive.', 'Surya D', 'cinemagic-101')]


def creator_pack(own=False):
    """What the dearer Dolphin 2.0 pack adds: with a picture and the price on the homepage, only the list on its own page."""
    p, extra = BY['dolphin-2-creator'], rupees(BY['dolphin-2-creator']) - rupees(BY['dolphin-2-standard'])
    head = f'''<h2 id="pack-title" class="section-title">What the Creator Pack adds</h2>
          <p class="pack__lead">The same Dolphin 2.0 as the Standard Pack. For ₹{extra:,} more you also get:</p>'''
    left = f'''<div class="pack__copy">
          {head}
          <a class="btn btn--outline" href="./dolphin-2-standard.html">See the Standard Pack</a>
        </div>''' if own else f'<img class="pack__img" src="./img/p/{p["slug"]}-1.webp" width="1200" height="900" alt="Dolphin 2.0 camera beside its wireless mic" loading="lazy">'
    buy = '' if own else f'''
          <p class="pack__price num">₹{p['price']}</p>
          <div class="actions">
            <a class="btn btn--ink" href="./{p['slug']}.html" data-add="{p['slug']}">Add to cart</a>
            <a class="btn btn--outline" href="./dolphin-2-standard.html">See the Standard Pack</a>
          </div>'''
    return f'''    <section class="pack" aria-labelledby="pack-title">
      <div class="container pack__inner">
        {left}
        <div class="pack__copy">
          {'' if own else head}
          <dl class="pack__list">
            <div><dt>Wireless mic</dt><dd>Clips to your shirt. ₹{BY['wireless-mic']['price']} on its own.</dd></div>
            <div><dt>Dual charging dock</dt><dd>Charges two batteries at once.</dd></div>
            <div><dt>Spare battery</dt><dd>Up to 2 more hours of recording.</dd></div>
          </dl>{buy}
        </div>
      </div>
    </section>'''


def home():
    tiles = ''.join(f'''
          <a class="tile cat--{k}" href="./{c['slug']}.html">{cat_pic(k, '33vw')}
            <span class="tile__name">{c['name']}</span>
            <span class="tile__from num">From ₹{min((p for p in PRODUCTS if p['cat'] == k and p['slug'] != 'wireless-mic'), key=rupees)['price']}</span></a>'''
                    for k, c in CATS.items())
    tabs = ''.join(f'''
          <button class="tab" role="tab" id="tab-{k}" aria-controls="panel-{k}" aria-selected="{'true' if k == 'action' else 'false'}"{'' if k == 'action' else ' tabindex="-1"'} data-tab="{k}">{c['name']}</button>''' for k, c in CATS.items())
    panels = ''.join(f'''
        <div class="panel{' is-active' if k == 'action' else ''}" role="tabpanel" id="panel-{k}" aria-labelledby="tab-{k}" data-panel="{k}">
          <h3 class="panel__label">{c['name']}</h3>
          {compare(k)}
        </div>''' for k, c in CATS.items())
    quotes = ''.join(f'''
          <figure class="quote">
            <blockquote>{E(q)}</blockquote>
            <figcaption><strong>{E(n)}</strong> on the <a href="./{s}.html">{E(BY[s]['name'])}</a></figcaption>
          </figure>''' for q, n, s in QUOTES)
    star = BY['dolphin-2-standard']
    scenes = ''.join(f'''
        <picture class="hero__scene{'' if i else ' is-on'}" style="--lens-w: {lens}; --lens-s: {lens_s}">
          <source media="(max-width: 60rem)" srcset="./img/hero/{n}-s.webp">
          <img src="./img/hero/{n}.webp" width="2000" height="800" alt="" {'loading="lazy" fetchpriority="low"' if i else 'fetchpriority="high"'}>
        </picture>''' for i, (n, _, _, _, lens, lens_s) in enumerate(HERO))
    items = ''.join(f'''
          <div class="hero__item{'' if i else ' is-on'}">
            <{'h2' if i else 'h1'} class="hero__title">{E(head)}</{'h2' if i else 'h1'}>
            <p class="hero__line">{E(line)}</p>
          </div>''' for i, (_, _, head, line, _, _) in enumerate(HERO))
    picks = ''.join(f'''
          <button class="hero__pick" type="button" aria-pressed="{'false' if i else 'true'}">{E(tab)}<span class="hero__time" aria-hidden="true"></span></button>''' for i, (_, tab, *_) in enumerate(HERO))
    body = f'''    <section class="hero" aria-label="Dolphin 2.0">
      <div class="hero__screen">{scenes}
        <div class="hero__copy">{items}
        </div>
      </div>
      <div class="container hero__bar">
        <div class="hero__buy">
          <p class="hero__product"><span class="hero__name">{E(star['name'])}</span> <span class="num">₹{star['price']}</span></p>
          <div class="actions">
            <a class="btn btn--primary" href="./{star['slug']}.html" data-add="{star['slug']}" data-go="cart">Buy now</a>
            <a class="btn btn--ghost" href="./{star['slug']}.html">See the specs</a>
          </div>
        </div>
        <div class="hero__picks" role="group" aria-label="Choose a scene">{picks}
          <button class="hero__toggle" type="button" hidden>Pause</button>
        </div>
      </div>
    </section>

    <section class="tiles" aria-label="Shop by category">
      <div class="container tiles__grid">{tiles}
      </div>
    </section>

    <section class="section" id="lineup" aria-labelledby="lineup-title">
      <div class="container">
        <h2 id="lineup-title" class="section-title">Compare before you choose</h2>
        <div class="tabs" role="tablist" aria-label="Product category">{tabs}
          <span class="tabs__bar" aria-hidden="true"></span>
        </div>{panels}
      </div>
    </section>

    <section class="proof" aria-labelledby="proof-title">
      <div class="container">
        <div class="proof__head">
          <h2 id="proof-title" class="section-title">True specs. Nothing fake.</h2>
          <p class="lede">Do not take our word for it. These creators tested FitSpark on their own channels.</p>
        </div>
        <div class="proof__grid">{video(VIDEOS[0], lead=True)}
          <div class="proof__more">{"".join(video(v) for v in VIDEOS[1:])}
          </div>
        </div>
      </div>
    </section>

{creator_pack()}
    <section class="section section--soft" aria-labelledby="quotes-title">
      <div class="container">
        <h2 id="quotes-title" class="section-title">From people who bought one</h2>
        <div class="quotes">{quotes}
        </div>
      </div>
    </section>

    <section class="band" aria-labelledby="help-title">
      <div class="container">
        <h2 id="help-title" class="visually-hidden">Help from FitSpark</h2>
        <div class="band__grid">
          <div><h3 class="band__title">Not sure which one?</h3><p>Call <a href="tel:+9199999999">+91 9999 9999</a>, Monday to Friday, 10 am to 6 pm.</p></div>
          <div><h3 class="band__title">Dash cam fitted at your door</h3><p>₹999, wired so parking mode works. <a href="./support.html#contact">Book a fitting</a></p></div>
          <div><h3 class="band__title">One-year warranty</h3><p>On manufacturing defects, from the invoice date. <a href="./support.html#warranty">Register a product</a></p></div>
        </div>
      </div>
    </section>
'''
    page('index', 'MyFitSpark: action cameras, dash cams and home projectors',
         'Real 4K action cameras, Sony Starvis dash cams and sealed-engine CINEMAGIC projectors, with the specs printed as they are. Free shipping across India.', body,
         extra=f'\n  <link rel="preload" as="image" href="./img/hero/{HERO[0][0]}.webp" media="(min-width: 60.01rem)" fetchpriority="high">')


FAQ = [('How do I pay?', 'Orders are prepaid through a secure gateway: card, EMI on cards, net banking, wallets and UPI.'),
       ('When does my order ship?', 'Within two working days, and it arrives in five to seven. The tracking ID comes by email.'),
       ('Can I cancel or return an order?', 'Orders cannot be cancelled once placed, and there are no returns. A unit that arrives defective is replaced if you report it within 24 hours, and one that stops working within seven days is replaced with a fresh unit after inspection.'),
       ('What does the warranty cover?', 'Manufacturing defects for one year from the invoice date. Accessories are not covered, and you need the invoice.'),
       ('How do I send a product for repair?', 'Ship action cameras and dash cams to the service centre in Delhi. Projectors are picked up from your door, in their original box.'),
       ('Which memory card should I use?', 'For action cameras, a U3 A2 card from Lexar or SanDisk. For dash cams, Lexar Silver Plus or SanDisk Extreme, 128 to 256 GB.'),
       ('Does the wireless mic work with every camera?', 'No, only with Dolphin cameras. The Dolphin 2.0 Creator Pack already includes a wireless mic.')]


def field(id_, label, kind='text', auto='', opts=None):
    err = f'<span class="field__error" id="{id_}-err" hidden></span>'
    if opts:
        o = ''.join(f'<option>{E(x)}</option>' for x in opts)
        return f'\n            <div class="field"><label for="{id_}">{label}</label><select id="{id_}" name="{label}" required><option value="">Choose one</option>{o}</select>{err}</div>'
    if kind == 'textarea':
        return f'\n            <div class="field field--wide"><label for="{id_}">{label}</label><textarea id="{id_}" name="{label}" rows="5" required></textarea>{err}</div>'
    if kind == 'pin':
        kind, auto = 'text', auto + '" inputmode="numeric" maxlength="6" pattern="[1-9][0-9]{5}'
    a = (f' autocomplete="{auto}"' if auto else '') + (' pattern="[0-9+ ]{10,15}"' if kind == 'tel' else '')
    return f'\n            <div class="field"><label for="{id_}">{label}</label><input id="{id_}" name="{label}" type="{kind}"{a} required>{err}</div>'


def form(subject, fields, button):
    # Demo: main.js confirms on the page and sends nothing. Without JavaScript the form opens an email instead
    return f'''<form class="form" action="mailto:fitspark@example.com?subject={subject.replace(' ', '%20')}" method="post" enctype="text/plain" data-form="request">
          <div class="form__grid">{"".join(fields)}
          </div>
          <button class="btn btn--primary" type="submit">{button}</button>
          <p class="form__help" data-form-status aria-live="polite"></p>
        </form>'''


def support():
    faq = ''.join(f'\n          <details class="faq"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in FAQ)
    warranty = form('Warranty registration', [field('w-name', 'Full name', auto='name'), field('w-email', 'Email', 'email', 'email'),
                                 field('w-phone', 'Mobile number', 'tel', 'tel'),
                                 field('w-cat', 'Product', opts=['Action camera', 'Dash camera', 'Projector']),
                                 field('w-from', 'Bought from', opts=['myfitspark.com', 'Amazon', 'A shop']),
                                 field('w-date', 'Invoice date', 'date'), field('w-order', 'Order number')], 'Register product')
    contact = form('Question from the website', [field('c-name', 'Name', auto='name'), field('c-email', 'Email', 'email', 'email'),
                               field('c-msg', 'How can we help?', 'textarea')], 'Send')
    body = f'''    <section class="phead" aria-labelledby="stitle">
      <div class="container">
        <h1 id="stitle" class="page-title">Support</h1>
        <p class="lede">Call or write, Monday to Friday, 10 am to 6 pm.</p>
        <div class="actions">
          <a class="btn btn--primary" href="tel:+9199999999">Call +91 9999 9999</a>
          <a class="btn btn--outline" href="mailto:fitspark@example.com">Email support</a>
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
    page('support', 'Support, warranty and contact | MyFitSpark', 'FitSpark support: FAQ, warranty registration and contact. Monday to Friday, 10 am to 6 pm.', body, 'support')


def about():
    body = '''    <section class="story story--page" aria-labelledby="atitle">
      <img class="story__photo" src="./img/about.webp" width="1316" height="740" alt="A snowboarder carving down a slope between snow-covered pines" fetchpriority="high">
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
        <h2 id="facts-title" class="section-title">FitSpark's own figures</h2>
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
    page('about', 'About FitSpark | MyFitSpark', 'FitSpark India makes action cameras, dash cams and projectors with honest specs. Founded in Delhi in 2019.', body)


def videos():
    body = f'''    <section class="phead" aria-labelledby="vtitle">
      <div class="container">
        <h1 id="vtitle" class="page-title">Reviewed on camera</h1>
        <p class="lede">Independent creators testing FitSpark products on their own channels.</p>
      </div>
    </section>
    <section class="section section--tight" aria-label="Videos">
      <div class="container">
        <div class="vgrid">{"".join(video(v, h="h2") for v in VIDEOS)}
        </div>
      </div>
    </section>
'''
    page('videos', 'Video reviews | MyFitSpark', 'YouTube reviews of FitSpark action cameras, dash cams and CINEMAGIC projectors.', body)


def blog():
    rows = ''.join(f'''
          <li class="post"><img class="post__img" src="./img/f/{img}.webp" {webp_size(SITE / 'img' / 'f' / f'{img}.webp')} alt="" loading="lazy">
            <div><h2 class="post__title"><a href="./journal-{slug}.html">{E(t)}</a></h2><p class="post__lead">{E(lead)}</p><p class="post__date">{d}</p></div></li>''' for slug, t, d, img, lead, _, _ in POSTS)
    body = f'''    <section class="phead" aria-labelledby="btitle">
      <div class="container">
        <h1 id="btitle" class="page-title">Journal</h1>
        <p class="lede">Buying guides for cameras, dash cams and projectors.</p>
      </div>
    </section>
    <section class="section section--tight" aria-label="Posts">
      <div class="container">
        <ul class="posts posts--guides">{rows}
        </ul>
      </div>
    </section>
'''
    page('blog', 'Journal: buying guides | MyFitSpark', 'Guides to choosing an action camera, a dash cam or a home projector in India.', body)


def article(slug, title, date, img, lead, parts, picks):
    prices = {k: v['price'] for k, v in BY.items()}
    text = ''.join(f'''
          <h2 class="guide__head">{E(h.format_map(prices))}</h2>
          <p>{E(x.format_map(prices))}</p>''' for h, x in parts)
    body = f'''    <article aria-labelledby="gtitle">
      <div class="container guide">
        <header class="guide__top">
          <p class="crumb"><a href="./blog.html">Journal</a></p>
          <h1 id="gtitle" class="page-title">{E(title)}</h1>
          <p class="lede">{E(lead)}</p>
          <p class="post__date">{date}</p>
        </header>
        <img class="guide__img" src="./img/f/{img}.webp" {webp_size(SITE / 'img' / 'f' / f'{img}.webp')} alt="">
        <div class="guide__text">{text}
        </div>
      </div>
    </article>
    <section class="section section--rule" aria-labelledby="picks-title">
      <div class="container">
        <h2 id="picks-title" class="section-title">In this guide</h2>
        <div class="cards">{"".join(card(BY[s]) for s in picks)}
        </div>
      </div>
    </section>
'''
    page(f'journal-{slug}', f'{title} | MyFitSpark', lead, body)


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
    toc = ''.join(f'<li><a href="#{s}">{t}</a></li>' for s, t, _, _ in POLICIES)
    body = f'''    <section class="phead" aria-labelledby="poltitle">
      <div class="container">
        <h1 id="poltitle" class="page-title">Policies</h1>
        <p class="lede">The short version.</p>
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
    page('policies', 'Shipping, returns, warranty and privacy | MyFitSpark', 'FitSpark shipping, returns, warranty, privacy and terms, in short.', body)


def catalog():
    # The cart reads product details from here; the page only stores slugs and quantities.
    cat = {p['slug']: dict(name=p['name'], price=int(p['price'].replace(',', '')), img=f"./img/p/{p['slug']}-1-s.webp",
                           url=f"./{p['slug']}.html") for p in PRODUCTS}
    (SITE / 'catalog.js').write_text('window.FS_CATALOG = ' + json.dumps(cat, ensure_ascii=False) + ';' + chr(10), encoding='utf-8')


def cart_page():
    body = f'''    <section class="phead" aria-labelledby="carttitle">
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
            <noscript><p class="cart__empty-text">The cart needs JavaScript. You can still order by phone on +91 9999 9999.</p></noscript>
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
          <p class="summary__policy"><strong>No returns or cancellations.</strong> Report a defect within 24 hours of delivery and it is replaced. <a href="./policies.html#returns">Read the policy</a></p>
          <a class="btn btn--primary btn--wide" href="./checkout.html">Check out</a>
          <a class="btn btn--outline btn--wide" href="{WA}" data-order="whatsapp" target="_blank" rel="noopener">Order on WhatsApp</a>
          <p class="summary__help">Or <a href="mailto:fitspark@example.com" data-order="email">email the order</a>, or call <a href="tel:+9199999999">+91 9999 9999</a>.</p>
        </aside>
      </div>
    </section>
'''
    page('cart', 'Your cart | MyFitSpark', 'Your MyFitSpark cart. Free shipping across India.', body)


def checkout_page():
    fields = [field('o-name', 'Full name', auto='name'), field('o-phone', 'Mobile number', 'tel', 'tel'),
              field('o-email', 'Email', 'email', 'email'), field('o-pin', 'PIN code', 'pin', 'postal-code'),
              field('o-address', 'Address', auto='street-address'), field('o-city', 'City', auto='address-level2'),
              field('o-pay', 'Payment', opts=['UPI', 'Card', 'EMI on a card', 'Net banking', 'Wallet'])]
    body = f'''    <section class="phead" aria-labelledby="cotitle">
      <div class="container">
        <h1 id="cotitle" class="page-title" tabindex="-1" data-live>Checkout</h1>
        <p class="lede" data-checkout-lede>Free shipping. Arrives five to seven days after it ships.</p>
      </div>
    </section>
    <section class="section section--tight" aria-label="Delivery details">
      <div class="container cart" data-checkout hidden>
        <form class="form" method="post" data-form="order">
          <div class="form__grid">{"".join(fields)}
          </div>
          <button class="btn btn--primary" type="submit" disabled>Place order</button>
        </form>
        <aside class="summary" aria-labelledby="cosum">
          <h2 id="cosum" class="summary__title">Your order</h2>
          <dl class="summary__rows" data-bill></dl>
          <p class="summary__policy"><strong>No returns or cancellations.</strong> Report a defect within 24 hours of delivery and it is replaced. <a href="./policies.html#returns">Read the policy</a></p>
          <a href="./cart.html">Change the cart</a>
        </aside>
      </div>
      <div class="container cart__empty" data-checkout-empty>
        <p class="cart__empty-text">Your cart is empty.</p>
        <noscript><p>Checkout needs JavaScript.</p></noscript>
        <a class="btn btn--primary" href="./action-cameras.html">Shop action cameras</a>
      </div>
      <div class="container" data-placed hidden>
        <div class="summary placed">
          <h2 class="summary__title" data-placed-id></h2>
          <dl class="summary__rows" data-placed-bill></dl>
          <p class="summary__policy" data-placed-to></p>
          <p class="summary__help">This is a demo, so nothing was charged and nothing will be delivered.</p>
          <div class="actions"><a class="btn btn--primary" href="./login.html">See your orders</a><a class="btn btn--outline" href="./">Keep shopping</a></div>
        </div>
      </div>
    </section>
'''
    page('checkout', 'Checkout | MyFitSpark', 'Delivery details and payment for your MyFitSpark order.', body)


def login_form(kind, fields, button):
    # POST, and a button only main.js switches on, so a password can never end up in the address bar
    return f'''<form class="form" method="post" data-form="{kind}">
          <div class="form__grid">{"".join(fields)}
          </div>
          <button class="btn btn--primary" type="submit" disabled>{button}</button>
          <p class="form__help" data-form-status aria-live="polite"></p>
        </form>'''


def login_page():
    login = login_form('login', [field('l-email', 'Email', 'email', 'email'), field('l-pass', 'Password', 'password', 'current-password')], 'Log in')
    join = login_form('join', [field('j-name', 'Full name', auto='name'), field('j-email', 'Email', 'email', 'email'),
                       field('j-phone', 'Mobile number', 'tel', 'tel'), field('j-pass', 'Password', 'password', 'new-password')], 'Create account')
    body = f'''    <section class="phead" aria-labelledby="logtitle">
      <div class="container">
        <h1 id="logtitle" class="page-title" data-live>Your account</h1>
        <p class="lede" data-account-lede>You can also order without an account.</p>
      </div>
    </section>
    <section class="section section--tight" aria-label="Log in or create an account">
      <div class="container" data-account hidden>
        <h2 class="auth__title">Your orders</h2>
        <ul class="posts orders" data-orders></ul>
        <p data-orders-none>No orders yet.</p>
        <button class="btn btn--outline" type="button" data-logout>Log out</button>
      </div>
      <div class="container auth" data-auth>
        <div class="auth__panel">
          <h2 class="auth__title">Log in</h2>
          {login}
          <p class="form__help">On this demo any password works, and it is never saved or sent.</p>
        </div>
        <div class="auth__panel">
          <h2 class="auth__title">New to FitSpark?</h2>
          {join}
        </div>
      </div>
    </section>
'''
    page('login', 'Log in or create an account | MyFitSpark', 'Log in to MyFitSpark or create an account.', body, 'login')


if __name__ == '__main__':
    for p in PRODUCTS:
        product(p)
    for k in CATS:
        category(k)
    for post in POSTS:
        article(*post)
    home(); support(); about(); videos(); blog(); policies(); cart_page(); checkout_page(); login_page(); catalog()
    print('built', len(PRODUCTS) + len(CATS) + len(POSTS) + 9, 'pages')
