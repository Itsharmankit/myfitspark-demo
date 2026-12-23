"""Make the site's local pictures from the store's originals: small WebP files in site/img.

Run: python tools/images.py [folder for the originals]   (needs Pillow; run after changing content.py or the products)
Originals are 1 to 5 MB each, so they stay out of the repo, in the folder you name or the system temp folder.
"""
import io, os, pathlib, sys, tempfile, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageChops, ImageFilter

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build
from content import SHOTS, FEATS

RAW = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else os.path.join(tempfile.gettempdir(), 'fitspark-originals'))
IMG = build.SITE / 'img'
FOG = (245, 245, 245)
# Old small print along the bottom says the mic fits only the Dolphin 1.0; the current listing covers the Dolphin range
CROP = {'wireless-mic__fimg0': 0.95}


def original(name, url):
    p = RAW / name
    if not p.exists():
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        p.write_bytes(urllib.request.urlopen(req, timeout=30).read())
    im = Image.open(p)
    return im.crop((0, 0, im.width, int(im.height * CROP[name]))) if name in CROP else im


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


def shot(slug, n, name, url):
    src = original(name, url)
    cut = cutout(src)
    canvas = Image.new('RGBA', (1200, 900), FOG + (255,))
    if cut is None:
        photo = src.convert('RGBA'); photo.thumbnail((900, 900))
        canvas.paste(photo, ((1200 - photo.width) // 2, (900 - photo.height) // 2))
    else:
        k = min(960 / cut.width, 720 / cut.height)
        cut = cut.resize((round(cut.width * k), round(cut.height * k)), Image.LANCZOS)
        layer = Image.new('RGBA', canvas.size, (255, 255, 255, 0))
        layer.paste(cut, ((1200 - cut.width) // 2, (900 - cut.height) // 2))
        flat = Image.new('RGBA', canvas.size, 'white')
        flat.alpha_composite(layer)
        canvas = ImageChops.multiply(flat.convert('RGB'), canvas.convert('RGB'))  # white ground becomes the tile grey
    canvas = canvas.convert('RGB')
    save(canvas, IMG / 'p' / f'{slug}-{n}.webp')
    save(canvas.resize((600, 450), Image.LANCZOS), IMG / 'p' / f'{slug}-{n}-s.webp')


def photo(path, name, url, width, q=76):
    im = original(name, url).convert('RGB')
    im.thumbnail((width, width))
    save(im, IMG / path, q)


def jobs():
    for p in build.PRODUCTS:
        s, d = p['slug'], p['data']
        yield shot, s, 1, f'{s}__card0', build.SMALL + p['img']
        for n, i in enumerate(SHOTS[s], 2):
            yield shot, s, n, f'{s}__over{i}', d['overview'][i]
        for i, _, _ in FEATS[s]:
            url = d['features'][i]['img'] if d['features'] else d['fimgs'][i][1]
            kind = 'feat' if d['features'] else 'fimg'
            yield photo, build.feat_path(p, i), f'{s}__{kind}{i}', url, 900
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
        fill = part
        for blur, times in ((40, 15), (15, 20), (5, 40)):  # wide first, to flush the white out, then fine
            for _ in range(times):
                fill = Image.composite(fill.filter(ImageFilter.GaussianBlur(blur)), part, mask)
        im.paste(fill, box[:2])
    im = im.crop((0, 0, 3000, 1200))  # the diver scene has a colour fault along its bottom edge
    save(im.resize((2000, 800), Image.LANCZOS), IMG / 'hero' / f'{n}.webp', 76)
    save(im.crop((0, 0, 1900, 1200)).resize((950, 600), Image.LANCZOS), IMG / 'hero' / f'{n}-s.webp', 72)


def run(j):
    j[0](*j[1:])


if __name__ == '__main__':
    RAW.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(run, jobs()))
    for n, *_ in build.HERO:
        scene(n)
    icon = original('brand__icon0', 'https://admin.myfitspark.com/assets/img/favicon/Fav-icon-f.png').convert('RGBA')
    icon.thumbnail((96, 96)); icon.save(IMG / 'icon.png')
    files = [f for f in IMG.rglob('*') if f.is_file()]
    print(len(files), 'files', sum(f.stat().st_size for f in files) // 1024, 'KB')
