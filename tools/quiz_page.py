"""'Stitch it or print it?' decoration method quiz. Called from build_seo.py."""
import json
import pathlib

# per quiz item answer: preferred styles first, then the rest of the matching catalog
PICKS = [
    (["tshirts"], None, ["PC54", "5000", "BC3001", "DT6000", "NL3600", "64000", "PC61", "PC450"], "tshirts", "shirt"),
    (["hoodies"], "hood|sweatshirt|crew|fleece", ["PC78H", "PC90H", "18500", "PC78ZH", "DT6104", "ST254", "F281", "PC850H"], "hoodies", "hoodie"),
    (["activewear", "wovens"], "polo|button|woven|oxford|twill shirt", ["K500", "K540", "ST650", "K420", "L500", "K500LS", "W100", "S608"], "activewear", "polo or shirt"),
    (["hats"], None, ["C112", "CP90", "C914", "112", "CP80", "STC10", "C865", "CP91"], "hats", "hat"),
    (["outerwear", "bags", "hoodies"], "jacket|vest|coat|parka|soft shell|tote|bag|backpack|duffel|pack", ["J317", "J754", "J790", "CT103828", "BG408", "BG204", "BG100", "B100"], "outerwear", "jacket or bag"),
    (None, None, ["PC54", "K500", "C112", "PC78H", "J317", "BG408", "5000", "CP90"], None, "first item"),
]


def quote_cat(p):
    n = p["name"].lower()
    if p["cat"] == "tshirts": return "T-Shirts"
    if p["cat"] == "hats": return "Hats &amp; Caps".replace("&amp;", "&")
    if p["cat"] == "bags": return "Bags & Totes"
    if "jacket" in n or "vest" in n or "parka" in n or "coat" in n or p["cat"] == "outerwear": return "Jackets & Outerwear"
    if p["cat"] == "hoodies": return "Hoodies & Fleece"
    if "polo" in n: return "Embroidered Polos"
    if p["cat"] in ("activewear", "wovens"): return "Work shirts / company uniforms"
    if p["cat"] == "promo": return "Accessories & Gifts"
    return "Not sure yet"


def product_picks(B):
    import re, catalog_pages
    prods = catalog_pages.load_products(B.ROOT)
    by_style = {p["style"]: p for p in prods if p.get("style")}
    out = []
    for cats, rx, pref, browse, noun in PICKS:
        chosen = [by_style[s] for s in pref if s in by_style]
        if cats:
            pool = [p for p in prods if p["cat"] in cats and (not rx or re.search(rx, p["name"], re.I))]
            pool.sort(key=lambda p: (not p.get("best"), -(p.get("rating") or 0)))
            for p in pool:
                if len(chosen) >= 8: break
                if p not in chosen: chosen.append(p)
        items = [{"name": p["name"], "mfr": p["mfr"], "style": p["style"], "slug": p["slug"], "q": quote_cat(p),
                  "img": f"images/blanks/{p['style']}.jpg" if (B.ROOT / f"images/blanks/{p['style']}.jpg").exists() else ""}
                 for p in chosen[:8]]
        labels = {"shirt": "t-shirts", "hoodie": "hoodies", "polo or shirt": "polos", "hat": "hats", "jacket or bag": "outerwear", "first item": "products"}
        out.append({"noun": noun, "browseLabel": "Browse all " + labels[noun], "browse": f"products/{catalog_pages.CATS[browse][0]}" if browse else "products", "items": items})
    return out

PATH = "method-quiz.html"

