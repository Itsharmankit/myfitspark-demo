"""Words and picture choices for the pages, kept apart from the templates in build.py.
Every claim here comes from tools/products.json, tools/products_extra.json or the store's own product pages."""

# Gallery photos after the main one: which of the store's overview images to show
SHOTS = {
    'eagle-i15-pro-max': ['over1', 'over2', 'over6'], 'dolphin-1': ['over2', 'over3', 'over6'],
    'dolphin-2-standard': ['over6', 'feat5', 'over4'], 'eagle-i12': ['over3', 'over1', 'over5'],
    'wireless-mic': ['over0', 'over3', 'over4'], 'dc-102-pro': ['over1', 'over4', 'over0'], 'dc-101-proadas': ['over1', 'over0', 'over2'],
    'dc-101-wifi-duo': ['over2', 'over1', 'over3'], 'cinemagic-101': ['over0', 'over1', 'over3'],
    'cinemagic-102-pro': ['over2', 'over1', 'over4'], 'cinemagic-103-air': ['over1', 'over4', 'over3'],
    # Four: its own main picture too, with the mic, so the two Dolphin 2.0 packs can be told apart
    'dolphin-2-creator': ['over3', 'over5', 'over6', 'feat5'],
}

# The store prints words on its pictures. CROP keeps the part without any; ERASE paints over words on a plain ground first.
# Both are fractions of the picture: left, top, right, bottom.
CROP = {
    'eagle-i15-pro-max__feat5': (0, .06, 1, .81), 'eagle-i15-pro-max__feat1': (0, .245, 1, .995), 'eagle-i15-pro-max__feat2': (0, .165, 1, .915),
    'eagle-i15-pro-max__feat3': (0, .07, .70, .595), 'eagle-i15-pro-max__feat4': (.12, .16, .853, .71), 'eagle-i15-pro-max__feat6': (.04, .15, 1, .87),
    'dolphin-1__feat0': (.087, .08, .913, .70), 'dolphin-1__feat1': (0, .125, 1, .875), 'dolphin-1__feat2': (.015, .515, .445, .8375), 'dolphin-1__feat3': (.15, .09, .75, .54),
    'dolphin-2-standard__feat0': (.43, 0, 1, 1), 'dolphin-2-standard__feat2': (0, 0, .57, 1), 'dolphin-2-standard__feat3': (.07, 0, .64, 1),
    'dolphin-2-standard__feat4': (.04, 0, .61, 1), 'dolphin-2-standard__feat6': (.43, 0, 1, 1), 'dolphin-2-standard__feat7': (.05, 0, .62, 1),
    'dolphin-2-standard__feat5': (0, 0, .57, 1), 'dolphin-2-creator__feat5': (0, 0, .57, 1),
    'dolphin-2-standard__over6': (.105, .215, .895, .8075), 'dolphin-2-creator__over6': (.105, .215, .895, .8075), 'dolphin-2-standard__over4': (.05, .25, .957, .93),
    'dolphin-2-creator__over3': (.015, .14, .965, .8525), 'dolphin-2-creator__over5': (0, .135, 1, .92),
    'eagle-i12__fimg10': (0, 0, .853, .64), 'eagle-i12__fimg2': (0, .06, 1, .81), 'eagle-i12__fimg3': (0, .14, .947, .85), 'eagle-i12__fimg9': (0, .08, .947, .79),
    'wireless-mic__fimg5': (.31, .38, 1, .90),
    'dc-102-pro__feat1': (.22, .245, .96, .80), 'dc-102-pro__feat2': (.08, .18, .92, .81), 'dc-102-pro__feat7': (.02, .24, .78, .81),
    'dc-102-pro__feat8': (.13, .04, .857, .585), 'dc-102-pro__feat9': (0, .03, 1, .78), 'dc-102-pro__feat10': (.08, .18, .92, .81),
    'dc-101-proadas__feat0': (.40, .235, .86, .58), 'dc-101-proadas__feat1': (0, .24, 1, .99), 'dc-101-proadas__feat2': (.2, .22, .8, .67),
    'dc-101-proadas__feat3': (.12, .24, .80, .75), 'dc-101-proadas__feat8': (0, .25, 1, 1), 'dc-101-proadas__feat9': (.07, .24, .69, .705),
    'dc-101-wifi-duo__feat0': (0, .05, 1, .80), 'dc-101-wifi-duo__feat2': (.2, .24, .987, .83), 'dc-101-wifi-duo__feat3': (.14, .03, .86, .57),
    'dc-101-wifi-duo__feat4': (.09, .21, .903, .82), 'dc-101-wifi-duo__feat8': (.47, .245, 1, .6425), 'dc-101-wifi-duo__feat9': (0, .06, 1, .81),
    'cinemagic-101__feat0': (.08, .30, .92, .93), 'cinemagic-101__slide0': (.385, 0, .993, 1),
    'cinemagic-102-pro__feat5': (.055, .11, .945, 1), 'cinemagic-102-pro__feat3': (.1, .15, .9, .95), 'cinemagic-103-air__feat3': (.2, .1, 1, .9),
    'cat__action': (0, 0, .853, .64), 'cat__dash': (0, .05, 1, .80), 'cat__projector': (.385, 0, .993, 1),
}
ERASE = {
    'eagle-i15-pro-max__feat5': [(.03, .03, .43, .17)],
    'dolphin-2-standard__feat4': [(.53, .62, .5633, .662)],
    'dolphin-2-creator__over3': [(.04, .80, .55, .92), (.70, .80, .98, .92)],
    'dolphin-2-standard__over6': [(.24, .765, .76, .95)], 'dolphin-2-creator__over6': [(.24, .765, .76, .95)],
    'dolphin-2-creator__over5': [(0, .56, 1, .60), (.76, .60, .79, .94), (.78, .8585, 1, .925), (0, .915, .78, .945)],
    'dc-101-proadas__feat1': [(.12, .53, .92, .60), (.12, .90, .92, .98)],
    'cinemagic-102-pro__feat0': [(0, .77, 1, 1)], 'cinemagic-102-pro__feat1': [(.0, .0, .5, .34)], 'cinemagic-102-pro__feat5': [(.1, .14, .9, .33)],
    'cinemagic-102-pro__feat3': [(.1, .1, .9, .27), (.05, .715, .95, .90)], 'cinemagic-102-pro__feat4': [(.58, .14, 1, .44)], 'cinemagic-102-pro__feat6': [(0, 0, .45, .135), (0, .135, .33, .213), (0, .25, .292, .335), (0, .37, .26, .455)],
    'cinemagic-103-air__feat3': [(0, .2, .56, .65)],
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

# Product stories: (the store's picture, title, text). Every picture is cut to 4:3.
FEATS = {
    'eagle-i15-pro-max': [
        ('feat5', 'Control it from your phone', 'Preview, record and share over the built-in WiFi.'),
        ('feat1', 'EIS 2.0 with a 6-axis gyroscope', 'Electronic stabilisation for smoother video. Off on the left, on on the right.'),
        ('feat2', 'Two screens', 'A 2 inch touch screen at the back and 1.4 inches at the front for framing yourself.'),
        ('feat3', 'External mic support', 'Takes the FitSpark Type-C mic. Switch it on in the settings first.'),
        ('feat4', 'Waterproof to 30 m in its case', 'Swim, snorkel or dive with the case on.'),
        ('feat6', 'Time-lapse and slow motion', 'Up to 120 frames a second in 1080p and 720p.')],
    'dolphin-1': [
        ('feat0', 'A 2.2 inch screen with no black borders', 'A true 16:9 screen, so your video fills all of it.'),
        ('feat1', 'Two screens', '2.2 inch touch at the back, 1.3 inch at the front. A button on the wireless remote switches between them.'),
        ('feat2', 'EIS 3.0 with a 6-axis gyroscope', 'Reads every tilt and steadies the video.'),
        ('feat3', 'Wireless mic support', 'Works with the FitSpark wireless mic, which is sold separately.')],
    'dolphin-2': [
        ('feat0', '4K at 30 frames a second', 'Review it on the 2.2 inch Gorilla Glass screen.'),
        ('feat2', 'Horizon Lock EIS', 'Keeps the frame level when the ground is not.'),
        ('feat3', 'Shoots vertical', 'Native 9:16, so nothing is cropped for Reels.'),
        ('feat4', 'Waterproof to 30 m in its case', 'The sealed housing keeps the controls within reach.'),
        ('feat6', 'Wireless mic support', 'Works with the FitSpark wireless mic for voice.'),
        ('feat7', 'A remote on your wrist', 'Three buttons: video, photo and screen.')],
    'eagle-i12': [
        ('feat10', '4K at 30 frames a second', '2.7K at 60, and 1080p at 120 for slow motion.'),
        ('feat2', 'EIS with a 6-axis gyroscope', 'Steadier video on a bike or on foot. Off on the left, on on the right.'),
        ('feat3', 'Waterproof to 30 m in its case', 'The housing is in the box.'),
        ('feat9', 'A built-in flashlight', 'Light for caves, camps and night shots.')],
    'wireless-mic': [
        ('feat5', '48 kHz, 16-bit sound', 'Signal to noise between 78 and 89 dB.'),
        ('over6', 'Clips to your shirt', 'With side keys, a clip and a windscreen.'),
        ('over5', 'About 8 hours on a charge', 'A 300 mAh battery that charges over Type-C.'),
        ('over1', 'Listen while you record', 'Plug in 3.5 mm earphones. They are not included.')],
    'dc-102-pro': [
        ('feat1', 'Night video with glare control', 'Balanced exposure after sunset, from a Sony Starvis sensor.'),
        ('feat2', 'A 3.16 inch screen', 'Check footage and change settings in the car.'),
        ('feat7', 'GPS and WiFi built in', 'Logs your route and sends clips to your phone.'),
        ('feat8', '24-hour parking mode', 'The hardwire kit in the box works with 12 V and 24 V vehicles.'),
        ('feat9', 'Controlled from the app', 'Watch live, download clips and change settings.'),
        ('feat10', '130° in front, 120° behind', 'A sudden impact locks the clip so it is not overwritten.')],
    'dc-101-proadas': [
        ('feat0', '2K in front, Full HD behind', 'Both cameras record the whole drive.'),
        ('feat1', 'Four driver alerts', 'Lane departure, forward collision, pedestrian, and stop and go.'),
        ('feat2', 'A 2.7 inch screen', 'Runs on a supercapacitor, made for hot and cold cars.'),
        ('feat3', 'Night video with glare control', 'Balanced exposure on a Novatek chipset.'),
        ('feat8', 'GPS and WiFi built in', 'Logs your route and speed, and sends clips to your phone.'),
        ('feat9', '24-hour parking mode', 'Movement starts a recording. The hardwire kit is in the box.')],
    'dc-101-wifi-duo': [
        ('feat0', 'A 2.7 inch screen', 'Play recordings back from your dashboard.'),
        ('feat2', 'Night video with glare control', 'Balanced exposure on a Novatek chipset.'),
        ('feat3', '24-hour parking mode', 'Needs the hardwire kit, which is sold separately.'),
        ('feat4', '130° in front, 120° behind', 'An impact locks the clip so it is not overwritten.'),
        ('feat8', 'Made for hot and cold cars', 'A supercapacitor in place of a battery.'),
        ('feat9', 'Controlled from the app', 'Watch recordings, download clips and change settings.')],
    'cinemagic-101': [
        ('slide0', 'Protected against LCD burnout', 'Made to keep its picture for longer.'),
        ('feat0', 'HDR10', 'More detail in the bright and dark parts of the picture. HDR10 on the left, standard on the right.'),
        ('over2', 'A fully sealed optical engine', 'Keeps dust off the optics, with nothing to clean.'),
        ('over5', 'HDMI ARC, USB, Ethernet and 3.5 mm', 'For streaming sticks, consoles and speakers. WiFi 6 is built in too.')],
    'cinemagic-102-pro': [
        ('feat0', 'A fully sealed optical engine', 'No open vents near the optics for dust to settle in.'),
        ('feat1', 'Tilts to meet the wall', 'Set it on the floor, a coffee table or a shelf.'),
        ('feat5', 'HDR10', 'More detail in the bright and dark parts of the picture. The panel is native 1080p.'),
        ('feat3', 'HDMI ARC, USB and 3.5 mm', 'For streaming sticks, consoles and speakers.'),
        ('feat4', 'WiFi 6', 'A faster, steadier connection for streaming.'),
        ('feat6', 'Warranty pick-up from your door', 'Free, both ways, anywhere in India for a year.')],
    'cinemagic-103-air': [
        ('over2', 'A fully sealed optical engine', 'Dust stays out when you carry it around.'),
        ('feat1', '1.6 kg, and it tilts', 'Light enough to carry in one hand.'),
        ('feat2', 'Autofocus and auto keystone', 'The picture sharpens and straightens itself.'),
        ('feat3', 'HDMI ARC, USB and 3.5 mm', 'For a laptop, FireStick, console or headphones.')],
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


# Journal: address, title, date, category, picture, opening line, sections, products to show. {slug} becomes that product's price.
POSTS = [
    ('home-projector-guide', 'Best projector for home: a buying guide for HD projectors', '17 March 2026', 'cinemagic-102-pro-feat4',
     'Start with the light in your room, then the distance to the wall. Resolution comes after that.', [
        ('Brightness decides the room', 'ANSI lumens follow one test method, so you can compare them between brands. A plain "lumens" figure may not. The CINEMAGIC 103 AIR gives 250 and wants a dark room. The 102 PRO gives 600 and also does best in the dark, where it can fill a much larger wall. The 101 gives 900 and copes with a room that is not fully dark.'),
        ('Measure before you order', 'The 101 needs 149 cm for a 55 inch picture and 313 cm for a 120 inch one. Take a tape to the table where the projector will sit and measure to the wall.'),
        ('4K support is not a 4K panel', 'All three models take a 4K signal and show it in 1080p. When a box says "supports 4K", it describes what goes in. Look for the word "native" to learn what comes out.'),
        ('Sound and sockets', 'The 101 and 102 PRO have two 5 W speakers. The 103 AIR has one 3 W speaker, so plan on headphones or a speaker for films. All three have HDMI ARC, USB and 3.5 mm, and the 101 adds Ethernet.')],
     ['cinemagic-103-air', 'cinemagic-102-pro', 'cinemagic-101']),
    ('dash-cams-and-road-safety', 'How dash cams improve road safety and driving records', '16 March 2026', 'dc-102-pro-feat10',
     'A dash cam does two jobs: it keeps a record you can show, and the better ones warn you before you need it.', [
        ('A record nobody has to remember', 'The camera records in a loop and writes over the oldest clips. If it feels an impact, it locks that clip so it is not overwritten.'),
        ('Warnings, not brakes', 'The DC-102 Pro+ and DC-101 ProADAS give four alerts: lane departure, forward collision, pedestrian, and stop and go. They make you look up. They do not brake or steer.'),
        ('Where you were and how fast', 'Both of those models also have GPS, which saves your route, speed and position with the video. The DC-101 WiFi Duo does not.'),
        ('When you are not in the car', 'Parking mode records around the clock once the camera is wired to the car battery. That needs the hardwire kit, which comes in the box with the two Pro models.')],
     ['dc-101-proadas', 'dc-102-pro']),
    ('dash-cam-prices', 'Car dashboard camera prices: budget dash cams in 2026', '13 March 2026', 'dc-101-wifi-duo-feat9',
     'Three FitSpark models, three prices, and one extra cost that changes the answer.', [
        ('Lowest price: ₹{dc-101-wifi-duo}', 'The DC-101 WiFi Duo records 2K in front and Full HD behind, and sends clips to your phone. It has no GPS and no driver alerts.'),
        ('In the middle: ₹{dc-101-proadas}', 'The DC-101 ProADAS records the same video on the same size of screen. The extra money buys GPS, four driver alerts and the hardwire kit.'),
        ('Top of the range: ₹{dc-102-pro}', 'The DC-102 Pro+ moves to 2.7K HDR in front, a 5 MP Sony Starvis sensor and a 3.16 inch screen.'),
        ('The extra cost', 'Parking mode needs a hardwire kit. FitSpark values it at ₹3,500, and the WiFi Duo does not include it. If you want parking mode, the ProADAS is likely to cost less in the end. Add a memory card to any of them, and ₹999 if you want it fitted at your door.')],
     ['dc-101-wifi-duo', 'dc-101-proadas', 'dc-102-pro']),
    ('dash-cam-features', 'Dash cam features to check before buying in India', '11 March 2026', 'dc-101-wifi-duo-feat8',
     'Heat, night driving and parking cause more trouble than resolution. Check these first.', [
        ('What powers it', 'A parked car gets very hot in summer, and lithium batteries do not like it. All three FitSpark dash cams use a supercapacitor instead.'),
        ('The sensor, for night video', 'Resolution helps in daylight. After dark, the sensor does the work. The DC-102 Pro+ has a 5 MP Sony Starvis sensor; the two DC-101 models have a 4 MP one.'),
        ('Both ends of the car', 'You can be hit from behind, so look for a rear camera. These record Full HD at the back, with a 130° view in front and 120° behind.'),
        ('The wiring', 'Ask whether the hardwire kit is included, and whether it stops before your car battery runs flat. The DC-102 Pro+ kit works with 12 V and 24 V vehicles and has four cut-off levels.'),
        ('The memory card', 'A dash cam writes all day, which wears out cheap cards. FitSpark recommends Lexar Silver Plus or SanDisk Extreme, 128 to 256 GB.')],
     ['dc-102-pro', 'dc-101-proadas']),
    ('budget-4k-action-cameras', 'Budget action cameras with 4K features', '7 March 2026', 'eagle-i12-feat2',
     'Every FitSpark action camera records 4K at 30 frames a second. So what does the extra money buy?', [
        ('4K starts at ₹{eagle-i12}', 'The EAGLE i12 and the EAGLE i15 Pro Max, at ₹{eagle-i15-pro-max}, both record 4K30. So do the Dolphins, which cost more. Above the first price you pay for steadier video and better screens, not for more pixels.'),
        ('Ask if the 4K is real', 'Some cameras record a smaller picture and stretch it to 4K. That is called interpolation, and it adds no detail. The EAGLE i12 is listed as real 4K with no interpolation.'),
        ('What the lowest price leaves out', 'The i12 has no front screen listed and a smaller 850 mAh battery. In return it has a light built in, which the others in this range do not list.'),
        ('When to record less than 4K', 'Use 2.7K at 60 frames for fast riding, and 1080p at 120 for slow motion. Both look smoother than 4K at 30.')],
     ['eagle-i12', 'eagle-i15-pro-max']),
    ('choosing-an-action-camera', 'What to look for when choosing an action camera', '5 March 2026', 'eagle-i15-pro-max-feat1',
     'Decide where you will use it. That settles most of the list.', [
        ('Steady video', 'All of them use electronic stabilisation. The EAGLE i15 Pro Max has EIS 2.0, the Dolphin 1.0 has EIS 3.0, and the Dolphin 2.0 has Horizon Lock, which keeps the frame level when the bike or board is not.'),
        ('Water', 'The two EAGLE cameras and the Dolphin 2.0 go to 30 m, but only inside the case. Without it they are not waterproof. The Dolphin 1.0 is for dry land.'),
        ('Screens', 'A front screen lets you frame yourself. The i15 Pro Max has 1.4 inches, both Dolphins have 1.3, and the i12 does not list one.'),
        ('Sound', 'FitSpark mics only fit FitSpark cameras. The Dolphins take the wireless one and the EAGLE cameras take a wired Type-C one.'),
        ('Memory card', 'Buy a U3 A2 card from Lexar or SanDisk. Samsung cards are not supported.')],
     ['eagle-i15-pro-max', 'dolphin-1', 'dolphin-2-standard']),
    ('vlogging-camera-for-beginners', 'The best vlogging camera for beginners', '28 February 2026', 'dolphin-1-feat3',
     'You need to see yourself and be heard. Everything else can wait.', [
        ('See yourself', 'Pick a camera with a front screen, or you will cut off your own head. The EAGLE i15 Pro Max and both Dolphins have one.'),
        ('Be heard', 'People forgive a soft picture before they forgive bad sound. Outdoors, a mic on your shirt beats the one in the camera. The FitSpark wireless mic costs ₹{wireless-mic}, runs about 8 hours and works with the Dolphins.'),
        ('Shoot for the phone', 'If you post Reels, the Dolphin 2.0 records in vertical 9:16, so nothing is cropped afterwards.'),
        ('Which one', 'For talking on dry land, the Dolphin 1.0 at ₹{dolphin-1}. For a kit with the mic in the box, the Dolphin 2.0 Creator Pack at ₹{dolphin-2-creator}. To spend less, the EAGLE i15 Pro Max at ₹{eagle-i15-pro-max} with a wired mic.')],
     ['dolphin-1', 'dolphin-2-creator', 'eagle-i15-pro-max']),
    ('4k-action-cameras', '4K action cameras: what to know before buying', '25 February 2026', 'dolphin-2-feat0',
     '4K gives you detail and room to crop. It also asks more of your card and your battery.', [
        ('Frames matter too', 'These cameras record 4K at 30 frames a second. For 60 frames, drop to 2.7K. For slow motion at 120, drop to 1080p.'),
        ('The card has to keep up', 'Use a U3 card. A slow one can stop the recording. The Dolphin 2.0 takes cards up to 256 GB.'),
        ('Carry a spare battery', 'The Dolphin 2.0 is rated for up to 2 hours on its 1000 mAh battery. The EAGLE i15 Pro Max comes with two batteries, and so does the Dolphin 2.0 Creator Pack.'),
        ('Mind the light', 'Small cameras lose detail after sunset. Get closer, add light, or use the EAGLE i12, which has a flashlight built in.')],
     ['eagle-i12', 'eagle-i15-pro-max', 'dolphin-2-standard']),
    ('movie-night-setup', 'Couch, popcorn, CINEMAGIC: a movie night setup', '9 February 2026', 'cinemagic-103-air-feat1',
     'A plain wall, a dark room and ten minutes before everyone sits down.', [
        ('Pick the wall', 'A flat, light-coloured wall is enough. No wall free? The 103 AIR and 102 PRO tilt, so you can aim at the ceiling and lie down.'),
        ('Let it focus', 'Put the projector down and wait. It sharpens the picture itself, and the 103 AIR and 102 PRO straighten the edges too.'),
        ('Plug something in', 'A streaming stick or a console goes in the HDMI port. For better sound, run a speaker from the 3.5 mm socket or connect one over Bluetooth.'),
        ('Lights off', 'The 103 AIR gives 250 ANSI lumens and the 102 PRO 600, and both look their best in the dark. They run below 30 dB, so you hear the film and not the fan.')],
     ['cinemagic-103-air', 'cinemagic-102-pro']),
]
