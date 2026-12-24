# Goldline website redesign

Four complete website directions for **Goldline I Tech Solutions Pvt. Ltd.** (goldline.in), an authorised IT products distributor in Tardeo, Mumbai, established 1993.

All four use Goldline's own brand: the green "G" cube logo, the green and charcoal palette, the teal from their product imagery, and their real product photos and brand logos.

## Structure

| Path | What |
|------|------|
| `/` (`index.html`) | **Current goldline.in site**, archived as-is for before/after comparison (`*.aspx.html`, `css/`, `js/`, `images/`, `products/` belong to it) |
| `/concepts.html` | Overview page linking all four versions |
| `/1/` | **The Ledger**: clean spec-sheet grid, paper white, charcoal and green |
| `/2/` | **Originals Only**: bold poster style, dark charcoal and bright green |
| `/3/` | **The Godown**: warehouse and logistics, shipping labels, stencil type |
| `/4/` | **Bombay Deco**: Mumbai Art Deco, deep green, cream and teal |
| `/assets/` | Shared logo files, product photos, category images and brand logos |
| `/_build/` | Generator source (templates, themes, product data) |

Every version has the same 13 pages:

`index` · `about` · `products` · `printers` · `cartridges` · `computers` · `mobiles` · `storage` · `bags` · `paper` · `why-original` · `clients` · `contact`

## What works

- Full navigation with a Products dropdown on desktop and a slide-out menu on mobile
- All buttons and links point to real pages (checked: 0 broken links)
- Every product has an **Enquire** button that opens the contact form pre-filled with that model
- Cartridge finder on the cartridges page: printer brand and model go straight into an enquiry
- Enquiry form with validation that opens the visitor's email app addressed to enquiry@goldline.in
- Responsive layouts, tested at 360, 390, 768 and 1440 px wide
- Click-to-call phone numbers, WhatsApp link and Google Map on the contact page

## Preview

Open `concepts.html` through any static server:

```bash
python3 -m http.server 8000
# overview: http://localhost:8000/concepts.html
```

Or turn on **GitHub Pages** (Settings → Pages → Deploy from branch → `main`, folder `/`). The site is then live at `https://<user>.github.io/goldline-website/concepts.html`.

## Editing

The pages are generated. Change the content or templates in `_build/`, then rebuild:

```bash
cd _build
pip install jinja2
python3 build.py      # writes to _build/out/1 … 4 and out/assets
```

- Shared content (address, phone numbers, categories, testimonials): `_build/build.py`
- Shared page templates: `_build/templates/`
- Each direction's look and homepage: `_build/themes/1` … `4` (`style.css`, `home.html`)

## To confirm with the client before launch

- **Product models:** the product listings come from the current site and date from about 2015 (e.g. 5th-gen Core i5 laptops, iPhone 6S). They need replacing with the current range.
- **Testimonials:** adapted from the current site and attributed by sector only. The originals look like template text, so ask for real quotes and permission to name clients.
- **Brand authorisations:** confirm which are current. Samsung sold its printer business to HP in 2017.
- **Opening hours:** "Mon–Sat, 10 am – 7 pm" is a placeholder.
- **Service claims:** "same-day dispatch", "reply within one working day" and the stock labels need sign-off.
- **Forms:** they currently hand off to the visitor's email app. For launch, connect a form service (e.g. Formspree, Netlify Forms) or the client's CRM.
- **Photography:** product photos are the small originals from the current site. New photos of products, godowns, office and team would lift every version.
- **HTTPS:** the current site has a self-signed certificate. The new hosting needs a valid one.
