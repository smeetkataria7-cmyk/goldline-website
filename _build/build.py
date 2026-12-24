#!/usr/bin/env python3
"""Generates the four Goldline site versions (/1 … /4) from shared content + per-theme templates."""
import json, os, re, shutil
from jinja2 import Environment, FileSystemLoader, ChoiceLoader

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
P = json.load(open(os.path.join(HERE, 'products.json')))

def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')

def tidy_group(title):
    fixes = {'Brothers Printers': 'Brother printers', 'lenovo PC and laptops': 'Lenovo PCs & laptops',
             'HP PC and Laptops': 'HP PCs & laptops', 'Dell PC and Laptops': 'Dell PCs & laptops',
             'Apple IPad': 'Apple iPad', 'Apple IPhones': 'Apple iPhone', 'Samsung Note': 'Samsung Galaxy Note',
             'Samsung Tab': 'Samsung Galaxy Tab', 'Samsung Mobiles': 'Samsung smartphones', 'Basic Phones': 'Samsung basic phones',
             'Targus Laptop carry Case': 'Targus laptop cases', 'Targus Backpacks': 'Targus backpacks',
             'Seagate External HDD': 'Seagate external drives', 'Seagate Internal HDD': 'Seagate internal drives',
             'Pendrive': 'Pen drives', 'Memory Card': 'Memory cards'}
    return fixes.get(title, title.replace(' Printers', ' printers'))

def tidy_item(it):
    it = dict(it)
    it['color'] = it['color'].replace('Glod', 'Gold')
    it['img'] = '../assets/' + it['img']
    it['specs'] = [s for s in it['specs'] if s][:4]
    return it

def groups(*keys):
    out = []
    for k in keys:
        for g in P[k]:
            if g['items']:
                t = tidy_group(g['title'])
                out.append({'title': t, 'id': slug(t), 'items': [tidy_item(i) for i in g['items']]})
    return out

SITE = dict(
    name='Goldline', legal='Goldline I Tech Solutions Pvt. Ltd.', founded=1993, years=2026 - 1993,
    address=['Arun Chambers, Basement No. 17', 'Tardeo, Mumbai Central (W)', 'Mumbai 400034'],
    board='022 4213 1000', board_tel='+912242131000', mobile='+91 90293 67707', mobile_tel='+919029367707',
    email='enquiry@goldline.in', sales='sales@goldline.in', admin='admin@goldline.in',
    hours='Mon–Sat, 10:00 am – 7:00 pm',
    map='https://maps.google.com/maps?q=Arun%20Chambers%2C%20Tardeo%2C%20Mumbai%20400034&z=15&output=embed',
    brands=['hp', 'canon', 'brother', 'xerox', 'samsung', 'microsoft', 'seagate'],
    brand_names=dict(hp='HP', canon='Canon', brother='Brother', xerox='Xerox', samsung='Samsung', microsoft='Microsoft', seagate='Seagate'),
)

CATS = [
    dict(slug='printers', title='Printers', long='Printers & copiers', tile='printers',
         short='Laser, inkjet and multifunction printers for desks and departments.',
         intro='Laser, inkjet and multifunction machines from HP, Canon, Brother, Epson, Ricoh and Samsung. Single-function or all-in-one, mono or colour, for one desk or a whole floor.',
         brands='HP · Canon · Brother · Epson · Ricoh · Samsung', groups=groups('printers')),
    dict(slug='cartridges', title='Cartridges', long='Toner & ink cartridges', tile='cartridges',
         short='Original toner and ink for every major printer brand, held in ready stock.',
         intro='Original toner and ink cartridges from the makers. Never compatibles, never refills. Tell us your printer model and we will tell you exactly what fits.',
         brands='HP · Canon · Brother · Xerox · Samsung · Epson', groups=[]),
    dict(slug='computers', title='Computers', long='Laptops & desktops', tile='computers',
         short='Business laptops, desktops and all-in-ones from HP, Dell and Lenovo.',
         intro='Laptops, desktops, all-in-ones and tablets from HP, Dell and Lenovo, configured for office work and supplied with full manufacturer warranty.',
         brands='HP · Dell · Lenovo', groups=groups('computers')),
    dict(slug='mobiles', title='Mobiles & tablets', long='Mobiles & tablets', tile='mobiles',
         short='Apple and Samsung phones and tablets for teams of any size.',
         intro='Apple iPhone and iPad, and Samsung Galaxy phones and tablets, supplied for corporate fleets with GST invoicing.',
         brands='Apple · Samsung', groups=groups('apple', 'samsung')),
    dict(slug='storage', title='Storage', long='Storage & memory', tile='storage',
         short='Seagate internal and external drives, pen drives and memory cards.',
         intro='Seagate internal and portable hard drives, plus pen drives and memory cards, for backups, laptops and servers.',
         brands='Seagate · HP', groups=groups('seagate')),
    dict(slug='bags', title='Bags', long='Laptop bags & backpacks', tile='bags',
         short='Targus laptop cases, messengers and backpacks.',
         intro='Targus laptop cases, top-loaders, messengers and backpacks, from the company that invented the laptop case.',
         brands='Targus', groups=groups('targus')),
    dict(slug='paper', title='Paper', long='Copier & specialty paper', tile='paper',
         short='Copier, inkjet and specialty paper by the ream or by the carton.',
         intro='Copier, inkjet, photo and specialty paper, by the ream or by the carton, delivered with your consumables.',
         brands='Copier · Inkjet · Specialty', groups=[]),
]
COLLAGE = {'printers': ['products/hp1_images.jpg', 'products/can1_images.jpg', 'products/brother3_images.jpg'], 'cartridges': ['tiles/cartridges.jpg', 'products/hp4_images.jpg', 'tiles/original.jpg'], 'computers': ['products/hplap1_images.jpg', 'products/delldes1_images.jpg', 'products/lentab1_images.jpg'], 'mobiles': ['products/iphone1_images.jpg', 'products/note1_images.jpg', 'products/ipad1_images.jpg'], 'storage': ['products/external1_images.png', 'products/internal1_images.png', 'products/pen1_images.jpg'], 'bags': ['products/laptopbags1_images.png', 'products/backpacks2_images.png', 'products/laptopbags3_images.png'], 'paper': ['tiles/paper.jpg', 'products/eps1_images.jpg', 'tiles/printers.jpg']}
for c in CATS:
    c['collage'] = ['../assets/' + p for p in COLLAGE[c['slug']]]
