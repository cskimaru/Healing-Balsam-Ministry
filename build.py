#!/usr/bin/env python3
"""Builds the Healing Balsam Ministry site.
Edit CONFIG below (contacts, payment details, YouTube video IDs), then run:  python3 build.py
Anything shown on the site with a yellow dashed highlight is a placeholder to replace."""

CONFIG = {
  "name": "Healing Balsam Ministry",
    "phone": "+254 718 690204",
  "whatsapp": "254718690204",            # digits only, used for WhatsApp links and all forms
  "email": "",                           # optional: add an email address to show it on the site
  "location": "Kenya",                   # e.g. "Iten, Elgeyo Marakwet, Kenya"
  "site_url": "https://healing-balsam-ministry.onrender.com/",  # change to "https://healingbalsam.co.ke/" once the domain is bought and connected
  # Announcement bar shown at the top of every page. Set to "" to hide it.
  "announcement": "",   # e.g. '<b>Medical Missionary Studies</b> · 1–7 March 2027 · Iten · <a href="events.html">Details →</a>'
  "youtube": "https://www.youtube.com/@kennedyonyango1593",
  "facebook": "",                        # full URL, or leave blank to hide
  "till": "8266026",                     # M-Pesa Buy Goods till number
  # Paste real YouTube video IDs (the part after watch?v=) to embed them on the Media page.
  "videos": [
    # ("dQw4w9WgXcQ", "Video title"),
  ],
}

# ---------------- SHOP PRODUCTS ----------------
# Edit this list to change the shop. Fields:
#   id: short unique code · name · cat (must be one of SHOP_CATS) · desc
#   price: number in KES, or None to show "Price on request"
#   unit: e.g. "250 g jar" · image: "assets/img/products/xyz.webp" or "" to show an icon
#   icon: leaf, drop, book, bowl, heart, steth (used when there is no image)
#   stock: True, or False to show "Out of stock"
SHOP_CATS = ['Herbs & Spices', 'Oils & Butters', 'Clays & Charcoal', 'Healthy Foods', 'Extracts & Gels', 'Hydrotherapy & Care', 'Books & Literature']
PRODUCTS = [
  # --- Herbs & Spices ---
  dict(id='hyssop', name='Hyssop (dried)', cat='Herbs & Spices', unit='50 g', price=None, icon='leaf', image="", stock=True,
       desc='Dried hyssop leaves for herbal tea.'),
  dict(id='oregano', name='Oregano (dried)', cat='Herbs & Spices', unit='50 g', price=None, icon='leaf', image="", stock=True,
       desc='Aromatic dried oregano for cooking and teas.'),
  dict(id='turmeric', name='Turmeric Powder', cat='Herbs & Spices', unit='250 g', price=None, icon='leaf', image="", stock=True,
       desc='Ground turmeric root for cooking and golden milk.'),
  dict(id='ginger', name='Ginger Powder', cat='Herbs & Spices', unit='250 g', price=None, icon='leaf', image="", stock=True,
       desc='Ground ginger root for teas and recipes.'),
  dict(id='cinnamon', name='Cinnamon Sticks', cat='Herbs & Spices', unit='100 g', price=None, icon='leaf', image="", stock=True,
       desc='Whole cinnamon bark for teas and baking.'),
  dict(id='moringa', name='Moringa Leaf Powder', cat='Herbs & Spices', unit='200 g', price=None, icon='leaf', image="", stock=True,
       desc='Nutrient-rich dried moringa leaves.'),
  dict(id='ginseng', name='Ginseng', cat='Herbs & Spices', unit='50 g', price=None, icon='leaf', image="", stock=True,
       desc='Dried ginseng root.'),
  dict(id='herbal-tea', name='Herbal Tea Blend', cat='Herbs & Spices', unit='100 g', price=None, icon='drop', image="", stock=True,
       desc='A caffeine-free blend of local herbs.'),
  # --- Oils & Butters ---
  dict(id='shea-butter', name='Shea Butter (raw)', cat='Oils & Butters', unit='250 g', price=None, icon='heart', image="", stock=True,
       desc='Unrefined shea butter for skin and hair.'),
  dict(id='cocoa-butter', name='Cocoa Butter', cat='Oils & Butters', unit='250 g', price=None, icon='heart', image="", stock=True,
       desc='Natural cocoa butter for skin care and home-made balms.'),
  dict(id='coconut-oil', name='Virgin Coconut Oil', cat='Oils & Butters', unit='500 ml', price=None, icon='heart', image="", stock=True,
       desc='Cold-pressed coconut oil for cooking and skin care.'),
  dict(id='castor-oil', name='Castor Oil', cat='Oils & Butters', unit='250 ml', price=None, icon='heart', image="", stock=True,
       desc='Cold-pressed castor oil for packs and hair care.'),
  dict(id='massage-oil', name='Massage Oil', cat='Oils & Butters', unit='100 ml', price=None, icon='heart', image="", stock=True,
       desc='Plant-based oil for therapeutic massage.'),
  # --- Clays & Charcoal ---
  dict(id='charcoal', name='Activated Charcoal Powder', cat='Clays & Charcoal', unit='250 g', price=None, icon='drop', image="", stock=True,
       desc='Food-grade activated charcoal for poultices and home remedies.'),
  dict(id='charcoal-caps', name='Charcoal Capsules', cat='Clays & Charcoal', unit='60 capsules', price=None, icon='drop', image="", stock=True,
       desc='Activated charcoal in convenient capsules.'),
  dict(id='bentonite', name='Bentonite Clay', cat='Clays & Charcoal', unit='500 g', price=None, icon='drop', image="", stock=True,
       desc='Natural clay for packs and poultices.'),
  # --- Healthy Foods ---
  dict(id='oats', name='Oat Flakes', cat='Healthy Foods', unit='1 kg', price=None, icon='bowl', image="", stock=True,
       desc='Whole oat flakes for porridge and baking.'),
  dict(id='peanut-butter', name='Peanut Butter (no additives)', cat='Healthy Foods', unit='400 g', price=None, icon='bowl', image="", stock=True,
       desc='Pure ground peanuts. No sugar, no added oil.'),
  dict(id='coconut-flakes', name='Coconut Flakes', cat='Healthy Foods', unit='250 g', price=None, icon='bowl', image="", stock=True,
       desc='Dried coconut for baking, granola and toppings.'),
  dict(id='flax', name='Ground Flaxseed', cat='Healthy Foods', unit='500 g', price=None, icon='bowl', image="", stock=True,
       desc='For healthy baking, porridge and plant-based recipes.'),
  dict(id='dried-fruit', name='Dried Fruit Mix', cat='Healthy Foods', unit='250 g', price=None, icon='bowl', image="", stock=True,
       desc='Naturally sweet dried fruit with no added sugar.'),
  dict(id='honey', name='Pure Honey', cat='Healthy Foods', unit='500 g', price=None, icon='bowl', image="", stock=True,
       desc='Natural raw honey.'),
  dict(id='jaggery', name='Jaggery (natural cane sugar)', cat='Healthy Foods', unit='500 g', price=None, icon='bowl', image="", stock=True,
       desc='Unrefined cane sugar, a better choice than white sugar.'),
  dict(id='sea-salt', name='Celtic Sea Salt', cat='Healthy Foods', unit='500 g', price=None, icon='bowl', image="", stock=True,
       desc='Unrefined mineral-rich sea salt.'),
  # --- Extracts & Gels ---
  dict(id='aloe-gel', name='Aloe Vera Gel', cat='Extracts & Gels', unit='250 ml', price=None, icon='drop', image="", stock=True,
       desc='Soothing aloe gel for the skin.'),
  dict(id='cucumber-extract', name='Cucumber Extract', cat='Extracts & Gels', unit='100 ml', price=None, icon='drop', image="", stock=True,
       desc='Cooling natural extract for skin care.'),
  # --- Hydrotherapy & Care ---
  dict(id='fomentation', name='Fomentation Cloths (set of 2)', cat='Hydrotherapy & Care', unit='set', price=None, icon='drop', image="", stock=True,
       desc='Wool-blend cloths for hot fomentation treatments.'),
  dict(id='hwb', name='Hot Water Bottle', cat='Hydrotherapy & Care', unit='each', price=None, icon='drop', image="", stock=True,
       desc='For warm compresses and comfort treatments.'),
  dict(id='bp', name='Digital Blood Pressure Monitor', cat='Hydrotherapy & Care', unit='each', price=None, icon='steth', image="", stock=True,
       desc='Check your blood pressure at home.'),
  # --- Books & Literature ---
  dict(id='moh', name='The Ministry of Healing (book)', cat='Books & Literature', unit='paperback', price=None, icon='book', image="", stock=True,
       desc="The classic guide to health, healing and Christ's method of ministry."),
  dict(id='cod', name='Counsels on Diet and Foods (book)', cat='Books & Literature', unit='paperback', price=None, icon='book', image="", stock=True,
       desc='Bible-based counsel on healthful eating.'),
  dict(id='remedy-guide', name='Home Remedies Handbook', cat='Books & Literature', unit='booklet', price=None, icon='book', image="", stock=True,
       desc='Step-by-step guide to simple natural treatments at home.'),
]

