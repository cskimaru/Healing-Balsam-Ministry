# Healing Balsam Ministry website

*Learn · Practice · Apply. For a healthier, better life.*

A fast static website (plain HTML, CSS and a little JavaScript, with no frameworks) for Healing Balsam Ministry, led by Kennedy Onyango.

## Pages
Home · About · Ministries · Training · Outreach & Events · Media · Give · Contact

## Editing
All pages are generated from **`build.py`**:

1. Open `build.py` and edit the `CONFIG` block at the top: phone, WhatsApp, email, location, M-Pesa Paybill, bank details, YouTube video IDs and the announcement bar.
2. Run `python3 build.py`. It rewrites every `.html` page, `sitemap.xml`, `robots.txt` and `404.html`.
3. Commit and push.

Anything shown on the site with a **yellow dashed highlight** is a placeholder to replace.
Images live in `assets/img/`. Use `.webp` files about 1200px wide to keep the site fast.

## Publishing on GitHub Pages (free)
1. Go to the repository's **Settings → Pages**.
2. Under *Build and deployment*, choose **Deploy from a branch**, select **main** and **/ (root)**, then click **Save**.
3. After a minute or two the site is live at `https://cskimaru.github.io/Healing-Balsam-Ministry/`.

If you later buy a domain, add it under Settings → Pages → Custom domain, and update `site_url` in `build.py`.
