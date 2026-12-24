# TrendUp — E-Commerce Frontend Template

**Live demo:** [https://fahadjavaid114.github.io/TrendUp-Ecommerce-Template/](https://fahadjavaid114.github.io/TrendUp-Ecommerce-Template/)

A static e-commerce frontend template originally created for an Information and Communication Technology (ICT) course project by **Furqan Ahmed, Fahad Javaid, and M Saad**. The recovered website preserves the original TrendUp men's outerwear catalog and five-page structure, with updated layout, accessible navigation, and local illustrations.

## Features

- Responsive storefront home page and curated featured products.
- Eight-item product catalog with original sample PKR prices.
- Search and sorting by product name or price, with the complete catalog available without JavaScript.
- Lookbook, brand overview and contact-information pages with shared navigation.
- Eight original SVG garment illustrations and local styles; no external images, fonts or runtime dependencies.
- Keyboard-accessible navigation and reduced-motion preferences.

This is a **frontend storefront template, not a real shop**. It has no checkout, payment processing, inventory backend, account creation, message collection or live commercial pricing.

## Local run setup

Clone the repository (or download its ZIP and open the extracted folder):

```sh
git clone https://github.com/fahadjavaid114/TrendUp-Ecommerce-Template.git
cd TrendUp-Ecommerce-Template
```

No dependency installation or build step is required. Open `index.html` in a modern browser, or run a local static server from the repository root:

```sh
python -m http.server 8000
```

Then open `http://localhost:8000`.

All runtime assets and page links are relative, so the template can also be served from a static-hosting subdirectory. The GitHub Pages demo serves the same static site.

## Page and file layout

| File | Purpose |
| --- | --- |
| `index.html` | Storefront and featured styles |
| `products.html` | Full catalog with search and sorting |
| `gallery.html` | Garment illustration lookbook |
| `about.html` | TrendUp concept |
| `contact.html` | Demo contact information and limitations |
| `styles.css` | Shared responsive layout and accessibility styling |
| `catalog.js` | Progressive local catalog filter and sort |
| `assets/` | Eight original vector illustrations |
| `tests/` | Offline static and catalog logic checks; optional browser test |

## Verification

Run the standard-library static checks and catalog behavior tests (Python and Node.js required for tests only):

```sh
python tests/check_site.py
node tests/check_catalog.js
```

These check all five pages, the eight SVGs and original prices, navigation targets, privacy, search, no-results handling, price sorting, alphabetical sorting and original order.

An optional browser test is included for layout and interaction testing. It requires Python Playwright and a working local Chromium executable:

```sh
python -m pip install playwright
CHROMIUM_EXECUTABLE=/usr/bin/chromium python tests/check_browser.py
```

It is designed to cover desktop, tablet and mobile layouts, local image loading, keyboard navigation, catalog search, sorting and a JavaScript-disabled fallback. Browser execution was blocked by an unavailable Chromium binary in the preparation environment; the offline checks passed.

## Asset and recovery notes

The original project was recovered from a local course archive. Private contact details were removed before the first repository commit. The supplied commercial-style photographs had no verifiable redistribution rights and are not included; every garment SVG in `assets/` was drawn specifically for the public demonstration, without copying the original photographs or using third-party logos. The catalog names and sample price values are preserved from the original project (correcting a spelling typo and consistently formatting the currency).

The modern presentation and regression fixes were made during repository preparation. The current Git history records that work, rather than claiming it is the historical course-development history.