import hashlib, glob as _g
VER = hashlib.md5(b"".join(open(f,"rb").read() for f in sorted(_g.glob("assets/*.*")+_g.glob("assets/img/*.*")))).hexdigest()[:8]
def tel(): return CONFIG["phone"].replace(" ","")
def email_li(): return f'<li><a href="mailto:{CONFIG["email"]}">{CONFIG["email"]}</a></li>' if CONFIG["email"] else ""
def ph(key):
    v = CONFIG[key]
    return f'<span class="ph">{v}</span>' if "X" in v else v

ICONS = {
 "leaf":'<path d="M5 19c0-8 6-14 15-14 0 9-6 15-14 15M5 19l7-7"/>',
 "steth":'<path d="M6 3v6a4 4 0 008 0V3M10 13v3a5 5 0 0010 0v-2"/><circle cx="20" cy="12" r="2"/>',
 "drop":'<path d="M12 3s6 7 6 11a6 6 0 01-12 0c0-4 6-11 6-11z"/>',
 "book":'<path d="M4 5a2 2 0 012-2h13v16H6a2 2 0 00-2 2zM4 5v16"/>',
 "bowl":'<path d="M3 11h18a9 9 0 01-18 0zM8 7c0-2 2-2 2-4M13 7c0-2 2-2 2-4"/>',
 "home":'<path d="M3 11l9-7 9 7M5 10v10h14V10M10 20v-6h4v6"/>',
 "users":'<circle cx="9" cy="8" r="3"/><path d="M3 20c0-3 3-5 6-5s6 2 6 5M16 5a3 3 0 010 6M18 15c2 1 3 3 3 5"/>',
 "heart":'<path d="M12 20s-8-5-8-11a4 4 0 018-1 4 4 0 018 1c0 6-8 11-8 11z"/>',
 "cap":'<path d="M2 9l10-5 10 5-10 5zM6 11v5c3 2 9 2 12 0v-5"/>',
 "mic":'<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0014 0M12 18v3"/>',
 "pin":'<path d="M12 21s7-6 7-12a7 7 0 00-14 0c0 6 7 12 7 12z"/><circle cx="12" cy="9" r="2.5"/>',
 "pray":'<path d="M12 3v8M9 21l3-10 3 10M6 14l3-3M18 14l-3-3"/>',
}
def icon(n): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[n]}</svg>'
def img(src, alt, w, h, cls="poster", srcset=None, sizes=None, eager=False):
    ss = f' srcset="{srcset}" sizes="{sizes}"' if srcset else ""
    return f'<div class="{cls} reveal"><img src="{src}"{ss} width="{w}" height="{h}" alt="{alt}" {"fetchpriority=high" if eager else "loading=lazy"} decoding="async"></div>'
MED = dict(src="assets/img/medical-missionary-studies.webp?v="+VER, srcset="assets/img/medical-missionary-studies-768.webp?v="+VER+" 768w, assets/img/medical-missionary-studies.webp?v="+VER+" 1200w", w=1200, h=800,
           alt="Poster: Healing Balsam Ministry Medical Missionary Studies, 29 Nov to 5 Dec 2026, Kibirech Location, Elgeyo Marakwet County")
PRO = dict(src="assets/img/prophecy-studies.webp?v="+VER, srcset="assets/img/prophecy-studies-480.webp?v="+VER+" 480w, assets/img/prophecy-studies.webp?v="+VER+" 764w", w=764, h=1024,
           alt="Poster: Healing Balsam Ministry Prophecy Studies, 29 Nov to 5 Dec 2026, Kibirech Location, Elgeyo Marakwet County")
EVENT_DATES = 'data-start="2026-11-29" data-end="2026-12-05"'
def photo(caption): return f'<div class="photo reveal"><div>{icon("leaf")}<span>Photo: {caption}</span></div></div>'

LOGO = f'<img src="assets/img/logo-soft.webp?v={VER}" width="48" height="48" alt="Healing Balsam Ministry logo">'

NAV = [("index.html","Home"),("about.html","About"),("ministries.html","Ministries"),("training.html","Training"),
       ("events.html","Events"),("shop.html","Shop"),("media.html","Media"),("contact.html","Contact")]

def page(fname, title, desc, body):
    links = "".join(f'<li><a href="{h}"{" class=active" if h==fname else ""}>{t}</a></li>' for h,t in NAV)
    fb = f'<a href="{CONFIG["facebook"]}" aria-label="Facebook"><svg viewBox="0 0 24 24"><path d="M14 8h3V4h-3a4 4 0 00-4 4v2H7v4h3v8h4v-8h3l1-4h-4V8z"/></svg></a>' if CONFIG["facebook"] else ""
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | {CONFIG["name"]}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#3f5e48">
<link rel="canonical" href="{CONFIG["site_url"]}{"" if fname=="index.html" else fname}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{CONFIG["name"]}">
<meta property="og:title" content="{title} | {CONFIG["name"]}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="{CONFIG["site_url"]}assets/img/og-image.jpg?v={VER}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="assets/img/favicon.png?v={VER}"><link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png?v={VER}">
<link rel="manifest" href="manifest.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Jost:wght@300;400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css?v={VER}">
<script src="assets/site.js?v={VER}" defer></script>
</head>
<body>
{f'<div class="band"><div class="container"><span>{CONFIG["announcement"]}</span></div></div>' if CONFIG["announcement"] else ""}
<div class="topbar"><div class="container">
  <span>Medical missionary work · Health evangelism · {CONFIG["location"]}</span>
  <span class="hide-sm"><a href="tel:{CONFIG["phone"].replace(" ","")}">{CONFIG["phone"]}</a> &nbsp;·&nbsp; M-Pesa Till <b>{CONFIG["till"]}</b></span>
