# CMS update checklist: October 2026

What the live site (china-fulfillment.com) is still missing from this repo. I checked it against production on 3 October 2026. **November additions: section 16** (four new posts, 24 October 2026).

Everything below is on the `main` branch. Copy from the built `.html` files in the repo root, **not** from `data/content/drafts/`.

**Dev site:** https://china-fulfillment.borufashions.workers.dev/ builds automatically from `main`, so every change below is already live there. Open a page on the dev site to see exactly how it should look on china-fulfillment.com. Image files can be downloaded straight from it too, for example https://china-fulfillment.borufashions.workers.dev/images/blog/infographic-who-is-the-importer.webp

---

## How to copy a page

1. Upload the page's images to a new CMS folder, for example `/Upload/202610/`.
2. In the copied HTML, find and replace the image paths with that folder:
   - `/images/blog/` → `/Upload/202610/`
   - `images/site/` → `/Upload/202610/`

   This also fixes the `srcset` lines, so phones load the small copies.
3. Keep everything in the `<head>`: title, meta description, canonical, Open Graph tags and every `<script type="application/ld+json">` block. These blocks are what Google and the AI search tools read.
4. Keep the logo at `https://www.china-fulfillment.com/image/logo.png`, as the live posts already do.
5. Each new image comes in several sizes, for example `name.webp`, `name-600w.webp` and `name-900w.webp`. If you only upload the main file, delete the `srcset="..."` and `sizes="..."` attributes from that `<img>` tag. Otherwise the browser asks for files that do not exist.

---

## 1. Five new blog posts (all return 404 on production)

