# Samurai Auto Export — website

Static website for **Samurai Auto Export** (the service name; the operating company is still TBC on the Company page), exporters of used vehicles from Japan to the UK.

White ground, black ink, black header bar. The header menu has six items (Home, Dealer Guide, Calculator, Process, About, Request) followed by the currency switch and the `English | 日本語` language switch; Examples and Catalogue are reached from the home page buttons and the footer. Orange (`#f07832`) and lime (`#c5f542`) are used only as small accents, the same way the printed Vehicle Request Form uses them. On lettering only the wordmark carries colour: the S and the E in orange, the A in trad green (`#006e54`); lime appears only on bars, dots and ticks. The ink-wash scenery shows behind the home hero only; from WHY JAPAN down the home page sits on a black wall (`.home-dark` flips the colour tokens), and the other pages are plain white.

## Publishing on GitHub Pages

The site needs no build step. In the repository on GitHub: **Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: `main`, folder `/ (root)` → Save**. A minute or two later it is live at

https://atsushi-odajima.github.io/car_site/

(`.nojekyll` is included so Pages serves the files exactly as they are.)

## Languages (en-GB and ja)

Every public page exists in British English and in Japanese. English stays at the existing addresses; Japanese lives under `/ja/`.

| Page | English | Japanese |
|------|---------|----------|
| Main site (all hash routes below) | `/` | `/ja/` |
| Dealer Guide | `/dealer-guide/` | `/ja/dealer-guide/` |
| Not found | `404.html` (shows the language of the address that was asked for) | |

- The language is decided by the address alone. Nothing is stored and nobody is redirected by browser language; the `English | 日本語` switch in the header goes to the same page, route, query string and anchor in the other language.
- `index.html` (English) is the single source of the main site. `python3 tools/build_site.py` writes `ja/index.html` from it using the dictionary in `tools/i18n_ja.py`, and `js/i18n-ja.js` for the strings rendered by JavaScript (`SAE_T("English text")` in `js/*.js`). The build stops when a visible string has no Japanese, so a new English sentence cannot reach the Japanese page untranslated. Brand, model, grade and colour names stay as they are.
- The Dealer Guide has one bilingual source, `tools/guide_content.py` (every figure is written once), rendered by `tools/guide_render.py` into both pages. It carries the full content of the PDF guide — both PDFs are in `assets/docs/` and linked from each page.
- The same script writes `sitemap.xml`, `robots.txt` and `404.html`. Canonical and `hreflang` (`en-GB`, `ja`, `x-default`) point at `SITE_ORIGIN` in `tools/build_site.py`.
- After editing `index.html`, `tools/i18n_ja.py` or `tools/guide_content.py`, run `python3 tools/build_site.py` and commit the generated files with the change.

## Pages (one document, hash routes)

| Route        | Contents |
|--------------|----------|
| `#/`         | Hero (kinetic wordmark), key figures, featured stock (flip cards), how it works, request CTA, news |
| `#/stock`    | Example vehicles (nav label EXAMPLES): body-type filters, search, sorting, GBP / JPY switch. These are examples of what the service handles, not stock; prices are labelled guide prices |
| `#/catalog`  | Catalogue (dark UI): Japanese-make dealer listings (¥1M–¥10M, ~12 per make) mirrored in English from public search results on 221616.com — make/model chips, search, sort and a filter bar (price, year, mileage, body, fuel, drive, transmission, one-owner / no-repair-history / service-records flags); shows when the mirror was last synced; each card opens `#/catalog/<id>` with gallery, price block, key facts, dealer condition scores, equipment and specification, plus hand-offs to the calculator (price and size pre-filled) and the request form |
| `#/calculator` | Import cost calculator for UK dealers: Japanese dealer price → estimated landed cost at the dealership, GBP with JPY alongside, import VAT shown separately |
| `#/process`  | How it works in four steps (find the vehicle → confirm & pay → export & shipping → collect in the UK), each with its detail chips. The former 16-step page was removed; `#/process/details` now lands here |
| `#/company`  | About: operator information (bilingual table), then the representative's profile, an Instagram button and his message. `#/representative` lands here. Japanese drafts of the profile and message are in `docs/representative_ja.md` |
| `#/privacy`  | Privacy Notice. Linked from the footer, the request form and the send step |
| `#/request`  | Online version of the Vehicle Request Form (all 13 questions plus contact details; email is the official enquiry channel, so the preferred-contact options are Email and Phone) |