</div></div>
<header class="site"><div class="container nav">
  <a class="brand" href="index.html">{LOGO}<span><b>Healing Balsam</b><small>Ministry<span class="hide-sm"> · Learn · Practice · Apply</span></small></span></a>
  <button class="burger" aria-label="Open menu" aria-expanded="false"><span></span><span></span><span></span></button>
  <ul class="menu">{links}<li><a class="btn gold" href="give.html" style="padding:10px 20px">Give</a></li></ul>
</div></header>
<main>
{body}
</main>
<footer><div class="container">
  <div class="fgrid">
    <div class="footer-brand"><a class="brand" href="index.html">{LOGO}<span><b>Healing Balsam</b><small>Ministry<span class="hide-sm"> · Learn · Practice · Apply</span></small></span></a>
      <p style="margin-top:16px">For a healthier, better life. Taking the healing ministry of Christ to the people: caring for the body, renewing the mind and pointing every heart to the Great Physician.</p>
      <div class="social"><a href="{CONFIG["youtube"]}" aria-label="YouTube"><svg viewBox="0 0 24 24"><path d="M23 7.2a3 3 0 00-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 001 7.2 31 31 0 00.5 12a31 31 0 00.5 4.8 3 3 0 002.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 002.1-2.1 31 31 0 00.5-4.8 31 31 0 00-.5-4.8zM9.8 15.1V8.9l5.4 3.1z"/></svg></a>
      <a href="https://wa.me/{CONFIG["whatsapp"]}" aria-label="WhatsApp"><svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 00-8.6 15.1L2 22l5-1.3A10 10 0 1012 2zm5.3 14.2c-.2.6-1.3 1.2-1.8 1.2s-1 .3-3.5-.7a12 12 0 01-4.7-4.2 5.3 5.3 0 01-1.1-2.8 3 3 0 011-2.3 1 1 0 01.7-.3h.5c.2 0 .4 0 .6.5l.9 2.1a.6.6 0 010 .5l-.4.6-.4.5c-.1.1-.3.3-.1.6a8.5 8.5 0 001.6 2 7.7 7.7 0 002.3 1.4c.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l2 1c.3.1.5.2.5.3a2.4 2.4 0 01-.2 1.4z"/></svg></a>{fb}</div>
    </div>
    <div><h4>Explore</h4><ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAV[1:])}</ul></div>
    <div><h4>Get involved</h4><ul><li><a href="contact.html#volunteer">Volunteer</a></li><li><a href="training.html">Train as a missionary</a></li><li><a href="contact.html#invite">Invite us</a></li><li><a href="give.html">Support the work</a></li><li><a href="contact.html#prayer">Prayer request</a></li></ul></div>
    <div><h4>Contact</h4><ul><li>{CONFIG["location"]}</li><li><a href="tel:{CONFIG["phone"].replace(" ","")}">{CONFIG["phone"]}</a></li>{email_li()}<li><a href="https://wa.me/{CONFIG["whatsapp"]}">Chat on WhatsApp</a></li><li>M-Pesa Till: <b style="color:#fff">{CONFIG["till"]}</b></li></ul></div>
  </div>
  <div class="fbottom"><span>© <span id="yr">2026</span> {CONFIG["name"]}. All rights reserved.</span><span>Learn · Practice · Apply. Healthy People, A Healthier Community.</span></div>
</div></footer>
</body></html>'''

def hero(title, sub, crumb):
    return f'''<section class="hero page-hero"><div class="container">
<div class="crumb"><a href="index.html">Home</a> / {crumb}</div>
<h1>{title}</h1><p class="lead">{sub}</p></div></section>'''

def cta(h="Bring health and hope to your community", p="Invite Healing Balsam Ministry to hold a health expo, medical camp or health evangelism series at your church or village.", btn=("contact.html#invite","Invite us")):
    return f'''<section><div class="container"><div class="cta reveal"><div><h2>{h}</h2><p class="lead" style="margin:0">{p}</p></div>
<div class="btn-row"><a class="btn" href="{btn[0]}">{btn[1]}</a><a class="btn outline" href="give.html">Support the work</a></div></div></div></section>'''

MINISTRIES = [
 ("steth","Free Medical Camps","Free screening for blood pressure, blood sugar, BMI and general health, followed by counsel and referrals, in villages and under-served communities."),
 ("drop","Hydrotherapy & Natural Remedies","We teach and practice simple, God-given treatments: hot and cold water therapy, fomentations, charcoal, herbal remedies and massage."),
 ("bowl","Healthy Cooking Classes","Hands-on plant-based cooking demonstrations that use affordable local foods to prevent and reverse lifestyle diseases."),
 ("book","Health Evangelism Seminars","Combined health and Bible series in churches, schools and public halls, presenting the gospel together with practical health principles."),
 ("home","Home Visits & Care","Missionaries visit the sick and elderly at home, offering treatments, prayer, Bible study and practical support to families."),
 ("cap","Medical Missionary Training","Practical training that equips young people and church members to serve as self-supporting medical missionaries."),
 ("heart","Lifestyle Disease Recovery","Guided programmes for diabetes, hypertension, obesity and other conditions, built on diet, exercise, rest and trust in God."),
 ("pray","Prophecy & Bible Studies","Studies in Bible prophecy, current world events and the soon return of Christ, preparing a people to be ready."),
 ("users","Community & Youth Outreach","Health talks in schools, prisons and markets, along with addiction recovery support and youth mentorship."),
]

def ministry_cards(n=9, more=True):
    return "".join(f'<div class="card reveal"><div class="icon">{icon(i)}</div><h3>{t}</h3><p>{d}</p>{"<a class=more href=ministries.html>Learn more →</a>" if more else ""}</div>' for i,t,d in MINISTRIES[:n])

PILLARS = [("N","Nutrition","Whole, plant-based foods"),("E","Exercise","Daily active living"),("W","Water","Inside and out"),("S","Sunlight","Fresh life and vitamin D"),
           ("T","Temperance","Balance and abstinence from harm"),("A","Air","Pure, fresh air and deep breathing"),("R","Rest","Sleep and Sabbath renewal"),("T","Trust in God","The source of all healing")]

import json, html as _h
def kes(v): return "Price on request" if v is None else f"KES {v:,}"
def product_card(x, mini=False):
    pic = f'<img src="{x["image"]}" alt="{_h.escape(x["name"])}" width="400" height="300" loading="lazy" decoding="async">' if x["image"] else f'<div class="pimg-icon">{icon(x["icon"])}</div>'
    btn = (f'<a class="btn outline" href="shop.html#{x["id"]}" style="padding:9px 16px;font-size:.9rem">View</a>' if mini else
           (f'<button class="btn add" type="button" data-id="{x["id"]}" style="padding:10px 18px;font-size:.92rem">Add to order</button>' if x["stock"] else '<span class="tag" style="margin:0">Out of stock</span>'))
    return f"""<article class="product reveal" id="{x["id"]}" data-cat="{x["cat"]}">
 <div class="pimg c{SHOP_CATS.index(x["cat"])}">{pic}</div>
 <div class="pbody"><small class="pcat">{x["cat"]}</small><h3>{x["name"]}</h3><p>{x["desc"]}</p>
 <div class="pfoot"><div><b class="price">{kes(x["price"])}</b><small>{x["unit"]}</small></div>{btn}</div></div></article>"""


# ---------------- HOME ----------------
home = f'''
<section class="hero"><div class="container">
 <div>
  <span class="eyebrow">Healing Balsam Ministry · Kenya</span>
  <h1>For a healthier,<br>better life.</h1>
  <p class="lead">Healing Balsam Ministry is a family of medical missionaries, health workers and volunteers who follow Christ's own method: we mingle with people, meet their health needs, win their confidence, and then invite them to follow Jesus.</p>
  <div class="verse">“What? know ye not that your body is the temple of the Holy Ghost which is in you?”<cite>1 Corinthians 6:19</cite></div>
  <div class="motto" style="margin-bottom:26px"><span>Learn</span><span>Practice</span><span>Apply</span></div>
  <div class="btn-row"><a class="btn gold" href="events.html">Outreach &amp; events</a><a class="btn ghost" href="ministries.html">Our ministries</a></div>
 </div>
 <div class="spot">
  <a class="poster" href="events.html" style="box-shadow:none"><img src="{MED["src"]}" srcset="{MED["srcset"]}" sizes="(max-width:980px) 92vw, 460px" width="1200" height="800" alt="{MED["alt"]}" fetchpriority="high" decoding="async"></a>
  <div class="meta"><span class="live" {EVENT_DATES}>Happening now</span><span><b>29 Nov – 5 Dec 2026</b> · Kibirech, Elgeyo Marakwet</span></div>
 </div>
