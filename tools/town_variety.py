"""Per-town variety for the service-area pages.

Every town page used to share one template with only the name swapped, which reads to Google as
near-duplicate "doorway" pages. This module reads what each town actually orders (the bullets in
TOWNS) and builds the page around it: a different focus, headline, section order, delivery details,
FAQs, featured photo, related links and guide. Everything said here is either a real shop policy
(see shipping.html / how-it-works) or general product guidance - no invented customers or jobs.
"""
import re

# ------------------------------------------------------------------ town profile
PROFILE_WORDS = {
    "trades": ["hi-vis", "work shirt", "work tee", "crew", "contractor", "warehouse", "port", "trades",
               "construction", "landscap", "logistics", "trucking", "industrial", "marine", "farm",
               "utility", "renovation", "distribution", "job site", "workwear"],
    "shore": ["beach", "boardwalk", "surf", "summer", "shore", "marina", "boat", "tourist", "seasonal",
              "lake", "bay", "rental", "vacation", "fishing", "lbi"],
    "schools": ["school", "spirit", "booster", "team", "league", "athletic", "club", "pto", "youth",
                "greek", "student", "college", "university", "rec ", "travel", "coach", "camp"],
    "office": ["office", "professional", "corporate", "firm", "real estate", "company staff", "healthcare",
               "medical", "hospital", "startup", "trade-show", "property manag", "financial", "law",
               "polos and jackets", "quarter-zip", "country club", "golf"],
    "hospitality": ["restaurant", "bar", "cafe", "café", "salon", "boutique", "retail", "shop",
                    "brewer", "hotel", "bakery", "deli", "gym", "fitness", "studio", "winer"],
    "events": ["event", "5k", "fundraiser", "festival", "charity", "reunion", " run", "wedding",
               "bachelor", "parade", "family", "crawl", "tournament", "walk"],
}


def profile(intro, orders):
    """Rank the six focus areas for a town from its order bullets (weighted by position) and intro."""
    score = {k: 0.0 for k in PROFILE_WORDS}
    for pos, line in enumerate(orders):
        low = f" {line.lower()} "
        for k, words in PROFILE_WORDS.items():
            if any(w in low for w in words):
                score[k] += 4 - pos * 0.7
    low = f" {intro.lower()} "
    for k, words in PROFILE_WORDS.items():
        score[k] += 0.6 * sum(w in low for w in words)
    order = sorted(score, key=lambda k: (-score[k], list(PROFILE_WORDS).index(k)))
    return order


