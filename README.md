# Studio INDPNS — static website

13 main and legal pages, 6 articles and a 404 page, in English, French and Spanish.
Plain HTML, CSS and JavaScript. No server, database or framework.

## 1. Before publishing (required)
Edit `site/assets/js/config.js`:

| Setting | Purpose |
|---|---|
| `email` | Inbox for requests (used by the form's email fallback and the contact links) |
| `whatsapp` | Digits only, with country code |
| `formEndpoint` | Optional but recommended: a form service URL (Formspree or Web3Forms-style JSON endpoint) |
| `formProvider` | Name of that service, shown in the Privacy Policy |
| `social` | Links appear in the footer only when filled in |
| `legal` | Publisher details shown on Privacy, Legal Notice and Terms |

While `email`, `whatsapp` and `formEndpoint` are all empty, **the form cannot deliver anything**:
it tells the visitor so and offers to copy the message.

Delivery order: `formEndpoint` (sent directly) → `email` (opens the visitor's mail app) → `whatsapp` (prepared message).
Everything in config.js is public. Never put a secret key in it.

If your form service is not `formspree.io` or `api.web3forms.com`, add its domain to `connect-src` in `_headers`.
Web3Forms also needs a hidden `access_key` field added to the form in `source/pages.py`.

Legal texts are a starting draft, not legal advice. Have them reviewed for your jurisdiction.

## 2. Deploy to Cloudflare Pages
**Direct upload:** Cloudflare dashboard → Workers & Pages → Create → Pages → Upload assets →
upload the `site` folder (or `studio-indpns-site.zip`) → Deploy.

**From Git:** connect the repository; framework preset *None*, build command empty, output directory `site`.

**Domain:** in the Pages project → Custom domains → add `studio.indpns.com`.

Cloudflare serves `services.html` at `/services` automatically. `_headers` and `_redirects` apply automatically.

## 3. Preview and edit
```
python3 source/serve.py          # http://127.0.0.1:8080
python3 source/build.py          # regenerate site/ after editing content
```
Open the site through the preview server, not by double-clicking the HTML files (links are root-relative).

`build.py` overwrites `site/`, including `config.js`: make lasting config changes in
`source/static/assets/js/config.js`.

| To change | Edit |
|---|---|
| Services / FAQ / articles | `source/c_services.py`, `c_faq.py`, `c_articles.py` |
| Pages, portfolio, prices | `source/pages.py` |
| Legal pages, form messages | `source/legal_pages.py` |
| Styles / scripts | `source/static/assets/` |

Each text is a tuple `(English, French, Spanish)`; `translations.js` is generated from them.

## Known limits
- French and Spanish are applied in the browser at the same URLs, so search engines mainly index the English text.
- `?lang=fr` or `?lang=es` opens a page directly in that language.
- The font is self-hosted DM Sans (SIL Open Font License).
