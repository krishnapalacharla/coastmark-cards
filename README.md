# Coastmark contact card and rate card

Two separate pages in one GitHub repository and one Cloudflare Pages project.

| Page | Permanent route | QR destination after deployment |
| --- | --- | --- |
| Contact card | `/contact/` | Your production Pages domain + `/contact/` |
| Rate card | `/rates/` | Your production Pages domain + `/rates/` |

The site root opens the contact page. The contact page keeps its focus on contact details; the rate card remains available at its separate route. You can update the pages without changing the printed QR codes as long as the production domain and these routes stay the same.

Production contact page: https://coastmark-cards.pages.dev/contact/

Production rate card: https://coastmark-cards.pages.dev/rates/

The `print` folder contains separate, scan-verified SVG QR codes for these exact permanent URLs. Each QR has a four-module white quiet zone and black vector modules. Keep the full square when placing it in artwork. The codes remain valid when page content or pricing changes at the same URLs.

## Included

- Correct vector icon-and-wordmark logo extracted from page 2 of Coastmark-Updated-Logo.pdf.
- Supplied Trajan Pro and DM Sans web fonts, hosted locally.
- Contact card: business website, two phone numbers, WhatsApp, email, exact business listing on Google Maps, copy-address button, Instagram `@coastmark.in`, save-contact vCard and share-link dialog.
- Approved rate-card design: all 398 price/specification records, 3,000-unit MOQ, filters, comparison tables and quotation selections.
- Cream, sand and terracotta palette shared between the pages.

## GitHub and Cloudflare Pages

1. Create a GitHub repository for this project. A suggested name is `coastmark-cards`; the name is not reserved or required.
2. Upload the contents of this project folder to the repository root. Include the `public` folder. Do not upload the outer ZIP as a repository file.
3. In Cloudflare, create a **Pages** project and connect that repository through the Git integration.
4. Select these settings:

| Setting | Value |
| --- | --- |
| Production branch | `main` |
| Framework preset | None |
| Build command | Leave blank |
| Build output directory | `public` |
| Root directory | Repository root |

The ready-to-serve files are already in `public`; no npm install or build step is required. Cloudflare deploys changes pushed to the connected branch. If you want GitHub-based updates, create a Git-integrated Pages project from the start.

Official references:
- https://developers.cloudflare.com/pages/configuration/build-configuration/
- https://developers.cloudflare.com/pages/configuration/git-integration/

The project is now published on Cloudflare Pages at coastmark-cards.pages.dev. Keep the same project domain and routes when deploying updates.

## Preview locally

On Windows, double-click `Start_Preview.bat` after installing Python.

Or run from this project folder:

```sh
python -m http.server 8769 --directory public --bind 127.0.0.1
```

Open:
- http://127.0.0.1:8769/contact/
- http://127.0.0.1:8769/rates/

## Edit the site

The checked-in `public` folder is the deployment output. It can be edited directly for small changes without running a build.

For source-based updates:

- Contact copy and markup: `src/contact.html`
- Contact styling: `src/contact.css`
- Contact interactions: `src/contact.js`
- Rate-card markup, styling and interactions: `src/rates.html`
- Prices: `data/coastmark-rates.json`
- Shared vector logo assets and fonts: `public/assets/`

Run `python build.py` to rebuild both public pages. This uses only the Python standard library. It also creates a standalone contact-card HTML in the ignored `exports` folder for offline design review.

If changing prices without running the builder, edit `public/rates/coastmark-rates.json` directly and update `data/coastmark-rates.json` to match. Use JSON numbers for prices and `null` for rates not supplied. The hosted rate card fetches this file without caching on each load.

The catalogue is static. An authenticated pricing administration backend has not been connected. Current prices remain as supplied and taxes, dimension units and delivery must be confirmed before ordering.

## Contact information

- Business: Coastmark Packaging, a brand of Chandana Enterprises.
- Founder: Roja Pachigolla.
- Main phone / WhatsApp: +91 96030 24242.
- Additional contact: +91 88970 57155.
- Email: roja@coastmark.in.
- Website: https://www.coastmark.in/.
- Instagram: https://www.instagram.com/coastmark.in/.
- Address: Plot No. 13, APIIC MSME Park, Gurrampalem, Visakhapatnam, Andhra Pradesh 531173, India.
- Owner-supplied Google location share link: https://share.google/UruRHiLxT8yyGRaLc.
- Direct listing link used by the contact card: https://www.google.com/maps/place/Coastmark+Packaging/data=!4m2!3m1!1s0x0:0xfc0cf8f91bdbd171.

The vCard is available at `/contact/coastmark.vcf`. Mobile devices handle contact downloads according to their browser and contacts app. The share dialog copies the current production page URL automatically after deployment.


## Contact page layout

The contact page uses a centred composition with two equal website and Instagram links, followed by four equal contact cells for the two phone numbers, WhatsApp and email. The location panel groups the circular emblem closely with the address and provides equal-width Google Maps and copy-address actions. Supplied Trajan Pro, DM Sans and vector artwork remain in use. The rate-card promotion is absent from the contact page; both permanent QR destinations are unchanged.

The layout was reviewed in browser frames at 320, 375 and 450 px widths. Contact cells remain equal in size, brand assets load and there is no horizontal overflow. Share-dialog opening and closing were checked. These are simulated viewport checks, not physical-device tests.


## Customer price data and ordering

Both rate JSON files contain customer selling prices. Keep vendor costs separately in the private vendor-cost source; do not apply margins again to this generated selling-price list. Regenerate selling prices from vendor costs when purchase prices change, then run `python build.py`. The builder synchronises the embedded initial rates with the JSON data so loading and fallback states show the same customer prices. Unpriced specifications stay on enquiry.

Within each active category/GSM/finish/search selection, sizes are ordered by their lowest available visible unit price. Cards list finishes from low to high; comparison columns use each finish's starting price while retaining consistent column labels. Unpriced options sort last, and GSM choices run from low to high. Quotes use the same selling-price data.
