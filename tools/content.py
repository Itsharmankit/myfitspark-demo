"""Words and picture choices for the pages, kept apart from the templates in build.py.
Every claim here comes from tools/products.json, tools/products_extra.json or the store's own product pages."""

# Gallery photos after the main one: which of the store's overview images to show
SHOTS = {
    'eagle-i15-pro-max': [1, 2, 6], 'dolphin-1': [2, 3, 6], 'dolphin-2-creator': [5, 6, 3], 'dolphin-2-standard': [6, 1, 4],
    'eagle-i12': [3, 1, 5], 'wireless-mic': [0, 3, 4], 'dc-102-pro': [1, 4, 0], 'dc-101-proadas': [1, 0, 2],
    'dc-101-wifi-duo': [2, 1, 3], 'cinemagic-101': [0, 1, 3], 'cinemagic-102-pro': [2, 1, 4], 'cinemagic-103-air': [1, 4, 3],
}

BEST = {
    'eagle-i15-pro-max': 'Riding and water, without spending much',
    'dolphin-1': 'Vlogging on dry land with a wireless mic',
    'dolphin-2-creator': 'One kit with the mic, mounts and spare battery',
    'dolphin-2-standard': 'Level video on rough rides and under water',
    'eagle-i12': 'A first camera, with a light built in',
    'wireless-mic': 'Clear voice on a Dolphin camera',
    'dc-102-pro': 'The sharpest front video in the range',
    'dc-101-proadas': 'Driver alerts and GPS for less',
    'dc-101-wifi-duo': 'Front and rear video at the lowest price',
    'cinemagic-101': 'Rooms that are not fully dark',
    'cinemagic-102-pro': 'The biggest picture, in a dark room',
    'cinemagic-103-air': 'Moving from room to room',
}

# Product stories: (index of the store's feature image, title, text). Images on one page share a shape.
FEATS = {
    'eagle-i15-pro-max': [
        (5, 'Control it from your phone', 'Preview, record and share over the built-in WiFi.'),
        (1, 'EIS 2.0 with a 6-axis gyroscope', 'Electronic stabilisation for smoother video.'),
        (2, 'Two screens', 'A 2 inch touch screen at the back and 1.4 inches at the front for framing yourself.'),
        (3, 'External mic support', 'Takes the FitSpark Type-C mic. Switch it on in the settings first.'),
        (4, 'Waterproof to 30 m in its case', 'Swim, snorkel or dive with the case on.'),
        (6, 'Time-lapse and slow motion', 'Up to 120 frames a second in 1080p and 720p.')],
    'dolphin-1': [
        (0, 'A 2.2 inch screen with no black borders', 'A true 16:9 screen, so your video fills all of it.'),
        (1, 'Two screens', '2.2 inch touch at the back, 1.3 inch at the front.'),
        (2, 'EIS 3.0 with a 6-axis gyroscope', 'Reads every tilt and steadies the video.'),
        (4, 'Wireless remote', 'Three buttons: record, take a photo and switch screens.')],
    'dolphin-2': [
        (0, '4K at 30 frames a second', 'Review it on the 2.2 inch Gorilla Glass screen.'),
        (2, 'Horizon Lock EIS', 'Keeps the frame level when the ground is not.'),
        (3, 'Shoots vertical', 'Native 9:16, so nothing is cropped for Reels.'),
        (4, 'Waterproof to 30 m in its case', 'The sealed housing keeps the controls within reach.'),
        (6, 'Wireless mic support', 'Works with the FitSpark wireless mic for voice.'),
        (7, 'A remote on your wrist', 'Three buttons: video, photo and screen.')],
    'eagle-i12': [
        (10, '4K at 30 frames a second', '2.7K at 60, and 1080p at 120 for slow motion.'),
        (2, 'EIS with a 6-axis gyroscope', 'Steadier video on a bike or on foot.'),
        (3, 'Waterproof to 30 m in its case', 'The housing is in the box.'),
        (9, 'A built-in flashlight', 'Light for caves, camps and night shots.')],
    'wireless-mic': [
        (0, '48 kHz, 16-bit sound', 'Signal to noise between 78 and 89 dB.'),
        (1, 'Clips to your shirt', 'With side keys, a clip and a windscreen.'),
        (2, 'About 8 hours on a charge', 'A 300 mAh battery that charges over Type-C.'),
        (6, 'Listen while you record', 'Plug in 3.5 mm earphones. They are not included.')],
    'dc-102-pro': [
        (1, 'Night video with glare control', 'Balanced exposure after sunset, from a Sony Starvis sensor.'),
        (2, 'A 3.16 inch screen', 'Check footage and change settings in the car.'),
        (7, 'GPS and WiFi built in', 'Logs your route and sends clips to your phone.'),
        (8, '24-hour parking mode', 'The hardwire kit in the box works with 12 V and 24 V vehicles.'),
        (9, 'Controlled from the app', 'Watch live, download clips and change settings.'),
        (10, '130° in front, 120° behind', 'A sudden impact locks the clip so it is not overwritten.')],
    'dc-101-proadas': [
        (0, '2K in front, Full HD behind', 'Both cameras record the whole drive.'),
        (1, 'Four driver alerts', 'Lane departure, forward collision, pedestrian, and stop and go.'),
        (2, 'A 2.7 inch screen', 'Runs on a supercapacitor, made for hot and cold cars.'),
        (3, 'Night video with glare control', 'Balanced exposure on a Novatek chipset.'),
        (8, 'GPS and WiFi built in', 'Logs your route and speed, and sends clips to your phone.'),
        (9, '24-hour parking mode', 'Movement starts a recording. The hardwire kit is in the box.')],
    'dc-101-wifi-duo': [
        (0, 'A 2.7 inch screen', 'Play recordings back from your dashboard.'),
        (2, 'Night video with glare control', 'Balanced exposure on a Novatek chipset.'),
        (3, '24-hour parking mode', 'Needs the hardwire kit, which is sold separately.'),
        (4, '130° in front, 120° behind', 'An impact locks the clip so it is not overwritten.'),
        (8, 'Made for hot and cold cars', 'A supercapacitor in place of a battery.'),
        (9, 'Controlled from the app', 'Watch recordings, download clips and change settings.')],
    'cinemagic-101': [
        (8, 'A fully sealed optical engine', 'Keeps dust off the optics, with nothing to clean.'),
        (6, 'HDMI ARC, USB, Ethernet and 3.5 mm', 'For streaming sticks, consoles and speakers.'),
        (7, 'WiFi 6', 'Smoother streaming and faster downloads.'),
        (11, 'Protected against LCD burnout', 'Made to keep its picture for longer.')],
    'cinemagic-102-pro': [
        (0, 'A fully sealed optical engine', 'No open vents near the optics for dust to settle in.'),
        (1, 'Tilts to meet the wall', 'Set it on the floor, a coffee table or a shelf.'),
        (5, 'HDR10', 'More detail in the bright and dark parts of the picture. The panel is native 1080p.'),
        (3, 'HDMI ARC, USB and 3.5 mm', 'For streaming sticks, consoles and speakers.'),
        (4, 'WiFi 6', 'A faster, steadier connection for streaming.'),
        (6, 'Warranty pick-up from your door', 'Free, both ways, anywhere in India for a year.')],
    'cinemagic-103-air': [
        (0, 'A fully sealed optical engine', 'Dust stays out when you carry it around.'),
        (1, '1.6 kg, and it tilts', 'Light enough to carry in one hand.'),
        (2, 'Autofocus and auto keystone', 'The picture sharpens and straightens itself.'),
        (3, 'HDMI ARC, USB and 3.5 mm', 'For a laptop, FireStick, console or headphones.')],
}
FEATS['dolphin-2-creator'] = FEATS['dolphin-2-standard'] = FEATS.pop('dolphin-2')