PAGE_COLLAGE = dict(about=['tiles/original.jpg','products/hp1_images.jpg','products/hplap1_images.jpg'], products=['products/hp1_images.jpg','products/iphone1_images.jpg','products/external1_images.png'], why=['tiles/original.jpg','tiles/cartridges.jpg','products/hp2_images.jpg'], clients=['products/hplap2_images.jpg','products/hp3_images.jpg','products/laptopbags2_images.png'])
PAGE_COLLAGE = {k: ['../assets/' + p for p in v] for k, v in PAGE_COLLAGE.items()}
CAT = {c['slug']: c for c in CATS}

NAV = [('index.html', 'Home'), ('about.html', 'About'), ('products.html', 'Products'),
       ('why-original.html', 'Why original'), ('clients.html', 'Clients'), ('contact.html', 'Contact')]

TESTIMONIALS = [
    dict(quote='We wanted our bank to buy IT products from professionals rather than local dealers. We started Goldline on a small trial order. They kept their word on quality and service, and we moved our contract to them.',
         who='Director', org='Banking sector client'),
    dict(quote='They understood a complex order and delivered everything we asked for, on time. Their quotation came in well below the market, and the team work was excellent.',
         who='Procurement lead', org='Corporate client'),
    dict(quote='I do not trust easily with my own company. Once we started buying from Goldline, every product was 100% original. We now bring them all our IT requirements.',
         who='Owner', org='SME client'),
]

ORIGINAL_POINTS = [
    ('Twice the prints', 'Independent testing commissioned by HP found original HP ink produced around twice as many pages as refilled cartridges.'),
    ('Fewer failures', 'In the same tests, 42% of refilled ink cartridges were dead on arrival or failed early. None of the original HP LaserJet cartridges tested failed.'),
    ('Warranty stays valid', 'Each original cartridge and printhead carries the maker\'s warranty against defects, and using originals protects your printer\'s own warranty.'),
    ('Recycling built in', 'OEM programmes such as HP Planet Partners take back used cartridges. HP has collected more than 159 million since 1997.'),
]

PAGES = [
    ('index.html', 'home.html', dict(title='Original IT supplies since 1993')),
    ('about.html', 'about.html', dict(title='About Goldline')),
    ('products.html', 'products.html', dict(title='Products')),
    ('why-original.html', 'why.html', dict(title='Why original')),
    ('clients.html', 'clients.html', dict(title='Clients')),
    ('contact.html', 'contact.html', dict(title='Contact & quotes')),
] + [(c['slug'] + '.html', 'category.html', dict(title=c['long'], cat=c)) for c in CATS]


def build(theme):
    tdir = os.path.join(HERE, 'themes', theme)
    env = Environment(loader=ChoiceLoader([FileSystemLoader(tdir), FileSystemLoader(os.path.join(HERE, 'templates'))]),
                      autoescape=True, trim_blocks=True, lstrip_blocks=True)
    meta = json.load(open(os.path.join(tdir, 'theme.json')))
    dest = os.path.join(OUT, theme)
    os.makedirs(os.path.join(dest, 'assets'), exist_ok=True)
    css = open(os.path.join(HERE, 'templates', 'core.css')).read() + '\n/* ===== Theme ===== */\n' + open(os.path.join(tdir, 'style.css')).read()
    open(os.path.join(dest, 'assets', 'style.css'), 'w').write(css)
    shutil.copy(os.path.join(HERE, 'templates', 'site.js'), os.path.join(dest, 'assets', 'site.js'))
    for fname, tpl, ctx in PAGES:
        html = env.get_template(tpl).render(site=SITE, cats=CATS, cat_map=CAT, nav=NAV, page=fname, theme=meta,
                                            testimonials=TESTIMONIALS, original_points=ORIGINAL_POINTS, pc=PAGE_COLLAGE, **ctx)
        open(os.path.join(dest, fname), 'w').write(html)
    print('built', theme, len(PAGES), 'pages')

if __name__ == '__main__':
    for t in sorted(d for d in os.listdir(os.path.join(HERE, 'themes')) if os.path.exists(os.path.join(HERE, 'themes', d, 'theme.json'))):
        build(t)