| Page (repo file = live URL) | Preview | Images to upload from `images/blog/` |
|---|---|---|
| `eu-customs-reform-importer-distance-sales-2026.html` | [dev](https://china-fulfillment.borufashions.workers.dev/eu-customs-reform-importer-distance-sales-2026) | `eu-customs-reform-importer-distance-sales-2026.webp` + `-760w` `-1140w` `-1520w`, `infographic-eu-customs-reform-timeline.webp` + `-600w` `-900w` |
| `section-301-forced-labor-tariff-china-2026.html` | [dev](https://china-fulfillment.borufashions.workers.dev/section-301-forced-labor-tariff-china-2026) | `section-301-forced-labor-tariff-china-2026.webp` + `-760w` `-1140w` `-1520w`, `infographic-section-301-duty-stack.webp` + `-600w` `-900w` |
| `best-china-3pl-companies-2026.html` | [dev](https://china-fulfillment.borufashions.workers.dev/best-china-3pl-companies-2026) | `best-china-3pl-companies-2026.webp` + `-760w` `-1140w` `-1520w`, `infographic-china-3pl-types.webp` + `-600w` `-900w` |
| `importer-of-record-china-fulfillment-2026.html` | [dev](https://china-fulfillment.borufashions.workers.dev/importer-of-record-china-fulfillment-2026) | `importer-of-record-china-fulfillment-2026.webp` + `-760w` `-1140w` `-1520w`, `infographic-who-is-the-importer.webp` + `-600w` `-900w` |
| `china-3pl-vs-freight-forwarder-vs-sourcing-agent.html` | [dev](https://china-fulfillment.borufashions.workers.dev/china-3pl-vs-freight-forwarder-vs-sourcing-agent) | `china-3pl-vs-freight-forwarder-vs-sourcing-agent.webp` + `-760w` `-1140w` `-1520w`, `infographic-who-does-what-china.webp` + `-600w` `-900w` |

That is 25 image files in total. The `-760w`, `-1140w` and similar endings sit before `.webp`, for example `best-china-3pl-companies-2026-760w.webp`.

Then:
- [ ] Add the five blog cards to the live blog page. Copy them from `blog.html` (search for each post's file name).
- [ ] Add the five URLs to the live sitemap. The entries are in `sitemap.xml`, after the Q4 peak season entry.
- [ ] After publishing, request indexing for each URL in Google Search Console.

## 2. Q4 peak season post: refreshed rates

- [ ] `q4-peak-season-fulfillment-from-china-2026.html` ([dev](https://china-fulfillment.borufashions.workers.dev/q4-peak-season-fulfillment-from-china-2026)): replace the live article body with the repo version. It has the 1 October 2026 Drewry container rates (for example LA $7,835 per 40ft) and TAC air freight data. The live page still has the old figures.
- No new images. The live page already has the hero and infographic.

## 3. About Us: new "Our Shenzhen Base" section

- [ ] `about-us.html` ([dev](https://china-fulfillment.borufashions.workers.dev/about-us)), lines 378 to 396: copy the whole "FLEET & PREMISES" section. It reuses the existing team-card styles, so no new CSS is needed.
- Images from `images/site/`:
  - `china-fulfillment-cofounder-shenzhen-warehouse-van.webp` + `-400w` `-720w`
  - `pfc-express-delivery-van-shenzhen.webp` + `-400w` `-720w`

## 4. Contact Us: premises photo

- [ ] `Contact-Us.html` ([dev](https://china-fulfillment.borufashions.workers.dev/Contact-Us)), line 423: add the photo above the address block.
- Images from `images/site/`: `pfc-express-truck-shenzhen-warehouse-entrance.webp` + `-400w` `-720w`

## 5. "220+ countries" → "200+ countries"

Production still says 220+ on these pages. Change every instance to **200+** (the repo is already correct):

- [ ] `about-us.html` (5)
- [ ] `dropshipping-fulfillment.html` (5)
- [ ] `express-international-shipping-china.html` (3)
- [ ] `express-international-shipping.html` (2)
- [ ] `news-shenzhen-vs-yiwu-3pl-warehouse.html` (2)
- [ ] `faq.html` (1, in a small stats label)
- [ ] `ddp-shipping-from-china-explained-2026.html` (1 left)
- [ ] `tiktok-shop-fulfillment-from-china-2026.html` (1 left)

Do **not** change the "220+" in `best-china-3pl-companies-2026.html`. That number is a competitor's own claim, quoted on purpose.

## 6. Homepage

Nothing to do. The live homepage already matches the repo: title, meta description, images and free-storage wording.

## 7. Clean-up: remove authoring notes from three live posts

These live pages contain an HTML comment saying "paste into page head". Visitors cannot see it, but anyone who views the page source can. Delete the comment:

- [ ] `avoid-amazon-fba-prep-rejections-china.html`
- [ ] `how-to-fulfil-kickstarter-orders-from-china.html`
- [ ] `china-3pl-vs-self-fulfilling-shopify.html`

## 8. robots.txt: unblock images, styles and scripts (do this first)

The live robots.txt blocks `/Upload/` (every image on the site), `/css/` and `/js/`. Google cannot index the images or render the pages properly.

- [ ] Replace the live file with [`robots.txt`](https://github.com/NoelM74/china-fulfillment/blob/main/robots.txt) from the repo, exactly as written. It keeps the CMS back office blocked and opens images, styles and scripts.
- [ ] Before you upload it, add `<meta name="robots" content="noindex,nofollow">` to the live `login.html` and `register.html`. The new robots.txt no longer blocks them, so the meta tag is what keeps them out of Google.
- [ ] In Search Console, open the robots.txt report and confirm Google has fetched the new version.

## 9. llms.txt: a summary of the site for AI assistants

- [ ] Upload [`llms.txt`](https://github.com/NoelM74/china-fulfillment/blob/main/llms.txt) to the site root, so it loads at `https://www.china-fulfillment.com/llms.txt` as plain text.
- [ ] Upload it **after** sections 1 and 10 are live. It links to the five new posts and the new pricing page, and those links must not 404.
- [ ] When a price, phone number or address changes, update this file too.

## 10. Pricing page: replace the old one

The live `/our-pricing.html` says pick and pack is 5 RMB per order and prices storage per shelf in RMB, which contradicts the $0.99 and $0.49 on every other page.

- [ ] Replace the live page with [`our-pricing.html`](https://china-fulfillment.borufashions.workers.dev/our-pricing.html) from the repo. Keep the same URL.
- [ ] Copy everything in the `<head>`, including all four `application/ld+json` blocks (page, price list, FAQ and breadcrumb).
- [ ] Add **Pricing** to the footer under Getting Started on every page, as the repo now does. If the main navigation has room, add it there too.
- [ ] Add the URL to the live sitemap. The entry is in `sitemap.xml`, just before the FAQ entry.

## 11. D2C Consolidation page: wrong pick and pack rate in the cost example

- [ ] On the live `china-consolidation.html`, in "What your current setup is actually costing you", the right-hand column says **Pick & pack per carton $2.75**. Our rate is $0.99. Change that line to **Pick & pack (600 cartons × $0.99) ~$594**, and change the right-hand total from **~$3,500** to **~$3,200**. The repo version is already corrected.

## 12. Quote form: two new questions and a best-fit note

The form on [`Contact-Us.html`](https://china-fulfillment.borufashions.workers.dev/Contact-Us) now asks what the enquirer ships and how big a typical shipment is, so the sales team can sort bulk leads from parcel leads.

- [ ] Add two dropdowns to the live quote form, after "What do you need help with?":
  - **What are you shipping?** Parcels: orders to individual customers / Bulk cargo: cartons or pallets to Amazon or a warehouse / Both parcels and bulk cargo / Not sure yet
  - **Typical shipment size:** Under 100 kg or under 1 CBM / 100–500 kg or 1–3 CBM / 500 kg–2 tonnes or 3–10 CBM / Over 2 tonnes or over 10 CBM / Full container (20ft or 40ft) / Parcels only, no bulk shipments
- [ ] Add two options to "What do you need help with?": **FBA Freight to Amazon (sea, air, express)** and **Rail or Truck Freight to Europe**.
- [ ] If the CMS form handler only saves its standard fields, copy the small script at the bottom of the repo's `Contact-Us.html` (it starts `/* quote form: copy the shipment answers...`). It writes the two answers into the top of the message box when the form is sent, so they reach the inbox whatever the handler saves.
- [ ] Add the **"Who we're the best fit for"** note above the form, as in the repo.
- [ ] Use `support@china-fulfillment.com` everywhere on the page, as the live page already does.

## 13. 30 days free storage: now tied to a first shipment

New rule (Noel, 8 October 2026): new customers get the first 30 days of storage free **when their first order or shipment leaves within those 30 days**. If nothing ships, the standard rate applies from the day the goods arrived.

- [ ] Offer bar on every page, including the homepage: replace the whole text with **"New customers: 30 days FREE storage when you ship in your first month"** (bold up to "storage"). It fits on two lines on phones instead of four.
- [ ] Copy the new phone rule for `.obar` from the repo's `global-nav-footer.css` (it slightly reduces the bar's text size and padding below 600px). The homepage has the same rule in its own `<style>`.
- [ ] Remove every "no conditions" claim. The repo has corrected wording on: `faq.html` (onboarding answer, in the page and the FAQ schema), `terms-of-service.html` (storage clause, now states the rule in full), `amazon-fba-consolidation.html` and `china-consolidation.html` (the "how does the free storage work" answers, in the page and schema), `ecommerce-fulfillment.html` (minimum volume answer), and `news-amazon-q4-storage-fees-how-to-reduce.html`.
- [ ] Update `our-pricing.html` and `llms.txt` from the repo; both state the rule.

## 14. Three new bulk-freight pages

| Page (repo file = live URL) | Preview |
|---|---|
| `fba-freight-from-china.html` | [dev](https://china-fulfillment.borufashions.workers.dev/fba-freight-from-china) |
| `china-europe-rail-freight.html` | [dev](https://china-fulfillment.borufashions.workers.dev/china-europe-rail-freight) |
| `china-europe-truck-freight.html` | [dev](https://china-fulfillment.borufashions.workers.dev/china-europe-truck-freight) |

- [ ] Publish all three. Keep the four `application/ld+json` blocks in each `<head>`.
- [ ] Upload the images they use from `images/site/`, each with its `-400w` and `-720w` copies: `fba-freight-pallet-loading-shenzhen-dock`, `china-europe-rail-freight-container-train`, `china-europe-road-freight-truck-loading`, `china-to-amazon-fba-container-shipping-sea-freight`, `fba-prep-carton-label-pallet-building-dispatch`.
- [ ] Add the three links to the footer (Core Services, after Freight Forwarding), the **More** menu and the mobile menu, as the repo does on every page.
- [ ] Add the three URLs to the live sitemap (entries in `sitemap.xml`, before the FAQ entry).
- [ ] **Update the market rates monthly.** Each page shows dated market rates (Drewry WCI, TAC Index). Refresh them on the first working day of each month, or ask Claude to.
- [ ] **Cara to send our own "from" rates** for each mode (air per kg, LCL per CBM, 20ft/40ft, rail, truck per pallet). Once confirmed, they go on the pages next to the market rates.

## 15. Old freight prices to confirm (Cara)

Several live pages publish our own "from" freight prices that look out of date against October 2026 market rates. Please confirm or correct each:

- [ ] **Full container from about $1,800 per 20ft to the US West Coast** (`express-international-shipping.html`, `express-international-shipping-china.html`, `china-fulfillment-cost-pricing-2026.html`). The market rate on 1 October 2026 was $7,835 per 40ft Shanghai to Los Angeles (Drewry WCI).
- [ ] **Air freight from $4.50/kg** (`express-international-shipping-china.html`, `news-shipping-times-costs-china-2026.html`, `china-fulfillment-cost-pricing-2026.html`). The September 2026 average was $7.02/kg Hong Kong to North America and $4.80/kg to Europe (TAC Index).
- [ ] **Express from $8.50/kg to the US, $9.20/kg to Europe** (same pages). Carriers raised list rates in 2026, so please check these too.
- [ ] **Sea freight from about $300 per CBM** (`express-international-shipping.html`, `news-shipping-times-costs-china-2026.html`).

## 16. Four new November blog posts (revised 24 October 2026)

For **D2C ecommerce brands and crowdfunding creators** shipping direct to consumers from China (Noel, 24 October 2026). Timed for November: Christmas cut-offs, the US parcel rules after the tariff rulings, crowdfunding campaigns pricing for 2027, and the IEEPA refunds now being paid. Copy them the same way as section 1.

| Page (repo file = live URL) | Preview | Images to upload from `images/blog/` |
|---|---|---|
| `christmas-2026-shipping-deadlines-from-china.html` | [dev](https://china-fulfillment.borufashions.workers.dev/christmas-2026-shipping-deadlines-from-china) | `christmas-2026-shipping-deadlines-from-china.webp` + `-760w` `-1140w` `-1520w`, `infographic-christmas-2026-dispatch-dates.webp` + `-600w` `-900w` |
| `shipping-d2c-orders-china-to-us-2027.html` | [dev](https://china-fulfillment.borufashions.workers.dev/shipping-d2c-orders-china-to-us-2027) | `shipping-d2c-orders-china-to-us-2027.webp` + `-760w` `-1140w` `-1520w`, `infographic-us-d2c-parcel-duty-2027.webp` + `-600w` `-900w` |
| `kickstarter-indiegogo-shipping-duties-2027.html` | [dev](https://china-fulfillment.borufashions.workers.dev/kickstarter-indiegogo-shipping-duties-2027) | `kickstarter-indiegogo-shipping-duties-2027.webp` + `-760w` `-1140w` `-1520w`, `infographic-crowdfunding-reward-shipping-2027.webp` + `-600w` `-900w` |
| `ieepa-tariff-refunds-china-sellers-2026.html` | [dev](https://china-fulfillment.borufashions.workers.dev/ieepa-tariff-refunds-china-sellers-2026) | `ieepa-tariff-refunds-china-sellers-2026.webp` + `-760w` `-1140w` `-1520w`, `infographic-ieepa-refund-who-gets-paid.webp` + `-600w` `-900w` |

That is 28 image files. The heroes are licensed Pexels stock photos and the infographics were built from HTML, so no AI images; sources are in `IMAGE-BRIEFS-tier12-november-2026.md`.

**Sign-offs from Noel: all done, 24 October 2026. The four posts are ready for production.**
- [x] **Christmas dispatch dates: confirmed by Noel, 24 October 2026.** EU except Germany Sat 5 Dec, Australia Mon 7 Dec, Germany, US and Canada Wed 9 Dec, UK Fri 11 Dec, express Tue 15 Dec. The post and its infographic carry these dates.
- [x] **Christmas post: warehouse over Christmas confirmed by Noel, 24 October 2026** ("Its china - there are no christmas holidays"). No dispatch cut-off time is published; customers confirm it with their account manager.
- [x] **IEEPA refund post: Noel's position added, 24 October 2026.** The post now says: "If you shipped DDP with us, the duty cannot be refunded. On our DDP shipments, the duty is paid within the shipping price."
- [x] **IEEPA refund post: shipment records on request confirmed by Noel, 24 October 2026** ("yes").

Then:
- [ ] Publish the four pages. Keep both `application/ld+json` blocks in each.
- [ ] Add the four blog cards to the live blog page. Copy them from `blog.html` (search for each post's file name).
- [ ] Add the four URLs to the live sitemap. The entries are at the end of `sitemap.xml`.
- [ ] Re-upload `llms.txt`. It now lists the four guides.
- [ ] After publishing, request indexing for each URL in Google Search Console.
- [ ] **Publish the Christmas post first**, ideally in the first days of November, so it has time to be found before the cut-offs.

**Not for production:** three bulk-freight posts written earlier the same day (sea freight to Amazon FBA, LCL vs FCL, China to Europe) were parked because they do not fit the D2C audience. They are no longer on the dev site; see `data/content/parked/README.md`.

## 17. Eight new posts: US market, dropshipping and comparisons (8 November 2026)

Approved by Noel, 8 November 2026, after the October traffic review: a US market page (we had UK, Canada, Australia, Germany and Japan but no US page), a China to USA shipping post, three posts for dropshippers moving to their own stock, and three honest "best of" comparisons for AI search. Copy them the same way as section 1.

| Page (repo file = live URL) | Preview | Images to upload from `images/blog/` |
|---|---|---|
| `china-to-us-fulfillment-2027.html` | [dev](https://china-fulfillment.borufashions.workers.dev/china-to-us-fulfillment-2027) | `china-to-us-fulfillment-2027.webp` + `-760w` `-1140w` `-1520w`, `infographic-china-to-us-fulfillment-2027.webp` + `-600w` `-900w` |
| `shipping-from-china-to-usa-d2c-2027.html` | [dev](https://china-fulfillment.borufashions.workers.dev/shipping-from-china-to-usa-d2c-2027) | `shipping-from-china-to-usa-d2c-2027.webp` + `-760w` `-1140w` `-1520w`, `infographic-shipping-china-to-usa-2027.webp` + `-600w` `-900w` |
| `switch-from-dropshipping-to-china-3pl.html` | [dev](https://china-fulfillment.borufashions.workers.dev/switch-from-dropshipping-to-china-3pl) | `switch-from-dropshipping-to-china-3pl.webp` + `-760w` `-1140w` `-1520w` |
| `aliexpress-cj-dropshipping-vs-own-stock-china-warehouse.html` | [dev](https://china-fulfillment.borufashions.workers.dev/aliexpress-cj-dropshipping-vs-own-stock-china-warehouse) | `aliexpress-cj-dropshipping-vs-own-stock-china-warehouse.webp` + `-760w` `-1140w` `-1520w` |
| `dropshipping-to-branded-d2c-store.html` | [dev](https://china-fulfillment.borufashions.workers.dev/dropshipping-to-branded-d2c-store) | `dropshipping-to-branded-d2c-store.webp` + `-760w` `-1140w` `-1520w` |
| `best-shopify-fulfillment-brands-sourcing-from-china-2027.html` | [dev](https://china-fulfillment.borufashions.workers.dev/best-shopify-fulfillment-brands-sourcing-from-china-2027) | `best-shopify-fulfillment-brands-sourcing-from-china-2027.webp` + `-760w` `-1140w` `-1520w` |
| `shipbob-alternatives-international-brands-2027.html` | [dev](https://china-fulfillment.borufashions.workers.dev/shipbob-alternatives-international-brands-2027) | `shipbob-alternatives-international-brands-2027.webp` + `-760w` `-1140w` `-1520w` |
| `best-crowdfunding-fulfillment-companies-2027.html` | [dev](https://china-fulfillment.borufashions.workers.dev/best-crowdfunding-fulfillment-companies-2027) | `best-crowdfunding-fulfillment-companies-2027.webp` + `-760w` `-1140w` `-1520w` |

That is 38 image files. All heroes are licensed Pexels stock photos and the two infographics were built from HTML; sources are in `IMAGE-BRIEFS-tier13-december-2026.md`.

**Please read before publishing (Noel):**
- [ ] **The comparison posts are honest about price.** As at 8 November 2026, ChinaDivision's pricing page lists pick and pack "From $0.59 / order" and NextSmartShip's lists "$0.5 first pick, $0.1 / additional pick per order", both lower than our $0.99. The posts say so, and lead instead on what we include (standard and branded packaging, a published storage rate, DDP, supplier management). Confirm you are happy with that.
- [ ] **The China to USA shipping post quotes reference rates** from our own early 2026 shipping guide (`news-shipping-times-costs-china-2026.html`): express to the US from about $8.50/kg, postal from about $3.20/kg, bulk air $4.50–7.00/kg over 100 kg, a 20ft container to Los Angeles about $2,000–2,350. They are labelled as early 2026 references, not quotes. Confirm or send current figures.

Then:
- [ ] Publish the eight pages. Keep both `application/ld+json` blocks in each.
- [ ] Add the eight blog cards to the live blog page. Copy them from `blog.html` (search for each post's file name).
- [ ] Add the eight URLs to the live sitemap. The entries are at the end of `sitemap.xml`.
- [ ] Re-upload `llms.txt`. It now lists the eight posts.
- [ ] After publishing, request indexing for each URL in Google Search Console.
- [ ] Publish `china-to-us-fulfillment-2027` first: it is the page the others link to.

## 18. Every blog post: next step, related posts and a quote form (8 November 2026)

To bring the bounce rate down (59% in October), every post built from `data/content/drafts/` now ends with:

1. **A "next step" box** matched to the topic (D2C, US, dropshipping, crowdfunding, FBA, customs or operations), with a quote button and three links.
2. **"Keep reading"**: three related posts with images.
3. **An inline quote form** part-way down every post over about 1,100 words (40 of the 56 posts).

The code is in `scripts/build_blog.py`; there is also a small CSS block (`/* blog: next step, related posts, inline quote form */`) in each post's `<head>`.

- [ ] **Check the form handler first.** The inline form posts to `/Contact-Us.html` with the same field names as the Contact Us form (`fname`, `lname`, `email`, `service`, `volume`, `markets`, `message`) plus a hidden `source` field such as `blog:china-to-us-fulfillment-2027`, so you can see which post the lead came from. Confirm the live handler accepts it and that a test submission arrives.
- [ ] Re-copy each live blog post from its repo file, or copy just the three new blocks and the CSS block into each one. Search the repo file for `class="qform"`, `class="nstep"` and `class="rel"`.
- [ ] After a month, compare the blog's bounce rate and quote requests in GA4 with October.

## 19. Image sitemap and Bing Webmaster Tools (13 November 2026)

Two new files sit beside `sitemap.xml` in the site root:

| File | What it is | Preview |
|---|---|---|
| `sitemap-images.xml` | Every content image on every page in `sitemap.xml` (231 images, 93 pages), with its alt text | [dev](https://china-fulfillment.borufashions.workers.dev/sitemap-images.xml) |
| `sitemap-index.xml` | Points to `sitemap.xml` and `sitemap-images.xml`, so you submit one URL | [dev](https://china-fulfillment.borufashions.workers.dev/sitemap-index.xml) |

`robots.txt` now lists the image sitemap too. Both files are built by `python3 scripts/build_sitemaps.py`; rerun it whenever `sitemap.xml` changes.

**Before submitting, make the sitemap match the live site.** `sitemap.xml` lists every page in this repo, including the 12 posts in sections 16 and 17 that may not be on production yet. Search engines report every listed URL that returns 404. Either publish those pages first, or delete their `<url>` entries from the uploaded copy of `sitemap.xml` and `sitemap-images.xml`, then add them back once they are live.

- [ ] Upload `sitemap.xml`, `sitemap-images.xml`, `sitemap-index.xml` and `robots.txt` to the site root. Check each opens at `https://www.china-fulfillment.com/<file name>`.
- [ ] **Bing Webmaster Tools:** open the site, then **Sitemaps → Submit sitemap**, and enter `https://www.china-fulfillment.com/sitemap-index.xml`. If the site is not added yet, use **Import from Google Search Console**, which brings the verification and sitemaps across.
- [ ] **Google Search Console:** **Sitemaps → Add a new sitemap**, enter `sitemap-index.xml`. The `sitemap.xml` already submitted can stay.
- [ ] A few days later, check both tools for errors: 404s usually mean a page in the sitemap is not on production yet.

## 20. January 2027 changes, Valentine's Day and two corrections (26 November 2026)

Two new posts and two corrections. Copy them the same way as section 1. **Publish these before 15 December** so they are indexed ahead of the January dates.

| Page (repo file = live URL) | Preview | Images to upload from `images/blog/` |
|---|---|---|
| `us-import-changes-january-2027-china-sellers.html` (new) | [dev](https://china-fulfillment.borufashions.workers.dev/us-import-changes-january-2027-china-sellers) | `us-import-changes-january-2027-china-sellers.webp` + `-760w` `-1140w` `-1520w` |
| `valentines-day-2027-shipping-deadlines-from-china.html` (new) | [dev](https://china-fulfillment.borufashions.workers.dev/valentines-day-2027-shipping-deadlines-from-china) | `valentines-day-2027-shipping-deadlines-from-china.webp` + `-760w` `-1140w` `-1520w`, `infographic-valentines-2027-dispatch-dates.webp` + `-600w` `-900w` |
| `chinese-new-year-2027-shipping-deadlines.html` (correction) | [dev](https://china-fulfillment.borufashions.workers.dev/chinese-new-year-2027-shipping-deadlines) | none |
| `christmas-2026-shipping-deadlines-from-china.html` (correction) | [dev](https://china-fulfillment.borufashions.workers.dev/christmas-2026-shipping-deadlines-from-china) | `infographic-christmas-2026-dispatch-dates.webp` + `-600w` `-900w` (re-upload, replaces the old ones) |

That is 13 image files. Heroes are licensed Pexels photos; sources are in `IMAGE-BRIEFS-tier14-december-2026.md`.

**The corrections:**
- **Chinese New Year post.** It said to keep dispatching from Shenzhen through the holiday. Our warehouse is closed from 6 to 14 February 2027 (Noel, 26 November 2026), so the post now gives the close, the last dispatch day (Friday 5 February) and what to do about it.
- **Christmas post.** The "normal delivery time" column showed express-like times for Canada (5–9 days) and Australia (4–7 days). Noel's standard times are **Canada 9–12 days and Australia 8–12 days**. The cut-off dates themselves are unchanged.

**Please check (Noel):**
- [ ] **Valentine's dispatch dates**, counted back from Friday 12 February using the slow end of each standard delivery time: EU Fri 29 January, Canada and Australia Sat 30 January, US Tue 2 February, UK Thu 4 February, express Fri 5 February. The Canada and Australia dates fall on a Saturday; confirm the warehouse dispatches that day or move them to Friday 29 January.
- [ ] **Germany delivery time.** The Christmas post lists Germany separately at 5–9 days. Is that our standard time, or an express time like the old Canada and Australia figures?

Then:
- [ ] Publish the two new pages, and re-copy the two corrected ones. Keep both `application/ld+json` blocks in each.
- [ ] Add the two blog cards to the live blog page (search `blog.html` for each file name).
- [ ] Add the two URLs to the live sitemap (end of `sitemap.xml`), re-upload `sitemap-images.xml` (rebuilt) and `llms.txt`.
- [ ] The "Keep reading" blocks on nine other posts now include the new January post. Re-copy them when you next update those pages; the change is only that block.
- [ ] Request indexing for both new URLs in Google Search Console and Bing Webmaster Tools.

## 21. Canada, Germany and Spain (26 November 2026)

Approved by Noel, 26 November 2026, to grow traffic from Canada, Germany and Spain. A new Spain market page, two shipping posts in the same format as the US one, and an update to the German packaging rules. Copy them the same way as section 1.

| Page (repo file = live URL) | Preview | Images to upload from `images/blog/` |
|---|---|---|
| `china-to-spain-fulfillment-2027.html` (new) | [dev](https://china-fulfillment.borufashions.workers.dev/china-to-spain-fulfillment-2027) | `china-to-spain-fulfillment-2027.webp` + `-760w` `-1140w` `-1520w` |
| `shipping-from-china-to-canada-2027.html` (new) | [dev](https://china-fulfillment.borufashions.workers.dev/shipping-from-china-to-canada-2027) | `shipping-from-china-to-canada-2027.webp` + `-760w` `-1140w` `-1520w` |
| `shipping-from-china-to-germany-2027.html` (new) | [dev](https://china-fulfillment.borufashions.workers.dev/shipping-from-china-to-germany-2027) | `shipping-from-china-to-germany-2027.webp` + `-760w` `-1140w` `-1520w` |
| `china-to-germany-fulfillment-2026.html` (updated) | [dev](https://china-fulfillment.borufashions.workers.dev/china-to-germany-fulfillment-2026) | none |
| `epr-ppwr-eu-packaging-compliance-2026.html` (updated) | [dev](https://china-fulfillment.borufashions.workers.dev/epr-ppwr-eu-packaging-compliance-2026) | none |

That is 12 image files. All three heroes are licensed Pexels photos; sources are in `IMAGE-BRIEFS-tier15-december-2026.md`.

**What changed on the two updated pages:**
- **China to Germany fulfilment.** New section on Germany's packaging law: LUCID registration, the new VerpackDG from 12 August 2026, and the authorised representative now required for sellers outside Germany. The paragraph on the EU handling fee now says it applies from 1 November 2026, initially €2.
- **EU packaging compliance.** Adds the authorised representative requirement and the reported 12 November 2026 deadline for existing LUCID registrations.

**Please check (Noel):**
- [ ] **Spain delivery time.** The Spain page uses our EU standard time, 6 to 14 days, for mainland Spain and the Balearic Islands. Confirm, and tell us if the Canary Islands, Ceuta and Melilla have their own times.
- [ ] **Canada express time.** The Canada post gives express as about 5 to 9 days, from our existing Canada page, beside your standard 9 to 12 days. Confirm.

Then:
- [ ] Publish the three new pages and re-copy the two updated ones. Keep both `application/ld+json` blocks in each.
- [ ] Add the three blog cards to the live blog page (search `blog.html` for each file name).
- [ ] Add the three URLs to the live sitemap (end of `sitemap.xml`), and re-upload `sitemap-images.xml` and `llms.txt`.
- [ ] The "Keep reading" blocks on six other posts now link to the new pages. Re-copy them when you next update those pages.
- [ ] Request indexing for the three new URLs in Google Search Console and Bing Webmaster Tools.

## 22. January 2027 posts and corrections (30 December 2026)

Approved by Noel, 30 December 2026: fix the outdated posts and publish four new ones. **Do the corrections first**: the live January calendar gives a truce end date that has changed. Copy them the same way as section 1.

> **WhatsApp number.** Every repo page now links to `https://wa.me/8613316877725`, the same number as the live site (changed 30 December 2026). If you copied a page before then, copy it again or change the number by hand.

| Page (repo file = live URL) | Preview | Images to upload from `images/blog/` |
|---|---|---|
| `us-import-changes-january-2027-china-sellers.html` (updated) | [dev](https://china-fulfillment.borufashions.workers.dev/us-import-changes-january-2027-china-sellers) | none |
| `section-301-forced-labor-tariff-china-2026.html` (updated) | [dev](https://china-fulfillment.borufashions.workers.dev/section-301-forced-labor-tariff-china-2026) | none |
| `china-to-uk-fulfilment-shopify.html` (updated) | [dev](https://china-fulfillment.borufashions.workers.dev/china-to-uk-fulfilment-shopify) | none |
| `importer-of-record-china-fulfillment-2026.html` (updated) | [dev](https://china-fulfillment.borufashions.workers.dev/importer-of-record-china-fulfillment-2026) | none |
| `china-to-australia-fulfillment-2026.html` (updated) | [dev](https://china-fulfillment.borufashions.workers.dev/china-to-australia-fulfillment-2026) | none |
| `kickstarter-indiegogo-shipping-duties-2027.html` (updated) | [dev](https://china-fulfillment.borufashions.workers.dev/kickstarter-indiegogo-shipping-duties-2027) | none |
| `china-tariff-rate-2027.html` (new) | [dev](https://china-fulfillment.borufashions.workers.dev/china-tariff-rate-2027) | `china-tariff-rate-2027.webp` + `-760w` `-1140w` `-1520w`, `infographic-china-tariff-rate-2027.webp` + `-600w` `-900w` |
| `shipping-from-china-to-uk-2027.html` (new) | [dev](https://china-fulfillment.borufashions.workers.dev/shipping-from-china-to-uk-2027) | `shipping-from-china-to-uk-2027.webp` + `-760w` `-1140w` `-1520w` |
| `shipping-from-china-to-australia-2027.html` (new) | [dev](https://china-fulfillment.borufashions.workers.dev/shipping-from-china-to-australia-2027) | `shipping-from-china-to-australia-2027.webp` + `-760w` `-1140w` `-1520w` |
| `kickstarter-pledge-manager-vs-backerkit.html` (new) | [dev](https://china-fulfillment.borufashions.workers.dev/kickstarter-pledge-manager-vs-backerkit) | `kickstarter-pledge-manager-vs-backerkit.webp` + `-760w` `-1140w` `-1520w`, `infographic-pledge-manager-fees-2027.webp` + `-600w` `-900w` |

That is 22 image files. Sources are in `IMAGE-BRIEFS-tier16-january-2027.md`. The UK and Australia posts also use two infographics that are already live.

**What changed on the updated pages:**
- **January import changes.** The US-China truce now runs to 10 July 2027, not 10 January. CBP warns first and rejects entries under the foreign importer rule from 6 May 2027. Adds the 9 January exclusion expiry and the proposed duty.
- **12.5% tariff post.** Adds the 3 December proposal of up to 20% and the court status as at mid-December.
- **UK fulfilment and importer of record.** The £135 duty relief ends by October 2028, not March 2029.
- **Australia fulfilment and Kickstarter shipping.** One new link each.

Then:
- [ ] Re-copy the six updated pages, then publish the four new ones. Keep every `application/ld+json` block (the new posts have three) in each.
- [ ] Add the four blog cards to the live blog page (search `blog.html` for each file name).
- [ ] Add the four URLs to the live sitemap, re-upload `sitemap-images.xml` and `llms.txt`.
- [ ] Refresh the Alibaba Cloud CDN for every changed URL and for `/sitemap.xml`.
- [ ] "Keep reading" blocks changed on three more posts (`eu-de-minimis-2026-customs-duty-guide`, `shipping-batteries-electronics-from-china-2026`, `tariff-engineering-legal-line-2026`). Re-copy when you next update them.
- [ ] Request indexing for the four new URLs in Google Search Console and Bing Webmaster Tools.
- [ ] New links to these posts were added in seven older posts: `us-de-minimis-ended-2026-china-sellers-guide`, `shipping-d2c-orders-china-to-us-2027`, `china-to-us-fulfillment-2027`, `valentines-day-2027-shipping-deadlines-from-china`, `chinese-new-year-2027-shipping-deadlines`, `how-to-fulfil-kickstarter-orders-from-china`, `best-crowdfunding-fulfillment-companies-2027`. Re-copy them.
- [ ] In Search Console, check that the site is included in Google's Search generative AI features.
- [ ] **After 9 January:** check whether the US extended the 178 exclusions, and update the tariff and January posts.

---

## Quick check after publishing

- Open each new URL on a phone. The hero and infographic should load, and nothing should run off the side of the screen.
- Paste one new URL into https://search.google.com/test/rich-results. It should find the Article data, and Breadcrumbs where the page has them. Google stopped showing FAQ results on 7 May 2026, so FAQ data no longer appears in this test. Keep it: the questions still help readers and other AI tools.

Image briefs and style guide, for reference: `IMAGE-BRIEFS-tier10.md`, `IMAGE-BRIEFS-tier12-november-2026.md`, `IMAGE-BRIEFS-tier13-december-2026.md`, `IMAGE-STYLE-GUIDE.md`.