</div></section>

<section><div class="container split">
 {img(PRO["src"],PRO["alt"],764,1024,srcset=PRO["srcset"],sizes="(max-width:980px) 92vw, 520px")}
 <div class="reveal">
  <span class="eyebrow">Who we are</span>
  <h2>A ministry of practical godliness</h2>
  <p class="lead">We believe health is a gift from God, and caring for the sick is one of the clearest ways to show His love. Our motto says how we teach: <b>learn</b> God\'s plan for health, <b>practise</b> it, and <b>apply</b> it at home and in the community.</p>
  <p>Healing Balsam Ministry brings simple, natural and affordable health care to communities across {CONFIG["location"]}, together with the hope of the gospel. Through medical camps, health seminars, cooking classes, hydrotherapy and home visits, we help people take charge of their health and draw closer to the Great Physician.</p>
  <ul class="checks"><li>Grounded in Scripture and the principles of health reform</li><li>Free and low-cost services for those who need them most</li><li>Training local people so the work keeps growing</li></ul>
  <a class="btn" href="about.html">Our story</a>
 </div>
</div></section>

<section class="alt"><div class="container">
 <div class="center" style="margin-bottom:44px"><span class="eyebrow">What we do</span><h2>Ministries that heal and teach</h2><p class="lead">Every programme is free or low-cost and combines care for the body with care for the soul.</p></div>
 <div class="grid g3">{ministry_cards()}</div>
</div></section>

<section class="dark"><div class="container">
 <div class="center" style="margin-bottom:40px"><span class="eyebrow">God's eight natural remedies</span><h2>The NEWSTART way of life</h2><p class="lead">Our teaching rests on eight simple laws of health that anyone can practise, whatever their income.</p></div>
 <div class="pillars">{"".join(f'<div class="pillar reveal"><div class="L">{l}</div><b>{t}</b><small>{d}</small></div>' for l,t,d in PILLARS)}</div>
</div></section>

<section><div class="container">
 <div class="center" style="margin-bottom:44px"><span class="eyebrow">Our method</span><h2>Christ's method of reaching people</h2></div>
 <div class="steps">
  <div class="step reveal"><h3>Mingle</h3><p>We go where people are: villages, markets, schools, hospitals and homes.</p></div>
  <div class="step reveal"><h3>Show sympathy</h3><p>We listen, screen, treat and care, with no conditions attached.</p></div>
  <div class="step reveal"><h3>Minister to needs</h3><p>We teach practical health, cooking and natural treatments that change lives.</p></div>
  <div class="step reveal"><h3>Bid them follow</h3><p>Once trust is won, we share the hope and healing found in Jesus.</p></div>
 </div>
</div></section>

<section><div class="container">
 <div style="display:flex;justify-content:space-between;align-items:end;gap:20px;flex-wrap:wrap;margin-bottom:32px"><div><span class="eyebrow">Healing Balsam Shop</span><h2 style="margin:0">Natural remedies &amp; health supplies</h2></div><a class="btn" href="shop.html">Visit the shop →</a></div>
 <div class="grid g4">{"".join(product_card(x, mini=True) for x in [next(p for p in PRODUCTS if p["cat"]==c) for c in SHOP_CATS[:4]])}</div>
</div></section>

<section class="alt"><div class="container split">
 <div class="reveal">
  <span class="eyebrow">Watch &amp; learn</span>
  <h2>Health lessons on YouTube</h2>
  <p class="lead">Sermons, health talks, natural remedy demonstrations and outreach reports from the field.</p>
  <div class="btn-row"><a class="btn" href="media.html">Media library</a><a class="btn outline" href="{CONFIG["youtube"]}" target="_blank" rel="noopener">Subscribe</a></div>
 </div>
 <a class="video reveal" href="{CONFIG["youtube"]}" target="_blank" rel="noopener"><div class="play"><svg width="26" height="26" viewBox="0 0 24 24" fill="#0f2e24"><path d="M8 5v14l11-7z"/></svg></div><div class="cap">Healing Balsam Ministry on YouTube</div></a>
</div></section>

<section class="dark"><div class="container center">
 <p class="quote">“Christ's method alone will give true success in reaching the people.”</p>
 <p style="margin-top:14px;color:var(--gold-400);font-size:.85rem;letter-spacing:.1em;text-transform:uppercase">Ellen G. White · The Ministry of Healing</p>
</div></section>

<section class="alt"><div class="container">
 <div class="grid g3">
  <div class="card reveal"><div class="icon">{icon("users")}</div><h3>Volunteer</h3><p>Doctors, nurses, therapists, cooks, Bible workers and helpers are all welcome at our outreaches.</p><a class="more" href="contact.html#volunteer">Join a team →</a></div>
  <div class="card reveal"><div class="icon">{icon("cap")}</div><h3>Get trained</h3><p>Learn natural remedies, hydrotherapy, healthy cooking and health evangelism.</p><a class="more" href="training.html">See training →</a></div>
  <div class="card reveal"><div class="icon">{icon("heart")}</div><h3>Give</h3><p>Your gift buys medical supplies, transport and food for outreach and training.</p><a class="more" href="give.html">Support the work →</a></div>
 </div>
</div></section>
{cta()}
'''

# ---------------- ABOUT ----------------
about = hero("About Healing Balsam Ministry","A self-supporting medical missionary ministry, bringing the healing balm of Gilead to body, mind and soul.","About") + f'''
<section><div class="container split">
 <div class="reveal">
  <span class="eyebrow">Our story</span><h2>Why “Healing Balsam”?</h2>
  <p>In Bible times, Gilead was known for a healing balm, a fragrant resin used to treat wounds. Through the prophet Jeremiah, God grieved that His people were not healed even though the balm and the physician were close at hand (Jeremiah 8:22).</p>
  <p>The ministry takes its name from that question. Healing is within reach: in the natural remedies God placed in creation, in a lifestyle lived by His principles, and above all in Jesus Christ, the Great Physician.</p>
  <p><span class="ph">Add the ministry's founding story here: when and where it began, and how God led.</span></p>
 </div>
 {photo("Ministry team / founding photo")}
</div></section>

<section class="alt"><div class="container grid g3">
 <div class="card reveal"><div class="icon">{icon("pin")}</div><h3>Our Mission</h3><p>To follow Christ's example by ministering to the physical, mental and spiritual needs of people through health education, natural treatments and the everlasting gospel.</p></div>
 <div class="card reveal"><div class="icon">{icon("heart")}</div><h3>Our Vision</h3><p>Healthy, hopeful communities across Kenya and beyond, served by trained local medical missionaries in every village.</p></div>
 <div class="card reveal"><div class="icon">{icon("book")}</div><h3>Our Foundation</h3><p>The Holy Scriptures, the principles of health reform and the example of Jesus, who “went about doing good, and healing all” (Acts 10:38).</p></div>