# id, question, helper, options: (label, sub, scores {E: embroidery, S: screen printing, D: DTG}, flag)
QUESTIONS = [
    ("item", "What are you decorating?", "Pick the main item. Choose the last option if it's a mix.", [
        ("T-shirts &amp; tanks", "Tees, long sleeves, tanks", {"S": 2, "D": 1}, ""),
        ("Hoodies &amp; sweatshirts", "Pullovers, zips, crews", {"S": 2, "E": 1}, ""),
        ("Polos &amp; button-downs", "Office, golf, front desk", {"E": 3}, ""),
        ("Hats &amp; beanies", "Caps, truckers, knits", {"E": 4}, ""),
        ("Jackets &amp; bags", "Outerwear, totes, backpacks", {"E": 3, "S": 1}, ""),
        ("A mix of items", "Tees plus polos, hats, etc.", {}, "mix"),
    ]),
    ("qty", "How many pieces?", "A rough number is fine.", [
        ("Under 12", "One-offs and small runs", {"D": 3, "E": 1, "S": -2}, "small"),
        ("12 to 24", "A small crew or team", {"S": 1, "E": 1, "D": 1}, ""),
        ("25 to 99", "Most teams and businesses", {"S": 2, "E": 1}, ""),
        ("100 or more", "Events, schools, big crews", {"S": 3, "E": 1, "D": -1}, "bulk"),
    ]),
    ("colors", "How many colors are in your design?", "Count the ink or thread colors in your logo.", [
        ("1 or 2 colors", "Simple logo or text", {"S": 2, "E": 1}, ""),
        ("3 or 4 colors", "A typical full logo", {"S": 1, "E": 1}, ""),
        ("Full color or a photo", "Gradients, shading, photos", {"D": 4, "E": -2, "S": -1}, "photo"),
        ("Not sure yet", "We'll help you figure it out", {}, ""),
    ]),
    ("size", "How big should the design be?", "Where it goes on the garment.", [
        ("Small", "Left chest, sleeve or hat front", {"E": 3}, ""),
        ("Medium", "Center chest, about 8 inches", {"S": 1, "E": 1, "D": 1}, ""),
        ("Large", "Full front or full back", {"S": 3, "D": 1, "E": -3}, "large"),
    ]),
    ("look", "What look are you going for?", "Go with your gut.", [
        ("Premium &amp; professional", "Clean, raised, built to impress", {"E": 3}, ""),
        ("Bold &amp; bright", "Punchy color that pops", {"S": 3}, ""),
        ("Soft &amp; detailed", "Smooth feel, lots of detail", {"D": 2, "S": 1}, ""),
        ("No preference", "Whatever works best", {}, ""),
    ]),
    ("use", "How will it be worn?", "Tells us how tough it needs to be.", [
        ("Daily workwear", "Washed often, worn hard", {"E": 2, "S": 1}, ""),
        ("A one-time event", "Races, reunions, parties", {"S": 2, "D": 1}, ""),
        ("Team or school uniforms", "Games, practices, spirit wear", {"S": 2, "E": 1}, ""),
        ("Merch or giveaways", "Selling or handing out", {"S": 2, "D": 1}, ""),
    ]),
]

RESULTS = {
    "E": {
        "name": "Embroidery", "eyebrow": "Stitch it", "decoration": "Embroidery",
        "lead": "A stitched logo is the way to go. It looks sharp, feels premium and holds up to years of washing.",
        "why": ["Thread adds texture and a professional finish that ink can't match",
                "It's the standard for polos, hats, jackets and bags",
                "Your logo is digitized once and the file is saved for every reorder"],
        "link": ("embroidery", "How embroidery works"),
    },
    "S": {
        "name": "Screen printing", "eyebrow": "Print it", "decoration": "Screen Printing",
        "lead": "Screen printing fits your order. Bold, durable color at the best price per shirt, and it gets cheaper as the order grows.",
        "why": ["Thick, vivid ink that stands up to heavy wear and washing",
                "The best value once you're past a couple dozen pieces",
                "Handles large full-front and full-back designs easily"],
        "link": ("screen-printing", "How screen printing works"),
    },
    "D": {
        "name": "DTG printing", "eyebrow": "Print it, full color", "decoration": "Direct-to-Garment",
        "lead": "Direct-to-garment (DTG) printing fits best. It prints full color and photo detail with no setup, so small runs make sense.",
        "why": ["Unlimited colors, gradients and fine detail",
                "No screens to set up, so one-offs and small orders stay affordable",
                "A soft print you can barely feel on cotton tees"],
        "link": ("custom-t-shirts", "Custom tees and DTG"),
    },
    "SPLIT": {
        "name": "A split order", "eyebrow": "Stitch some, print some", "decoration": "Help me choose",
        "lead": "Do both. Embroider the polos, hats and jackets, and screen print the tees and hoodies. Same logo, one order, and each piece gets the method that looks best on it.",
        "why": ["Thread on the premium pieces, ink on the everyday ones",
                "Your logo stays consistent across every item",
                "One proof, one quote, one pickup or delivery"],
        "link": ("how-it-works", "How ordering works"),
    },
}