# ------------------------------------------------------------------ per-focus copy
# Headline, meta phrase, photo keywords, feature block, best guide and two FAQ options per focus.
FOCUS = {
    "trades": dict(
        h1="Work Shirts, Hi-Vis &amp; Embroidered Crew Apparel in {name}, {st}",
        title="Work Shirts, Hi-Vis &amp; Crew Uniforms in {name}, {st}",
        meta="Bulk work shirts, hi-vis safety apparel and embroidered crew uniforms for {name}, {st} contractors and crews",
        photo=["hi-vis", "safety", "vest", "softshell", "quilted", "carhartt", "camo"],
        eyebrow="Crews &amp; trades",
        head="Built for {name} crews",
        text=("Crews need shirts that survive a full day and a lot of washes. Most of our work orders are a printed "
              "tee for the whole crew plus an embroidered hoodie, jacket or hat for colder months, and your logo stays "
              "on file so a new hire's shirts are one email away."),
        links=[("Work apparel by trade", "work-apparel"), ("Hi-vis &amp; safety apparel", "hi-vis-safety-apparel"),
               ("Bulk t-shirts", "bulk-t-shirts"), ("Jackets", "products/jackets"), ("Hats &amp; caps", "products/hats")],
        chips="work",
        guide=("Choosing work shirts for a crew", "guides/company-work-shirts-guide"),
        faqs=[
            ("Can you put our logo on ANSI hi-vis gear for {name} crews?",
             "Yes. We decorate ANSI Class 2 vests and Class 3 hoodies, sweatshirts and jackets. The class rating is "
             "certified by the garment's manufacturer and printed on its label, and we only sell an item as Class 2 or "
             "Class 3 when the manufacturer certifies it. Check your job site's requirements before you pick a class. "
             "See <a href=\"hi-vis-safety-apparel\">hi-vis &amp; safety apparel</a>."),
            ("How do reorders work when we hire in {name}?",
             "We keep your logo and the details of your last order on file, so adding shirts for a new hire is a short "
             "email or call. Small add-on orders are usually easiest as embroidery or DTG, since screen printing is most "
             "cost-effective at 12 pieces and up."),
        ]),
    "shore": dict(
        h1="Custom Shirts, Hats &amp; Embroidery for {name}, {st}",
        title="Custom Shirts, Hats &amp; Embroidery in {name}, {st}",
        meta="Custom tees, hats, sun hoodies and embroidery for {name}, {st} shops, rentals, events and summer staff",
        photo=["sun hoodie", "trucker", "tank", "snapback", "flag"],
        eyebrow="Shore season",
        head="Ready before the season starts",
        text=("Summer staff, beach events and shop merch all land in the same few weeks, so the shore towns we work with "
              "order early. Lightweight tees, tanks, sun hoodies and trucker hats are the usual mix, and screen printing "
              "keeps the per-piece cost down on retail runs."),
        links=[("Custom t-shirts", "custom-t-shirts"), ("Hats &amp; caps", "products/hats"),
               ("Hoodies &amp; sun hoodies", "products/hoodies"), ("Event shirts", "event-shirts"),
               ("Order timeline guide", "guides/custom-shirt-order-timeline")],
        guide=("How long a custom shirt order takes", "guides/custom-shirt-order-timeline"),
        faqs=[
            ("When should {name} businesses order for summer?",
             "Give yourself time for the proof, about two weeks of production after you approve it, and shipping or "
             "delivery. Ordering in early spring keeps you clear of the busiest weeks. Rush production may be available "
             "if you're tight on time."),
            ("Can we sell the shirts we order in our {name} shop?",
             "Yes. Plenty of customers order merch to resell. Screen printing is usually the best value for retail runs "
             "of a few dozen or more, and we can help you pick blanks that hold up and look good on a shelf."),
        ]),
    "schools": dict(
        h1="Team Uniforms, Spirit Wear &amp; Club Shirts in {name}, {st}",
        title="Team Uniforms, Spirit Wear &amp; Club Shirts in {name}, {st}",
        meta="Team uniforms, school spirit wear, club shirts and booster merch for {name}, {st} schools and leagues",
        photo=["team", "athletic", "backpack", "beanie", "crewneck"],
        eyebrow="Teams, schools &amp; clubs",
        head="Spirit wear and uniforms for {name} groups",
        text=("Team and school orders come with a lot of sizes, a lot of names and a hard date. We help you collect sizes, "
              "match your colors, and add names and numbers, and the proof shows exactly where everything goes before "
              "anything is printed."),
        links=[("Team uniforms", "team-uniforms"), ("School spirit wear", "school-spirit-wear"),
               ("Fundraiser shirts", "fundraiser-shirts"), ("Sports teams", "use-cases/sports"),
               ("Schools &amp; clubs", "use-cases/schools")],
        guide=("How to order shirt sizes for a group", "guides/how-to-order-shirt-sizes-for-a-group"),
        faqs=[
            ("Can you add names and numbers for a {name} team?",
             "Yes. Send us a roster with each player's name, number and size and we'll show them on your proof. "
             "See <a href=\"team-uniforms\">team uniforms</a> for the styles teams usually pick."),
            ("How do we collect sizes for a whole {name} school or club?",
             "Most groups send a simple form or sign-up sheet and give us the totals by size. Our "
             "<a href=\"guides/how-to-order-shirt-sizes-for-a-group\">group sizing guide</a> walks through how to do it "
             "and how many extras to order."),
        ]),
    "office": dict(
        h1="Embroidered Polos, Jackets &amp; Company Apparel in {name}, {st}",
        title="Embroidered Polos &amp; Company Apparel in {name}, {st}",
        meta="Embroidered polos, quarter-zips, jackets and company apparel for {name}, {st} offices and professional teams",
        photo=["polo", "quarter-zip", "softshell", "vest", "jacket"],
        eyebrow="Offices &amp; professional teams",
        head="Company apparel that looks sharp in {name}",
        text=("For offices and client-facing teams, embroidery is usually the right call: a stitched left-chest logo on a "
              "polo, quarter-zip or jacket looks clean and lasts. We digitize your logo for thread and show you the "
              "stitched proof before the run."),
        links=[("Custom embroidery", "embroidery"), ("Polos", "products/polos"), ("Jackets", "products/jackets"),
               ("Woven shirts", "products/woven-shirts"), ("For businesses", "use-cases/businesses")],
        guide=("How to prepare your logo for embroidery", "guides/how-to-prepare-your-logo-for-embroidery"),
        faqs=[
            ("Will our logo work as embroidery?",
             "Most logos do. Very small text and fine detail can be simplified for thread, and we'll flag anything that "
             "won't stitch cleanly before you approve the proof. Our "
             "<a href=\"guides/how-to-prepare-your-logo-for-embroidery\">logo prep guide</a> covers what to send."),
            ("Can {name} staff order different styles with the same logo?",
             "Yes. A lot of companies pick a polo, a quarter-zip and a jacket and let staff choose. We keep the logo on "
             "file so every piece matches, and reorders don't start from scratch."),
        ]),
    "hospitality": dict(
        h1="Staff Shirts, Aprons &amp; Hats for {name}, {st} Businesses",
        title="Staff Shirts, Aprons &amp; Hats in {name}, {st}",
        meta="Staff tees, aprons, hats and branded merch for {name}, {st} restaurants, bars, shops and studios",
        photo=["apron", "cap", "v-neck", "left-chest", "tee"],
        eyebrow="Restaurants, shops &amp; studios",
        head="Staff gear for {name} storefronts",
        text=("Front-of-house staff need something comfortable that still looks branded. The usual setup is a soft tee or "
              "polo with a left-chest logo, an embroidered hat or apron for the kitchen, and a few extra pieces to sell "
              "at the counter."),
        links=[("Aprons &amp; promo", "products/promo"), ("Hats &amp; caps", "products/hats"),
               ("T-shirts", "products/t-shirts"), ("Polos", "products/polos"), ("For businesses", "use-cases/businesses")],
        guide=("Screen printing vs embroidery vs DTG", "guides/screen-printing-vs-embroidery-vs-dtg"),
        faqs=[
            ("What holds up best for {name} restaurant and bar staff?",
             "Embroidery holds up best on aprons, hats and polos that get washed constantly. For tees, a quality "
             "screen print lasts a long time. Our <a href=\"guides/screen-printing-vs-embroidery-vs-dtg\">method "
             "guide</a> compares the options."),
            ("Can we order a small batch for a new {name} hire?",
             "Yes. Many products have no minimum, and we keep your logo on file, so a couple of extra shirts or an apron "
             "for a new hire is a quick reorder."),
        ]),
    "events": dict(
        h1="Event Shirts, Fundraiser Tees &amp; Custom Apparel in {name}, {st}",
        title="Event &amp; Fundraiser Shirts in {name}, {st}",
        meta="Event shirts, 5K and fundraiser tees, reunion and party shirts for {name}, {st} organizers",
        photo=["tee run", "back-print", "screen-printed", "folded", "statement"],
        eyebrow="Events &amp; fundraisers",
        head="Shirts for {name} events, on your date",
        text=("Event shirts are all about the date. Tell us when you need them in hand and we'll plan the proof, "
              "production and delivery around it. If we accept a deadline when we quote, we deliver on time or make it "
              "right."),
        links=[("Event shirts", "event-shirts"), ("Fundraiser shirts", "fundraiser-shirts"),
               ("Bulk t-shirts", "bulk-t-shirts"), ("For events", "use-cases/events"),
               ("What custom shirts cost", "guides/how-much-do-custom-shirts-cost")],
        guide=("How much custom shirts cost", "guides/how-much-do-custom-shirts-cost"),
        faqs=[
            ("How far ahead should we order shirts for a {name} event?",
             "Plan on about two weeks of production after you approve the proof, plus delivery time. Rush production "
             "may be available. Tell us your event date on the <a href=\"quote\">quote form</a> and we'll tell you "
             "honestly whether it works."),
            ("Can sponsor logos go on the back of {name} event shirts?",
             "Yes. A sponsor block on the back is common for 5Ks and fundraisers. Send each logo and we'll lay them out "
             "on your proof. More colors can raise the price on screen printing, so we'll show you options."),
        ]),
}