</div></section>

<section><div class="container split">
 {photo("Ministry team at an outreach")}
 <div class="reveal">
  <span class="eyebrow">Our team</span><h2>Many hands, one mission</h2>
  <p class="lead">Medical missionaries, health workers, Bible workers and volunteers serving together.</p>
  <p>Healing Balsam Ministry is the work of a team, not one person. Together we teach health principles, natural remedies and the gospel, and we share the work with thousands through our YouTube channel. Everyone who learns with us is invited to practise and apply what they learn, and then to train others.</p>
  <p><span class="ph">Optional: add the team's roles (coordinators, trainers, health workers) here.</span></p>
  <a class="btn outline" href="{CONFIG["youtube"]}" target="_blank" rel="noopener">Watch our teachings</a>
 </div>
</div></section>

<section class="alt"><div class="container">
 <div class="center" style="margin-bottom:40px"><span class="eyebrow">What we believe</span><h2>Our core values</h2></div>
 <div class="grid g4">
  <div class="card reveal"><h3>Compassion</h3><p>We serve every person as Christ would, whatever their faith, tribe or status.</p></div>
  <div class="card reveal"><h3>Simplicity</h3><p>We use treatments that are affordable, local and easy to learn.</p></div>
  <div class="card reveal"><h3>Integrity</h3><p>We stay faithful to Scripture, careful with health counsel, and transparent with every gift.</p></div>
  <div class="card reveal"><h3>Multiplication</h3><p>Every person we train can go on to train others.</p></div>
 </div>
</div></section>

<section><div class="container" style="max-width:820px">
 <div class="center" style="margin-bottom:30px"><span class="eyebrow">Questions</span><h2>Frequently asked</h2></div>
 <details><summary>Do you replace professional medical care?</summary><p>No. We promote healthy living and simple natural treatments, and we encourage people with serious conditions to see qualified medical professionals. Where qualified health workers join our camps, screenings are done under their supervision.</p></details>
 <details><summary>Are your services free?</summary><p>Most outreach services, including screening, health talks and cooking demonstrations, are free. Training programmes may ask a small contribution towards food and materials.</p></details>
 <details><summary>Can you come to our church or village?</summary><p>Yes. Use the <a href="contact.html#invite">invitation form</a> to tell us about your community and we will plan with you.</p></details>
 <details><summary>Is the ministry affiliated with a church?</summary><p><span class="ph">State the ministry's church affiliation or self-supporting status here.</span></p></details>
</div></section>
{cta()}
'''

# ---------------- MINISTRIES ----------------
detail = [
 ("steth","Free Medical Camps","Medical camps are often a community's first contact with the ministry. Volunteers set up stations for:",["Blood pressure, blood sugar and BMI screening","One-on-one lifestyle counselling","Simple natural treatments and massage","Referrals to clinics and hospitals where needed","Free health literature and prayer"],"Medical camp in a rural community"),
 ("drop","Hydrotherapy & Natural Remedies","God has put powerful healing agents in nature. We demonstrate and teach families to use them at home:",["Hot and cold contrast treatments and fomentations","Activated charcoal poultices and their uses","Herbal teas and remedies from local plants","Steam baths, foot baths and compresses","Therapeutic massage"],"Hydrotherapy demonstration"),
 ("bowl","Healthy Cooking Classes","Diet plays a part in most lifestyle diseases. Our cooking classes show how to:",["Cook tasty plant-based meals from local, affordable foods","Replace refined sugar, oil and processed foods","Plan meals for diabetes and hypertension","Make healthy breads, milks and spreads","Grow kitchen gardens for family nutrition"],"Cooking class with local ingredients"),
 ("book","Health Evangelism Seminars","Our seminars combine health and the gospel, usually over one or two weeks:",["Daily health lectures on the eight laws of health","Evening Bible presentations","Practical demonstrations and Q&A","Follow-up Bible studies with interested families","Baptismal and discipleship support with local churches"],"Health evangelism seminar"),
 ("home","Home Visits & Care","The most lasting work often happens one home at a time. Our missionaries:",["Visit the sick, elderly and bedridden","Give simple treatments and teach caregivers","Pray and study the Bible with families","Connect needy families with practical help","Keep in touch after outreaches end"],"Home visit to a patient"),
 ("heart","Lifestyle Disease Recovery","Many people with diabetes, hypertension and obesity improve when they change how they live. We offer:",["Structured lifestyle programmes","Progress tracking and accountability","Group support and encouragement","Spiritual care alongside physical care"],"Lifestyle programme participants"),
]
ministries = hero("Our Ministries","Practical, Christ-centred programmes that bring health, hope and healing to communities across Kenya.","Ministries")
for k,(ic,t,intro,items,ph_) in enumerate(detail):
    txt = f'<div class="reveal"><div class="icon">{icon(ic)}</div><h2>{t}</h2><p class="lead">{intro}</p><ul class="checks">{"".join(f"<li>{i}</li>" for i in items)}</ul></div>'
    pic = photo(ph_)
    ministries += f'<section class="{"alt" if k%2 else ""}" id="m{k}"><div class="container split">{(pic+txt) if k%2 else (txt+pic)}</div></section>'
ministries += f'''<section class="dark"><div class="container"><div class="center" style="margin-bottom:36px"><span class="eyebrow">Also part of our work</span><h2>Community &amp; youth outreach</h2></div>
<div class="grid g3">
 <div class="pillar reveal" style="text-align:left;padding:24px"><b style="font-size:1.1rem">Schools</b><small style="font-size:.92rem">Health talks, hygiene, nutrition and purity education for students.</small></div>
 <div class="pillar reveal" style="text-align:left;padding:24px"><b style="font-size:1.1rem">Prisons &amp; hospitals</b><small style="font-size:.92rem">Visits, encouragement, literature and prayer for those who can't come to us.</small></div>
 <div class="pillar reveal" style="text-align:left;padding:24px"><b style="font-size:1.1rem">Addiction recovery</b><small style="font-size:.92rem">Support to quit alcohol, tobacco and drugs through lifestyle change and faith.</small></div>
</div></div></section>''' + cta()

# ---------------- TRAINING ----------------
training = hero("Medical Missionary Training","Equipping workers to take the healing ministry of Christ to every home, village and city.","Training") + f'''
<section><div class="container split">
 <div class="reveal"><span class="eyebrow">Train with us</span><h2>Learn to heal as Jesus healed</h2>
 <p class="lead">Our training is practical and hands-on, so you can serve your family, your church and your community as soon as you finish.</p>
 <p>You will learn in the classroom, in the kitchen, in the treatment room and in the field. Students take part in real outreaches and medical camps as part of their training.</p>
 <div class="btn-row"><a class="btn" href="#apply">Apply / Enquire</a><a class="btn outline" href="events.html">Recent studies: Kibirech</a></div></div>
 {img(MED["src"],MED["alt"],1200,800,srcset=MED["srcset"],sizes="(max-width:980px) 92vw, 540px")}
</div></section>