def band(cls=""):
    """Teaser band used on the homepage and service pages."""
    return f"""
<section class="quiz-band{(' ' + cls) if cls else ''}">
  <div class="container quiz-band-inner">
    <div class="quiz-band-copy">
      <span class="eyebrow">Stitch it or print it?</span>
      <h2>Not sure which method fits?</h2>
      <p class="lead">Six quick questions and we'll tell you straight: embroidery, screen printing, or a split order. Takes about a minute.</p>
    </div>
    <a class="btn btn-accent btn-lg quiz-band-btn" href="method-quiz">Take the 60-second quiz <span aria-hidden="true">&rarr;</span></a>
  </div>
</section>
"""


def build(B):
    data = {
        "questions": [
            {"id": qid, "q": q, "help": h, "options": [{"label": l, "sub": s, "score": sc, "flag": f} for l, s, sc, f in opts]}
            for qid, q, h, opts in QUESTIONS
        ],
        "results": RESULTS,
        "picks": product_picks(B),
    }
    body = f"""
<section class="page-hero quiz-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="/">Home</a> / Method quiz</div>
    <span class="eyebrow">Stitch it or print it?</span>
    <h1>Find the right method in 60 seconds</h1>
    <p class="lead" style="max-width:58ch">Answer six quick questions about your order and we'll recommend embroidery, screen printing, DTG or a split order, then carry your answers into a free quote.</p>
  </div>
</section>

<section class="quiz-section">
  <div class="container">
    <div class="quiz" id="quiz" aria-live="polite">
      <div class="quiz-top">
        <span class="quiz-count" id="quiz-count">Question 1 of {len(QUESTIONS)}</span>
        <div class="quiz-progress" aria-hidden="true"><span id="quiz-bar"></span></div>
      </div>
      <div id="quiz-stage"></div>
      <div class="quiz-nav">
        <button type="button" class="quiz-back" id="quiz-back" hidden>&larr; Back</button>
      </div>
      <noscript><p>This quiz needs JavaScript. You can also <a href="quote">request a free quote</a> and choose "Help me choose".</p></noscript>
    </div>
  </div>
</section>

<section class="section-sm">
  <div class="container center" style="max-width:640px">
    <p class="muted">Still unsure? Call us at <a href="tel:+17327636078">(732) 763-6078</a> or read our guide to <a href="guides">screen printing vs. embroidery vs. DTG</a>.</p>
  </div>
</section>
"""
    script = f"""<script>window.MEADOW_QUIZ = {json.dumps(data)};</script>
<script src="js/quiz.js?v={B.ASSET_V}"></script>
"""
    title = "Stitch It or Print It? Embroidery vs. Screen Printing Quiz | Meadow Prints"
    desc = "Not sure whether to embroider or screen print your logo? Answer six quick questions and get a straight recommendation, then a free quote."
    html = B.page(PATH, title, desc, [B.breadcrumb_ld([("Home", "index.html"), ("Method quiz", PATH)])], body, script)
    B.ROOT.joinpath(PATH).write_text(html)
    return [PATH]