# ------------------------------------------------------------------ delivery by distance
def delivery(name, st, county, region):
    """What actually happens after production, based on where the town is (real policy only)."""
    if county == "Monmouth County":
        return ("tier1", f"Local delivery or free pickup in {name}",
                f"{name} is in Monmouth County, which is home base for us. When your order is ready you can pick it up "
                f"for free, or we can drop it off and confirm a time with you first.",
                (f"Do you deliver to {name}?",
                 f"Yes. Local delivery is available around Monmouth County, including {name}, and we'll confirm the "
                 f"drop-off time with you. Local pickup is also free. Details are on our "
                 f"<a href=\"shipping\">shipping &amp; delivery</a> page."))
    if county in ("Ocean County", "Middlesex County"):
        return ("tier2", f"Getting your order to {name}",
                f"{name} is in {county}, next door to our Monmouth County shop. Most customers here pick up for free or "
                f"have the order shipped, and you can ask about local delivery when you quote.",
                (f"Can I pick up my order instead of having it shipped to {name}?",
                 f"Yes. Local pickup is free, and plenty of {county} customers use it. If pickup doesn't work, we ship, "
                 f"or ask about local delivery when you quote. See <a href=\"shipping\">shipping &amp; delivery</a>."))
    if st == "NJ":
        return ("tier3", f"Shipping to {name}",
                f"We're a New Jersey shop based in Monmouth County, and we ship finished orders to {name} and the rest "
                f"of {region}. Production time doesn't include shipping, so tell us your in-hand date up front.",
                (f"How long does shipping to {name} take?",
                 "Once a package ships, the carrier sets the delivery date. Production is about two weeks after proof "
                 "approval and doesn't include shipping time, so give us your in-hand date when you quote and we'll plan "
                 "backward from it."))
    return ("tier4", f"Shipping to {name}, {st}",
            f"We're based in Monmouth County, New Jersey and ship finished orders to {name} and across {region}. "
            f"Everything is quoted, proofed and approved online, so you never need to come in.",
            (f"Do I have to visit the shop to order for {name}?",
             "No. You send your logo or idea through the quote form, approve a digital proof, and we ship the finished "
             "order to you. If a package arrives damaged or doesn't arrive, contact us within 7 days of the expected "
             "delivery date and we'll handle the carrier claim."))