<section class="alt"><div class="container">
 <div class="center" style="margin-bottom:40px"><span class="eyebrow">Curriculum</span><h2>What you will learn</h2></div>
 <div class="grid g3">
  <div class="card reveal"><div class="icon">{icon("drop")}</div><h3>Hydrotherapy</h3><p>Principles and practice of water treatments, fomentations, contrast baths and compresses.</p></div>
  <div class="card reveal"><div class="icon">{icon("leaf")}</div><h3>Natural Remedies</h3><p>Charcoal, clay, herbs and medicinal plants, with how and when to use them safely.</p></div>
  <div class="card reveal"><div class="icon">{icon("bowl")}</div><h3>Nutrition &amp; Cooking</h3><p>Plant-based nutrition, therapeutic diets and practical cookery.</p></div>
  <div class="card reveal"><div class="icon">{icon("steth")}</div><h3>Basic Health Sciences</h3><p>Anatomy and physiology, vital signs, first aid and common diseases.</p></div>
  <div class="card reveal"><div class="icon">{icon("heart")}</div><h3>Massage &amp; Therapy</h3><p>Therapeutic massage and simple physical therapy techniques.</p></div>
  <div class="card reveal"><div class="icon">{icon("book")}</div><h3>Health Evangelism</h3><p>Bible doctrines, giving Bible studies, preaching and running outreach programmes.</p></div>
 </div>
</div></section>

<section><div class="container">
 <div class="center" style="margin-bottom:40px"><span class="eyebrow">Programmes</span><h2>Choose your path</h2></div>
 <div class="grid g3">
  <div class="card reveal"><span class="tag">Short course</span><h3>Home Remedies Workshop</h3><p>A weekend or week-long introduction for families and church members.</p><p style="margin-top:12px"><b>Duration:</b> <span class="ph">2–7 days</span></p></div>
  <div class="card reveal"><span class="tag">Certificate</span><h3>Medical Missionary Course</h3><p>An in-depth course combining classroom learning with supervised field work.</p><p style="margin-top:12px"><b>Duration:</b> <span class="ph">X months</span></p></div>
  <div class="card reveal"><span class="tag">Church</span><h3>Health Ministry Leaders</h3><p>Training for church health leaders to run health programmes in their congregations.</p><p style="margin-top:12px"><b>Duration:</b> <span class="ph">X weeks</span></p></div>
 </div>
</div></section>

<section class="alt" id="apply"><div class="container" style="max-width:760px">
 <div class="center" style="margin-bottom:30px"><span class="eyebrow">Apply</span><h2>Training enquiry</h2><p class="lead">Send us your details and we will reply with dates, requirements and costs.</p></div>
 <form data-wa="{CONFIG["whatsapp"]}" data-subject="Training enquiry">
  <div class="row"><div><label for="t1">Full name</label><input id="t1" name="Name" required></div><div><label for="t2">Phone / WhatsApp</label><input id="t2" name="Phone" required></div></div>
  <div class="row"><div><label for="t3">Email</label><input id="t3" type="email" name="Email"></div><div><label for="t4">Programme of interest</label><select id="t4" name="Programme"><option>Home Remedies Workshop</option><option>Medical Missionary Course</option><option>Health Ministry Leaders</option><option>Not sure yet</option></select></div></div>
  <label for="t5">Tell us a little about yourself</label><textarea id="t5" name="About"></textarea>
  <button class="btn" type="submit">Send enquiry</button>
  <div class="notice">WhatsApp should now open with your message ready. Just press send. If it doesn't open, call or WhatsApp us on {CONFIG["phone"]}.</div>
 </form>
</div></section>
'''

# ---------------- EVENTS ----------------
def feature(poster, tag, title, sub, topics, note):
    return f"""<article class="feature reveal">
 <div>
  <div style="display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin-bottom:12px"><span class="live" {EVENT_DATES}>Happening now</span><span class="tag" style="margin:0">{tag}</span></div>
  <h2>{title}</h2><p class="lead">{sub}</p>
  <div class="facts"><div class="fact"><small>Dates</small><b>29 Nov – 5 Dec 2026</b></div><div class="fact"><small>Place</small><b>Kibirech Location</b></div><div class="fact"><small>County</small><b>Elgeyo Marakwet</b></div></div>
  <h3>Topics include</h3><ul class="checks">{"".join(f"<li>{t}</li>" for t in topics)}</ul>
  <p style="color:var(--muted)">{note}</p>
  <div class="btn-row"><a class="btn" href="https://wa.me/{CONFIG["whatsapp"]}">Ask on WhatsApp</a><a class="btn outline" href="contact.html#volunteer">Volunteer</a></div>
 </div>
 {poster}
</article>"""
events = hero("Outreach &amp; Events","Medical missionary studies, prophecy seminars, medical camps and workshops. Come, bring a friend, or serve with us.","Outreach & Events") + f"""
<section><div class="container">
 <div class="center" style="margin-bottom:36px"><span class="eyebrow">Recent programme</span><h2>Kibirech, Elgeyo Marakwet: two studies, one week</h2><p class="lead">Medical missionary studies by day and Bible prophecy studies, held together from 29 November to 5 December 2026. Would you like a programme like this in your area? <a href="contact.html#invite">Invite us</a>.</p></div>
 {feature(img(MED["src"],MED["alt"],1200,800,srcset=MED["srcset"],sizes="(max-width:980px) 92vw, 440px"),"Health","Medical Missionary Studies","Healthy people, a healthier community. Learn, practise and apply God's plan for health.",
   ["Natural remedies","Common diseases and their causes","Prevention and healthy living","Natural treatments","Nutrition and wellness","God's plan for health"],"“Your body is a temple of the Holy Spirit.” 1 Corinthians 6:19")}
 {feature(img(PRO["src"],PRO["alt"],764,1024,srcset=PRO["srcset"],sizes="(max-width:980px) 92vw, 380px"),"Bible","Prophecy Studies","Bible prophecy, current events and the soon return of Christ.",
   ["Bible prophecy and its fulfilment","Current world events","Prophetic signs of the end times","The second coming of Christ"],"Be ready, for the Lord is coming soon!")}
</div></section>

<section class="alt"><div class="container">
 <div class="center" style="margin-bottom:40px"><span class="eyebrow">Plan an outreach</span><h2>Bring a programme like this to your area</h2><p class="lead">We hold studies, medical camps and workshops wherever we are invited. This is how it usually goes.</p></div>
 <div class="steps">
  <div class="step reveal"><h3>Invite</h3><p>A church, school or community leader sends us an invitation.</p></div>
  <div class="step reveal"><h3>Plan</h3><p>We agree on dates, venue, local volunteers and needs.</p></div>
  <div class="step reveal"><h3>Serve</h3><p>Health studies by day, prophecy and Bible studies in the evening, plus a medical camp.</p></div>
  <div class="step reveal"><h3>Follow up</h3><p>Home visits, Bible studies and training for local workers.</p></div>
 </div>
 <div class="center" style="margin-top:36px"><a class="btn" href="contact.html#invite">Invite Healing Balsam Ministry</a></div>
</div></section>
"""

# ---------------- MEDIA ----------------
vids = CONFIG["videos"]
if vids:
    vgrid = "".join(f'<div class="reveal"><div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{vid}" title="{t}" loading="lazy" allowfullscreen></iframe></div><h3 style="margin-top:12px;font-size:1.05rem">{t}</h3></div>' for vid,t in vids)
else:
    topics = ["Health talks","Natural remedies","Hydrotherapy demos","Sermons","Cooking","Outreach reports"]
    vgrid = "".join(f'<a class="video reveal" href="{CONFIG["youtube"]}" target="_blank" rel="noopener"><div class="play"><svg width="24" height="24" viewBox="0 0 24 24" fill="#0f2e24"><path d="M8 5v14l11-7z"/></svg></div><div class="cap">{t}</div></a>' for t in topics)
media = hero("Media Library","Sermons, health lessons and outreach reports from the Healing Balsam Ministry team.","Media") + f'''
<section><div class="container">
 <div class="center" style="margin-bottom:40px"><span class="eyebrow">Videos</span><h2>Watch &amp; learn</h2><p class="lead">New videos go up regularly on our YouTube channel. Subscribe so you don't miss one.</p></div>
 <div class="grid g3">{vgrid}</div>
 <div class="center" style="margin-top:36px"><a class="btn" href="{CONFIG["youtube"]}" target="_blank" rel="noopener">▶ Visit our YouTube channel</a></div>
