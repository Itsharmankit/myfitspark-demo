"""Make the site's local pictures from the store's originals: small WebP files in site/img.

Run: python tools/images.py [folder for the originals] [words to pick only some pictures]   (needs Pillow; run after changing content.py or the products)
Originals are 1 to 5 MB each, so they stay out of the repo, in the folder you name or the system temp folder.
"""
import io, os, pathlib, re, sys, tempfile, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageChops, ImageFilter, ImageOps, ImageStat

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build
from content import SHOTS, FEATS, CROP, ERASE

RAW = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else os.path.join(tempfile.gettempdir(), 'fitspark-originals'))
IMG = build.SITE / 'img'
FOG = (245, 245, 245)

def original(name, url):
    p = RAW / name
    if not p.exists():
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        p.write_bytes(urllib.request.urlopen(req, timeout=30).read())
    return Image.open(p)


def clean(name, url):
    """The store's picture without its printed words: painted over where the ground is plain, then cut to the part without any."""
    im = original(name, url)
    if name in ERASE:
        im = im.convert('RGB')
        im.thumbnail((2000, 2000))
    boxes = [tuple(round(v * im.size[k % 2]) for k, v in enumerate(b)) for b in ERASE.get(name, [])]
    for x0, y0, x1, y1 in boxes:
        m = im.width // 25  # work on a margin too, so the fill meets the picture around the box
        area = (max(0, x0 - m), max(0, y0 - m), min(im.width, x1 + m), min(im.height, y1 + m))
        part = im.crop(area)
        ground = part.filter(ImageFilter.GaussianBlur(m))
        light = ImageStat.Stat(part.convert('L')).mean[0]
        if light > 215:  # white paper: one flat colour will do
            im.paste(tuple(ImageStat.Stat(im.crop((x0, y0, x1, y1))).median), (x0, y0, x1, y1))
            continue
        r, g, b = ImageChops.subtract(part, ground).split()  # light words on a dark ground: darker things, such as hair, stay
        words = ImageChops.lighter(ImageChops.lighter(r, g), b).point(lambda v: 255 * (v > 14)).filter(ImageFilter.MaxFilter(im.width // 250 * 2 + 3))
        inside = Image.new('L', part.size, 0)
        inside.paste(255, (x0 - area[0], y0 - area[1], x1 - area[0], y1 - area[1]))
        if light >= 140:  # bright sky: fill the whole box, starting from its middle colour
            part = Image.composite(Image.new('RGB', part.size, tuple(ImageStat.Stat(part, ImageChops.invert(inside)).median)), part, inside)
            words = inside
        im.paste(fill(part, ImageChops.multiply(words, inside), im.width / 3000), area[:2])
    if name in CROP:
        im = im.crop(tuple(round(v * im.size[k % 2]) for k, v in enumerate(CROP[name])))
    return im


def fill(part, mask, scale=1):
    """Grow the picture around a mask into it: wide blurs first, to flush the words out, then fine ones."""
    out = part
    for blur, times in ((40, 15), (15, 20), (5, 40)):
        for _ in range(times):
            out = Image.composite(out.filter(ImageFilter.GaussianBlur(max(1, blur * scale))), part, mask)
    return out


def cutout(im):
    """The product alone: trimmed to its edges, on transparency or pure white."""
    im = im.convert('RGBA')
    im.thumbnail((1600, 1600))
    if im.getextrema()[3][0] < 250:
        return im.crop(im.getchannel('A').point(lambda a: 255 * (a > 8)).getbbox())
    rgb = im.convert('RGB')
    w, h = rgb.size
    corner = min(min(rgb.getpixel(c)) for c in ((2, 2), (w - 3, 2), (2, h - 3), (w - 3, h - 3)))
    if corner < 200:
        return None  # a full photograph, not a product on a plain ground
    rgb = rgb.point(lambda v: min(255, round(v * 255 / corner)))  # lift a pale studio grey to white
    diff = ImageChops.difference(rgb, Image.new('RGB', rgb.size, 'white')).convert('L').point(lambda v: 255 * (v > 24))
    return rgb.crop(diff.getbbox()).convert('RGBA')


def save(im, path, q=80):
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path, 'WEBP', quality=q, method=5)


def tile(src):
    """4:3: a photograph fills it, a product on a plain ground sits on the tile grey."""
    cut = cutout(src)
    if cut is None:
        return ImageOps.fit(src.convert('RGB'), (1200, 900), Image.LANCZOS)
    k = min(960 / cut.width, 720 / cut.height)
    cut = cut.resize((round(cut.width * k), round(cut.height * k)), Image.LANCZOS)
    flat = Image.new('RGBA', (1200, 900), 'white')
    flat.alpha_composite(cut, ((1200 - cut.width) // 2, (900 - cut.height) // 2))
    return ImageChops.multiply(flat.convert('RGB'), Image.new('RGB', flat.size, FOG))  # white ground becomes the tile grey


def shot(slug, n, name, url):
    canvas = tile(clean(name, url))
    save(canvas, IMG / 'p' / f'{slug}-{n}.webp')
    save(canvas.resize((600, 450), Image.LANCZOS), IMG / 'p' / f'{slug}-{n}-s.webp')


def feature(path, name, url):
    if '__over' in name:
        im = tile(clean(name, url))
    else:
        im = clean(name, url).convert('RGB')
        w = min(im.width, 1000)
        im = ImageOps.fit(im, (w, w * 3 // 4), Image.LANCZOS)
    save(im, IMG / path, 78)


def photo(path, name, url, width, q=76):
    im = clean(name, url).convert('RGB')
    im.thumbnail((width, width))
    save(im, IMG / path, q)


def source(p, i):
    """Raw file name and address of a store picture: 'over3', 'slide0' or 'feat5'."""
    s, d, kind, n = p['slug'], p['data'], i[:-1].rstrip('0123456789'), int(re.search(r'\d+$', i)[0])
    if kind == 'feat' and not d['features']:
        kind = 'fimg'
    url = {'over': lambda: d['overview'][n], 'slide': lambda: d['slider'][n], 'feat': lambda: d['features'][n]['img'], 'fimg': lambda: d['fimgs'][n][1]}[kind]()
    return f'{s}__{kind}{n}', url


def jobs():
    for p in build.PRODUCTS:
        s, d = p['slug'], p['data']
        shots = SHOTS[s] if len(SHOTS[s]) == 4 else [None, *SHOTS[s]]  # None: the store's own card picture
        for n, i in enumerate(shots, 1):
            yield shot, s, n, *(source(p, i) if i is not None else (f'{s}__card0', build.SMALL + p['img']))
        for i, _, _ in FEATS[s]:
            if s != 'dolphin-2-creator':  # shares the Standard Pack's files
                yield feature, build.feat_path(p, i), *source(p, i)
    for key, (s, i) in build.CAT_PHOTO.items():
        for end, width in (('', 1400), ('-s', 700)):
            yield photo, f'cat/{key}{end}.webp', f'cat__{key}', source(build.BY[s], i)[1], width
    for n, (vid, *_) in enumerate(build.VIDEOS):
        yield photo, f'v/{vid}.webp', f'yt__{vid}', f'https://i.ytimg.com/vi/{vid}/maxresdefault.jpg', 1280 if n == 0 else 720
    yield photo, 'about.webp', 'about__page0', 'https://admin.myfitspark.com/uploads/page/1759927997_68e65ebdb6c30.png', 1800


# Words printed on the hero scenes, as boxes in the 3000 px originals: the captions, and a garbled logo on the diver's camera
PRINTED = {4: [(1890, 630, 2900, 930), (1590, 796, 1690, 850)], 2: [(1890, 630, 2900, 810)], 1: [(1830, 630, 2900, 930)]}


def scene(n):
    """A wide homepage scene with the printed words filled in from the picture around them."""
    im = original(f'dolphin-2-standard__feat{n}', build.BY['dolphin-2-standard']['data']['features'][n]['img']).convert('RGB')
    for box in PRINTED[n]:
        part = im.crop(box)
        light = 150 if box[2] == 2900 else 70  # the small logo is grey on black
        mask = part.convert('L').point(lambda v: 255 * (v > (190 if n == 2 else light))).filter(ImageFilter.MaxFilter(17))
        im.paste(fill(part, mask), box[:2])
    im = im.crop((0, 0, 3000, 1200))  # the diver scene has a colour fault along its bottom edge
    save(im.resize((2000, 800), Image.LANCZOS), IMG / 'hero' / f'{n}.webp', 76)
    save(im.crop((0, 0, 1900, 1200)).resize((950, 600), Image.LANCZOS), IMG / 'hero' / f'{n}-s.webp', 72)


def run(j):
    j[0](*j[1:])


if __name__ == '__main__':
    RAW.mkdir(parents=True, exist_ok=True)
    only = sys.argv[2:]
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(run, [j for j in jobs() if not only or any(o in str(j[1:]) for o in only)]))
    for n, *_ in [] if only else build.HERO:
        scene(n)
    icon = original('brand__icon0', 'https://admin.myfitspark.com/assets/img/favicon/Fav-icon-f.png').convert('RGBA')
    icon.thumbnail((96, 96)); icon.save(IMG / 'icon.png')
    files = [f for f in IMG.rglob('*') if f.is_file()]
    print(len(files), 'files', sum(f.stat().st_size for f in files) // 1024, 'KB')