## Structure

```
index.html             main site, English (source)
ja/index.html          main site, Japanese — generated by tools/build_site.py
dealer-guide/, ja/dealer-guide/   Dealer Guide pages — generated
css/style.css          design tokens + all components
css/guide.css, js/guide.js        Dealer Guide styles and behaviour
js/i18n.js             language plumbing (SAE_LANG, SAE_T, language-switch links)
js/i18n-ja.js          Japanese strings for the scripts — generated
tools/build_site.py    builds every generated page (see “Languages”)
tools/i18n_ja.py       all Japanese text of the main site
tools/i18n_html.py     HTML translator used by the build
tools/guide_content.py, tools/guide_render.py   Dealer Guide content and renderer
sitemap.xml, robots.txt, 404.html — generated
js/data.js             sample stock + line-art car drawings
js/ink.js              ink-wash background (black / orange / lime blooms)
js/fx.js               scramble, kinetic letters, reveal, odometer, scroll rail
js/app.js              routing, stock, request form, process-page car marker
js/calc-config.js      ALL calculator figures: exchange-rate default, fee rate and minimum,
                       pre-shipment lump sum, freight bands by vehicle size, duty options,
                       UK local costs, VAT rate — edit here, nothing is hard-coded elsewhere
js/catalog-data.js     catalogue mirror data — generated by tools/catalog_scrape.py (see “Catalogue mirror” below)
tools/catalog_scrape.py  stdlib-only scraper/translator for the catalogue
.github/workflows/catalog.yml  scheduled refresh of the mirror (every 6 h)
js/catalog.js          catalogue list + detail rendering
js/calc.js             calculator arithmetic (JccCalc.compute) and the page behaviour:
                       on "Start Price Estimate" the line-art car drives across a veil over
                       the page (Yokohama → Southampton) and the figures appear when it
                       arrives; editing an input afterwards dims them until the next press
assets/fonts/          Marcellus SC, Della Respira (OFL)
assets/img/            photos (cars/ = stock photos, bg/ = road, yard, highway)
assets/docs/           printable PDF request form (built from tools/request_form.html with `node tools/build_request_pdf.js`)
```

To preview locally, run `python3 -m http.server` in this folder and open http://localhost:8000.

## Before going live

- **Stock** in `js/data.js` is sample data. Replace it with real inventory.
- **Calculator figures** in `js/calc-config.js` are the agreed initial values (£1 = ¥209, 10% / min £500 fee, ¥85,000 pre-shipment, freight £1,603–£2,103 by size, £700 UK local costs, 10% / 0% duty, 20% VAT). The stock list's indicative JPY rate reads the same default. Review them whenever rates change; the page itself says the rate is an editable estimate, not a live one.
- **Contact email**: `CONTACT_EMAIL` in `js/app.js` is a placeholder.
- **Operator information**: the first section of the About page is one bilingual table (English with Japanese underneath): service name, operator (sole trader), address, telephone, secondhand dealer licence number with its issuing authority (Wakayama Prefectural Public Safety Commission), business and contact. Instagram appears only in the representative part of the About page, as an icon button without the handle.
- **Figures** on the home page (auction venues, shipping time and so on) are example copy; check them before relying on them. The placeholder news section was removed.
- **Representative photo** (`assets/img/representative.jpg`) is cropped from the profile photograph in the representative's own portfolio. English names of his clients and former employer follow the portfolio's English page, which marks them as provisional.
- **Photos**: `assets/img/ship.jpg`, `office.jpg` and `handshake.jpg` come from the BE FORWARD corporate site (`handshake.jpg` is no longer used on any page). The car photos in `assets/img/cars/` were supplied by the client and look like manufacturer press images. Confirm usage rights for both or replace them.
- **Background photos** in `assets/img/bg/` are from Wikimedia Commons and free to use:
  - `yard.jpg`: "New cars ready for shipment out of Dundalk Marine Terminal" (NARA 546813), public domain
  - `road.jpg`: "Highway drone shot (Unsplash)", CC0
  - `trails.jpg`: "Car trails on dual highway (Unsplash)", CC0
  - `tokyo-expressway.jpg`: "Highway intersection at night-time (Unsplash)", CC0
  - `forest-road.jpg`: "Driving on winding forest highway in California (Unsplash)", CC0
  - `valley-road.jpg`: "Zigzagging mountain road (Unsplash)", CC0
  - `aqualine.jpg`: "Tokyo Bay Aqua-Line Highway" by Kakidai, CC BY 2.0 — attribution is in the footer; keep it if the photo stays