</div></section>
<section class="alt"><div class="container grid g3">
 <div class="card reveal"><div class="icon">{icon("book")}</div><h3>Health Library</h3><p>Recommended reading: <i>The Ministry of Healing</i>, <i>Counsels on Diet and Foods</i> and simple home-remedy guides.</p></div>
 <div class="card reveal"><div class="icon">{icon("mic")}</div><h3>Sermons &amp; Talks</h3><p>Messages on health, faith and Christian living, ready to share with your family and church.</p></div>
 <div class="card reveal"><div class="icon">{icon("leaf")}</div><h3>Remedy Guides</h3><p>Step-by-step guides to fomentations, charcoal poultices and more. <span class="ph">Add downloadable PDFs here</span></p></div>
</div></section>
''' + cta()

# ---------------- SHOP ----------------
SHOP_JS = None
shop_data = json.dumps({x["id"]:{"name":x["name"],"price":x["price"],"unit":x["unit"]} for x in PRODUCTS})
SHOP_JS = "window.SHOP=" + json.dumps({"wa":CONFIG["whatsapp"],"till":CONFIG["till"],"items":json.loads(shop_data)}) + ";\n"
SHOP_VER = hashlib.md5(SHOP_JS.encode()).hexdigest()[:8]
shop = hero("Healing Balsam Shop","Herbs and spices, natural oils and butters, clays and charcoal, healthy foods, hydrotherapy supplies and health books. Every purchase supports the medical missionary work.","Shop") + f'''
<section><div class="container">
 <div class="howbuy reveal">
  <div><b>1</b><span>Add items to your order</span></div><div><b>2</b><span>Send the order on WhatsApp</span></div>
  <div><b>3</b><span>We confirm the price &amp; delivery</span></div><div><b>4</b><span>Pay via M-Pesa Till <b>{CONFIG["till"]}</b></span></div>
 </div>
 <input class="shop-search" type="search" placeholder="Search products… e.g. charcoal, moringa, shea" aria-label="Search products">
 <div class="chips" role="group" aria-label="Filter products"><button class="chip on" data-f="all">All</button>{"".join(f'<button class="chip" data-f="{c}">{c}</button>' for c in SHOP_CATS)}</div>
 <div class="grid g4 products">{"".join(product_card(x) for x in PRODUCTS)}</div>
 <p class="no-results" hidden>No products match your search. <a href="https://wa.me/{CONFIG["whatsapp"]}">Ask us on WhatsApp</a>. We may still have it.</p>
 <p class="disclaimer">Products are offered to support healthy living and are not intended to diagnose, treat or cure any disease. For serious or ongoing conditions, please see a qualified health professional.</p>
</div></section>

<button class="cart-fab" type="button" aria-label="View your order" hidden>{icon("bowl")}<span>Your order</span><b class="cart-count">0</b></button>
<div class="cart-backdrop" hidden></div>
<aside class="cart" aria-label="Your order" aria-hidden="true">
 <div class="cart-head"><h3 style="margin:0">Your order</h3><button type="button" class="cart-close" aria-label="Close">✕</button></div>
 <div class="cart-items"></div>
 <div class="cart-total"></div>
 <form class="cart-form">
  <label for="c1">Your name</label><input id="c1" name="name" required>
  <label for="c2">Phone</label><input id="c2" name="phone" required inputmode="tel">
  <label for="c3">Delivery</label><select id="c3" name="delivery"><option>Pick up</option><option>Deliver to me (courier / matatu parcel)</option></select>
  <label for="c4">Town / delivery location</label><input id="c4" name="location">
  <button class="btn gold" type="submit" style="width:100%;justify-content:center">Send order on WhatsApp</button>
  <p class="cart-note">We'll confirm availability, final price and delivery cost on WhatsApp. Then pay with M-Pesa <b>Buy Goods Till {CONFIG["till"]}</b>.</p>
 </form>
</aside>
<script src="assets/shop-data.js?v={SHOP_VER}"></script>
<script src="assets/shop.js?v={VER}" defer></script>
''' + cta("Buying for your church or health ministry?","We supply remedy kits, literature and supplies in bulk for churches, health expos and training groups.",("https://wa.me/"+CONFIG["whatsapp"],"Ask about bulk orders"))

# ---------------- GIVE ----------------
give = hero("Support the Work","Your gift takes free health care, training and the hope of the gospel to people who need it most.","Give") + f'''
<section><div class="container">
 <div class="center" style="margin-bottom:40px"><span class="eyebrow">Your impact</span><h2>What your gift can do</h2></div>
 <div class="grid g4">
  <div class="card reveal"><div class="icon">{icon("steth")}</div><h3>Screening supplies</h3><p>Glucose strips, BP machines and other medical camp supplies.</p></div>
  <div class="card reveal"><div class="icon">{icon("pin")}</div><h3>Transport</h3><p>Getting teams and equipment out to remote villages.</p></div>
  <div class="card reveal"><div class="icon">{icon("cap")}</div><h3>Train a missionary</h3><p>Sponsor a student through medical missionary training.</p></div>
  <div class="card reveal"><div class="icon">{icon("book")}</div><h3>Literature</h3><p>Health and Bible literature to give away at outreaches.</p></div>
 </div>
</div></section>
<section class="alt"><div class="container split" style="align-items:start">
 <div class="reveal">
  <span class="eyebrow">How to give</span><h2>Ways to give</h2>
  <dl>
   <div class="pay" style="background:#fff;border:2px solid var(--green-600)"><dt>M-Pesa · Buy Goods &amp; Services</dt>
    <dd style="margin:10px 0"><span style="font-size:.85rem">Till number</span><br><b style="font-family:var(--serif);font-size:2.4rem;color:var(--green-900);letter-spacing:.06em">{CONFIG["till"]}</b>
    <button type="button" class="amt" data-copy="{CONFIG["till"]}" style="margin-left:10px;padding:6px 14px;font-size:.85rem">Copy</button></dd>
    <dd><ol style="margin:8px 0 0;padding-left:20px;line-height:1.9">
     <li>Open <b>M-Pesa</b> on your phone (or the M-Pesa app)</li>
     <li>Select <b>Lipa na M-Pesa</b></li>
     <li>Select <b>Buy Goods and Services</b></li>
     <li>Enter till number <b>{CONFIG["till"]}</b></li>
     <li>Enter the amount, then your M-Pesa PIN, and confirm</li></ol></dd></div>
   <div class="pay"><dt>Giving from outside Kenya?</dt><dd>Call or WhatsApp us on <a href="https://wa.me/{CONFIG["whatsapp"]}">{CONFIG["phone"]}</a> and we will share other ways to give.</dd></div>
  </dl>
  <p style="margin-top:18px;color:var(--muted)">“Freely ye have received, freely give.” Matthew 10:8</p>
 </div>
 <div class="card reveal" style="background:#fff">
  <h3>Let us know about your gift</h3>
  <p>Already sent your gift to Till {CONFIG["till"]}? Tell us what it is for, and we will send a thank-you and a report on how it was used.</p>
  <div class="give-amounts"><button type="button" class="amt" data-v="KES 1,000">KES 1,000</button><button type="button" class="amt on" data-v="KES 5,000">KES 5,000</button><button type="button" class="amt" data-v="KES 10,000">KES 10,000</button><button type="button" class="amt" data-v="Other">Other</button></div>
  <form data-wa="{CONFIG["whatsapp"]}" data-subject="Donation pledge">
   <input type="hidden" id="amount" name="Amount" value="KES 5,000">
   <label for="g1">Name</label><input id="g1" name="Name" required>
   <label for="g2">Phone or email</label><input id="g2" name="Contact" required>
   <label for="g3">Designate my gift to</label><select id="g3" name="Purpose"><option>Where most needed</option><option>Medical camps</option><option>Missionary training</option><option>Literature</option><option>Transport</option></select>
   <button class="btn gold" type="submit" style="width:100%;justify-content:center">Send pledge</button>
   <div class="notice">Thank you! WhatsApp should now open so you can let us know about your gift.</div>
  </form>
 </div>
