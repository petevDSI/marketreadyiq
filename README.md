# MarketReadyIQ.com website

Static pages plus one small form function. Built for Vercel; deploy this whole folder as one project.

## What is in this folder
| File | What it is |
| --- | --- |
| `index.html` | Language chooser (built by `tools/seo.py`). It highlights the visitor's browser language but never redirects a first-time visitor or a search crawler; visitors who chose a language here before go straight to it |
| `zh-cn/index.html` | Chinese homepage (red accents) |
| `en/index.html` | English homepage |
| `vi/`, `zh-tw/`, `es-mx/`, `en-in/`, `tr/`, `th/` | Market homepages for Vietnam, Taiwan, Mexico, India (English), Türkiye and Thailand. Homepage only: their menu links open the English subpages |
| `favicon.svg` | Browser tab icon |
| `sitemap.xml`, `robots.txt` | `sitemap.xml` is rebuilt by `tools/seo.py` from every page's hreflang links (the build stops if any link is one-way or broken). `robots.txt` lets all search engines and AI search crawlers (OAI-SearchBot, PerplexityBot) read every page |
| `samples/*.pdf`, `<language>/samples/` | Sample deliverable PDFs (invented products) and the page that lists them, built from `tools/samples.html`; market translations in `tools/i18n/pages/<language>.json`. The PDF generators live in the project files folder `marketreadyiq-samples/source/` |
| `<language>/terms/`, `/privacy/`, `/cookies/` | Legal pages for each language (built by `tools/legal.py`; each Privacy Policy has its country's section, the English one has all) |
| `api/inquiry.js` | Form handler: saves to Supabase, emails you via Resend |
| `vercel.json`, `package.json` | Vercel settings |

## Before going live
1. Never show a "native review pending" note or preview banner anywhere on the site (Pete, 2026-12-07).
2. **Connect the form (Vercel + Supabase + Resend).** The form posts to `api/inquiry.js` on your own domain, which saves each request in Supabase and emails you through Resend. Setup: the Supabase table is already created (see `../supabase/inquiries.sql`); marketreadyiq.com is verified in Resend (2026-12-07) and alerts send from leads@marketreadyiq.com. The Vercel project has `SUPABASE_URL`, `SUPABASE_KEY`, `RESEND_API_KEY`, `NOTIFY_TO` and `NOTIFY_FROM` set as environment variables. The site is live at https://marketreadyiq.com (DNS at Namecheap).
3. **Add real QR codes** for your verified business WeChat and WhatsApp in the "Contact us directly" box.
4. **Legal pages:** Terms of Service, Privacy Policy and Cookie Notice exist in every language at `/<language>/terms/`, `/privacy/` and `/cookies/`, linked in every footer. Have a lawyer review them. Business details (operator, address, privacy email, governing state) are in `tools/legal/site.py`; the text is in `tools/legal/<language>.py` and `tools/legal.py` builds the pages. The audit form requires a consent tick (privacy and transfer to the US), which the form handler checks and records in the alert email.
5. **Test from mainland China**: ask 2 to 3 contacts to open the site and submit the form on their phones.

## Fonts
The site uses only fonts already on the visitor's device (PingFang or Microsoft YaHei for Chinese). Nothing loads from Google, which is blocked in mainland China.

## Editing the pages
Both language pages are generated from one template. Edit `tools/src.html`, then run `python3 tools/build.py tools/src.html .` from the repo root to regenerate `zh-cn/` and `en/`. The same command rebuilds the six market homepages from the English page using the translations in `tools/i18n/<language>.py`. When you change English text on the homepage, the build stops and lists the strings that each language file still needs.

Exchange rates are fixed in the pages, dated 2026-12-07 (tradingeconomics.com). Refresh them every few months: the RMB rate is `RATE` near the top of the script in `tools/src.html`, and each market's rate is `LOCAL` at the end of `tools/i18n/<language>.py` (rate plus the dated note shown under the calculator's currency switch). Invoices stay in USD.