# Side by side: every model in a category answers the same questions
COMPARE = {
    'action': (['eagle-i12', 'eagle-i15-pro-max', 'dolphin-1', 'dolphin-2-standard'], [
        ('Video', ['4K30', '4K30', '4K30', '4K30']),
        ('Stabilisation', ['EIS', 'EIS 2.0', 'EIS 3.0', 'Horizon Lock']),
        ('Waterproof', ['30 m, with case', '30 m, with case', 'No', '30 m, with case']),
        ('Main screen', ['2.0 in', '2.0 in, touch', '2.2 in, touch', '2.2 in, touch']),
        ('Front screen', ['None listed', '1.4 in', '1.3 in', '1.3 in']),
        ('Add-on mic', ['Type-C, wired', 'Type-C, wired', 'Wireless', 'Wireless']),
        ('Battery', ['850 mAh', '1000 mAh', '1000 mAh', '1000 mAh'])]),
    'dash': (['dc-101-wifi-duo', 'dc-101-proadas', 'dc-102-pro'], [
        ('Front video', ['2K', '2K', '2.7K HDR']),
        ('Rear video', ['Full HD', 'Full HD', 'Full HD']),
        ('Sensor', ['4 MP', '4 MP', '5 MP Sony Starvis']),
        ('Driver alerts', ['None', '4', '4']),
        ('GPS', ['No', 'Yes', 'Yes']),
        ('Hardwire kit', ['Sold separately', 'In the box', 'In the box']),
        ('Screen', ['2.7 in', '2.7 in', '3.16 in'])]),
    'projector': (['cinemagic-103-air', 'cinemagic-102-pro', 'cinemagic-101'], [
        ('Brightness', ['250 ANSI lumens', '600 ANSI lumens', '900 ANSI lumens']),
        ('Resolution', ['1080p, takes 4K', '1080p, takes 4K', '1080p, takes 4K']),
        ('Largest picture', ['150 in', '300 in', '120 in']),
        ('Speakers', ['1 × 3 W', '2 × 5 W', '2 × 5 W']),
        ('Weight', ['1.6 kg', '3.2 kg', 'Not listed'])]),
}