</div></section>
'''

# ---------------- CONTACT ----------------
contact = hero("Contact Us","Invite us, volunteer with us, send a prayer request, or just say hello.","Contact") + f'''
<section><div class="container grid g3">
 <div class="card reveal"><div class="icon">{icon("pin")}</div><h3>Location</h3><p>{CONFIG["location"]}<br><span class="ph">Add a physical address or P.O. Box</span></p></div>
 <div class="card reveal"><div class="icon">{icon("mic")}</div><h3>Call / WhatsApp</h3><p><a href="tel:{CONFIG["phone"].replace(" ","")}">{CONFIG["phone"]}</a><br><a href="https://wa.me/{CONFIG["whatsapp"]}">Chat on WhatsApp →</a></p></div>
 <div class="card reveal"><div class="icon">{icon("heart")}</div><h3>Give via M-Pesa</h3><p>Buy Goods Till<br><b style="font-size:1.3rem;color:var(--green-900)">{CONFIG["till"]}</b><br><a href="give.html">More ways to support →</a></p></div>
</div></section>

<section class="alt" id="invite"><div class="container split" style="align-items:start">
 <div class="reveal"><span class="eyebrow">Invite us</span><h2>Bring an outreach to your community</h2>
 <p class="lead">Tell us about your church, school or village and the kind of programme you have in mind.</p>
 <ul class="checks"><li>Free medical camp</li><li>Health evangelism series</li><li>Cooking or natural remedies workshop</li><li>Church health ministry training</li></ul></div>
 <form class="card" style="background:#fff" data-wa="{CONFIG["whatsapp"]}" data-subject="Outreach invitation">
  <div class="row"><div><label for="i1">Your name</label><input id="i1" name="Name" required></div><div><label for="i2">Phone</label><input id="i2" name="Phone" required></div></div>
  <div class="row"><div><label for="i3">Church / organisation</label><input id="i3" name="Organisation"></div><div><label for="i4">Location</label><input id="i4" name="Location" required></div></div>
  <label for="i5">Programme</label><select id="i5" name="Programme"><option>Medical camp</option><option>Health evangelism series</option><option>Workshop / training</option><option>Other</option></select>
  <label for="i6">Preferred dates &amp; details</label><textarea id="i6" name="Details"></textarea>
  <button class="btn" type="submit">Send invitation</button><div class="notice">WhatsApp should now open with your invitation ready. Just press send.</div>
 </form>
</div></section>

<section id="volunteer"><div class="container split" style="align-items:start">
 <div class="reveal"><span class="eyebrow">Volunteer</span><h2>Serve with the team</h2>
 <p class="lead">Whatever your skill, there is a place for you in the medical missionary work.</p>
 <ul class="checks"><li>Doctors, nurses &amp; clinical officers</li><li>Therapists &amp; massage practitioners</li><li>Cooks &amp; nutrition helpers</li><li>Bible workers, singers &amp; youth leaders</li><li>Logistics, media &amp; general helpers</li></ul></div>
 <form class="card" data-wa="{CONFIG["whatsapp"]}" data-subject="Volunteer application">
  <div class="row"><div><label for="v1">Name</label><input id="v1" name="Name" required></div><div><label for="v2">Phone</label><input id="v2" name="Phone" required></div></div>
  <label for="v3">Skills / profession</label><input id="v3" name="Skills">
  <label for="v4">Availability</label><input id="v4" name="Availability" placeholder="e.g. weekends, school holidays">
  <button class="btn" type="submit">Sign me up</button><div class="notice">Thank you! WhatsApp should now open with your details ready. Just press send.</div>
 </form>
</div></section>

<section class="dark" id="prayer"><div class="container" style="max-width:760px">
 <div class="center" style="margin-bottom:30px"><span class="eyebrow">Prayer</span><h2>Send a prayer request</h2><p class="lead">“The prayer of faith shall save the sick, and the Lord shall raise him up.” James 5:15</p></div>
 <form data-wa="{CONFIG["whatsapp"]}" data-subject="Prayer request">
  <div class="row"><div><label for="p1" style="color:#fff">Name (optional)</label><input id="p1" name="Name"></div><div><label for="p2" style="color:#fff">Phone or email (optional)</label><input id="p2" name="Contact"></div></div>
  <label for="p3" style="color:#fff">Your request</label><textarea id="p3" name="Request" required></textarea>
  <button class="btn gold" type="submit">Send request</button><div class="notice">Our team will be praying with you.</div>
 </form>
</div></section>
'''

PAGES = {
 "index.html":("Home","Healing Balsam Ministry: medical missionary work, health evangelism, natural remedies and free medical camps in Kenya.",home),
 "about.html":("About","The story, mission, vision and leadership of Healing Balsam Ministry.",about),
 "ministries.html":("Ministries","Medical camps, hydrotherapy, cooking classes, health evangelism and home visits.",ministries),
 "training.html":("Training","Medical missionary training in natural remedies, hydrotherapy, nutrition and health evangelism.",training),
 "events.html":("Outreach & Events","Upcoming medical camps, health seminars and workshops.",events),
 "media.html":("Media","Videos, sermons and health lessons.",media),
 "shop.html":("Shop","Natural remedies, herbal teas, healthy foods, hydrotherapy supplies and health books. Order on WhatsApp, pay via M-Pesa.",shop),
 "give.html":("Give","Support medical missionary work in Kenya.",give),
 "contact.html":("Contact","Invite us, volunteer, or send a prayer request.",contact),
}
if __name__ == "__main__":
    for f,(t,d,b) in PAGES.items():
        open(f,"w",encoding="utf-8").write(page(f,t,d,b))
    open("assets/shop-data.js","w",encoding="utf-8").write(SHOP_JS)
    u = CONFIG["site_url"]
    open("sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{u}{'' if f=='index.html' else f}</loc></url>\n" for f in PAGES) + "</urlset>\n")
    open("robots.txt","w").write(f"User-agent: *\nAllow: /\nSitemap: {u}sitemap.xml\n")
    open("404.html","w",encoding="utf-8").write(page("404.html","Page not found","Page not found",
        hero("Page not found","Sorry, we couldn't find that page.","404") + '<section><div class="container center"><a class="btn" href="index.html">Back to home</a></div></section>'))
    print("Built", len(PAGES), "pages + sitemap, robots, 404")
