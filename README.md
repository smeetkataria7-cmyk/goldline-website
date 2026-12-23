# Goldline — website redesign concepts

Four homepage directions for **Goldline I Tech Solutions Pvt. Ltd.** (goldline.in), an authorised IT products distributor in Tardeo, Mumbai, established 1993.

| # | Path | Direction | Idea |
|---|--------|-----------|------|
| 01 | `/1` | **The Ledger** | Industrial and editorial. Paper, ink, one gold accent, spec-sheet grid, condensed type. |
| 02 | `/2` | **Originals Only** | Bold and graphic. The "no compatibles, refills or refurbished" rule becomes the whole brand. |
| 03 | `/3` | **The Godown** | Logistics and tactile. Kraft, stencil type, shipping labels, an "aisle" product range, a quote builder. |
| 04 | `/4` | **Bombay Deco** | Mumbai Art Deco heritage. Deep green, brass, Bodoni, arches and sunbursts. |

**`/` (root `index.html`) is the client's current site**, archived as-is from goldline.in for before/after comparison (`Default.aspx.html`, `css/`, `js/`, `images/` etc. belong to it). `concepts.html` links all four new directions.

Each concept is a single, self-contained, responsive `index.html` (HTML + CSS, Google Fonts, no build step).

## Preview

Serve the folder:

```bash
python3 -m http.server 8000
# original:  http://localhost:8000/
# versions:  http://localhost:8000/1/ … /4/
# overview:  http://localhost:8000/concepts.html
```

## Content source

Copy is rewritten from the current goldline.in site: history, brands, product range, mission and contact details. Typos on the old site are corrected (Seagate, Ricoh, Brother, toner).

## To confirm with the client before production

- **Brand list:** Samsung's printer business moved to HP in 2017. Check which authorisations are still current, and whether to add Epson, Ricoh, Dell and Lenovo (all sold on the old site).
- **Opening hours:** "Mon–Sat, 10:00–19:00" is a placeholder.
- **Stock and lead-time claims:** "Same-day dispatch", "reply within one working day" and the per-category availability labels need sign-off.
- **Testimonials and client logos:** none are included. The testimonial on the old site looks like template placeholder text, so ask for real ones.
- **Forms:** they currently use `mailto:`. Production needs a real form handler (e.g. Formspree, Netlify Forms, or the client's backend) plus spam protection.
- **Photography:** the concepts are typography-led. Real photos of the godowns, team and office would strengthen 03 and 04.
- **HTTPS:** the current site serves a self-signed certificate. The new hosting needs a valid one.