# ------------------------------------------------------------------ helpers
def pick_photo(photos, keys, i):
    hits = [p for p in photos if any(k in p[1].lower() for k in keys)] or photos
    return hits[i % len(hits)]


SERVICE_ORDER = {
    "trades": ["Custom Embroidery", "Hoodies &amp; Outerwear", "Screen Printing", "Hats &amp; Caps"],
    "shore": ["Custom T-Shirts", "Hats &amp; Caps", "Screen Printing", "Hoodies &amp; Outerwear"],
    "schools": ["Team &amp; Spirit Wear", "Screen Printing", "Hoodies &amp; Outerwear", "Custom T-Shirts"],
    "office": ["Custom Embroidery", "Hoodies &amp; Outerwear", "Hats &amp; Caps", "Custom T-Shirts"],
    "hospitality": ["Custom T-Shirts", "Hats &amp; Caps", "Custom Embroidery", "Screen Printing"],
    "events": ["Screen Printing", "Custom T-Shirts", "Hoodies &amp; Outerwear", "Team &amp; Spirit Wear"],
}


def lead_word(name):
    return name.split(" & ")[0]


# Alternate headings and paragraphs so towns that share a focus still read differently.
ALT = {
    "trades": (
        ["Gear for {name} job sites", "Uniforms for {name} contractors &amp; crews", "Work apparel that lasts in {name}"],
        ["The usual crew package is simple: a durable tee in a safety or company color, a heavier hoodie or jacket for "
         "winter, and a hat. We print or stitch your logo the same way every time, so the crew looks consistent.",
         "If your crew works near traffic or equipment, start with hi-vis. If not, a dark heather tee and an embroidered "
         "softshell or quilted jacket hide wear well. Either way we keep your logo on file for fast reorders.",
         "Carhartt, Port Authority and other workwear brands all decorate well. We'll suggest pieces that match how hard "
         "your crew is on clothes and what you want to spend per person."]),
    "schools": (
        ["Gear for {name} teams and schools", "{name} spirit wear, done right", "Outfitting {name} clubs and leagues"],
        ["Booster clubs and PTOs often run a spirit wear store a few times a year. We can help you pick a small menu of "
         "items, like a tee, a hoodie and a hat, that covers most families without getting complicated.",
         "For leagues and travel teams, the key is getting sizes and numbers right the first time. Send a roster and "
         "we'll check it against the proof before anything goes on a shirt.",
         "Clubs and student groups usually want a hoodie or tee with a design they actually like wearing. Free design "
         "help is included, so you don't need finished artwork to start."]),
    "hospitality": (
        ["Branded gear for {name} businesses", "Making {name} staff look the part", "{name} shop and staff apparel"],
        ["A soft tee for staff and a hat or tote to sell at the register is a common pairing. Embroidered pieces tend to "
         "outlast printed ones on items that get washed every day.",
         "Salons, gyms and studios often want something staff and regulars both wear. Neutral colors with a small chest "
         "logo sell better than loud designs."]),
    "office": (
        ["Professional apparel for {name} teams", "{name} company polos and jackets", "Outfitting {name} offices"],
        ["Quarter-zips and softshell jackets are the most requested pieces for client-facing teams, with polos close "
         "behind. A matching embroidered hat or bag works well as a client gift.",
         "For trade shows and company events, matching polos or quarter-zips make a team easy to spot. We'll keep your "
         "logo on file so new staff match the rest of the team."]),
    "shore": (
        ["{name} merch for the summer crowd", "Shirts and hats for {name}"],
        ["Rental shops, marinas and seasonal businesses usually want staff shirts and something to sell. Sun hoodies and "
         "lightweight tanks are popular for anyone working outside all day.",
         "Beach events, regattas and summer leagues tend to come together fast. Getting your design and sizes in early "
         "gives you room for the proof and production."]),
}


def focus_copy(key, seed, name, st):
    """Heading and paragraph for a town, rotating through the alternates."""
    F = FOCUS[key]
    heads, texts = ALT.get(key, ([], []))
    heads, texts = [F["head"]] + heads, [F["text"]] + texts
    return heads[seed % len(heads)].format(name=name, st=st), texts[(seed // 7) % len(texts)]