- **Background blooms** use only these scenery photos (the `-ink.jpg` grayscale copies); the client's car photos appear on the stock cards only.
- **Catalogue data** (`js/catalog-data.js`) is mirrored from public listing pages on 221616.com (Gulliver) for a private portfolio demonstration: specs, prices and equipment flags translated into English (condition items are shown as the source states them: 修復歴なし is "No repair history declared", and anything the source does not state is "Not stated"), photos hot-linked from the source (not copied into the repo). The listings, prices and photos belong to the selling dealer; the page says so. Do not publish this catalogue as a live sales channel without the source's permission, and refresh or remove it before any commercial use.
- **Privacy Notice**: the final eight-section text, written with Japan's Act on the Protection of Personal Information as the baseline and kept to what customers need. It does not name internal tools or procedures, and the working notes behind it are kept outside this repository. Update the notice and its date whenever the way personal information is handled changes.
- **Request form**: the site is static, so the form builds a summary for the customer to send by email (`info@samuraiautoexport.net`) or copy. Connect a form backend (e.g. Formspree, Netlify Forms) to receive requests directly.

## Catalogue mirror

A browser cannot read 221616.com directly (no CORS), so the site cannot query Gulliver live. Instead a scheduled job re-scrapes the search results and commits the data; the page shows the sync time in its header.

- Source query: Japanese makes (Toyota, Lexus, Honda, Nissan, Mazda, Subaru, Daihatsu, Suzuki, Mitsubishi), ¥1,000,000–¥10,000,000 — `https://221616.com/search/toyota_lexus_honda_nissan_mazda_subaru_daihatsu_suzuki_mitsubishi/sellingPriceMin-1000000/sellingPriceMax-10000000/`
- `tools/catalog_scrape.py` (Python 3, standard library only) reads the search page's JSON-LD `ItemList`, then each detail page's `Product` JSON-LD, labelled text fields and `aria-label="…:あり/なし"` equipment flags, translates them with a term table and writes `window.SAE_CATALOG = {generatedAt, sourceUrl, sourceName, cars[]}`. It waits 1.5 s between requests and refuses to overwrite the file if fewer than 10 listings parse.
- `--per-make 12` (what the workflow uses) takes the first 12 listings of each make so all nine makes appear (~108 cars, about 4 minutes); `--pages N` walks the combined search instead.
- `.github/workflows/catalog.yml` runs it every 6 hours (`17 */6 * * *`) and on demand (Actions → “Refresh catalogue mirror” → Run workflow), committing `js/catalog-data.js` only when it changed. GitHub Pages redeploys on that commit. The repository needs Actions enabled with workflow write permission (Settings → Actions → General → Workflow permissions → “Read and write”).
- Manual refresh: `python3 tools/catalog_scrape.py --per-make 12 && git commit -am "chore(catalogue): refresh" && git push`.

## Cloudflare Pages

The site is also published to the Cloudflare Pages project `samurai-motors` (direct upload, no Git integration on the Cloudflare side).

- `tools/build_dist.sh` copies what the site serves (`index.html`, `404.html`, `sitemap.xml`, `robots.txt`, `css/`, `js/`, `assets/`, `dealer-guide/`, `ja/`) into `dist/` and writes a `_headers` file; `dist/` is git-ignored.
- Manual deploy: `bash tools/build_dist.sh && npx wrangler@4 pages deploy dist --project-name samurai-motors --branch main` with `CLOUDFLARE_API_TOKEN` (permission: Account › Cloudflare Pages › Edit) and `CLOUDFLARE_ACCOUNT_ID` set.
- `.github/workflows/deploy-cloudflare.yml` deploys on every push to `main`, after each catalogue refresh, and on demand. It needs the repository secrets `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID` (Settings → Secrets and variables → Actions); until they exist the job skips itself.

### Custom domain and email

- The Pages project serves `samuraiautoexport.net` and `www.samuraiautoexport.net` (proxied CNAMEs to `samurai-motors.pages.dev`, zone on the same Cloudflare account).
- Email for the domain is handled by a separate mail service; its DNS records (MX, SPF, DKIM, DMARC) live in the same Cloudflare zone and are not managed from this repository.
