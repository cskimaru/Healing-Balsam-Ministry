# Healing Balsam Ministry website

*Learn · Practice · Apply. For a healthier, better life.*

A fast static website (plain HTML, CSS and a little JavaScript, with no frameworks) for Healing Balsam Ministry.

## Pages
Home · About · Ministries · Training · Events · Shop · Media · Give · Contact

## Editing
All pages are generated from **`build.py`**:

1. Open `build.py` and edit the `CONFIG` block at the top: phone, WhatsApp, email, location, M-Pesa Paybill, bank details, YouTube video IDs and the announcement bar.
2. Run `python3 build.py`. It rewrites every `.html` page, `sitemap.xml`, `robots.txt` and `404.html`.
3. Commit and push.

Anything shown on the site with a **yellow dashed highlight** is a placeholder to replace.
Images live in `assets/img/`. Use `.webp` files about 1200px wide to keep the site fast.

## Shop
Products are listed in `PRODUCTS` near the top of `build.py`. For each product you can set:
- `price`: a number in KES, or `None` to show "Price on request"
- `stock`: `False` to show "Out of stock"
- `image`: e.g. `"assets/img/products/charcoal.webp"` (square or 4:3, about 600px wide), or leave it empty to show an icon

To add a product, copy one line, give it a new `id`, edit it, then run `python3 build.py`.
Customers fill a cart, send the order to the ministry's WhatsApp, and pay via M-Pesa Till after the total is confirmed.
The site never handles payments or stores customer data.

## Hosting on Render + Cloudflare (same setup as nabec.co.ke)
`render.yaml` tells Render how to build and serve the site. On every push to `main`, Render runs `build.py` and publishes the pages, with strict security headers.

1. Sign in at render.com with GitHub, then choose **New → Blueprint** and pick this repository. Click **Apply**. The site goes live at `https://healing-balsam-ministry.onrender.com`.
2. In Render, open the site, go to **Settings → Custom Domains**, and add `healingbalsam.co.ke` and `www.healingbalsam.co.ke`.
3. In Cloudflare, add the domain, set the nameservers at your registrar to the two that Cloudflare gives you, then add the DNS records Render shows (a `CNAME` to `healing-balsam-ministry.onrender.com`).
4. In `build.py`, change `site_url` to `https://healingbalsam.co.ke/` and push. Until then it uses the free Render address.

Steps 2–4 can wait until the domain is bought. The site works on the free Render address in the meantime.

## Publishing on GitHub Pages (free, alternative)
1. Go to the repository's **Settings → Pages**.
2. Under *Build and deployment*, choose **Deploy from a branch**, select **main** and **/ (root)**, then click **Save**.
3. After a minute or two the site is live at `https://cskimaru.github.io/Healing-Balsam-Ministry/`.

If you later buy a domain, add it under Settings → Pages → Custom domain, and update `site_url` in `build.py`.
