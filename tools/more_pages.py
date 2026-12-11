"""Hi-vis safety apparel plus team, school, fundraiser and event landing pages. Called from build_seo.py."""

# path, nav label, title, description, eyebrow, h1, lead, list heading, list items, photo, photo alt,
# featured heading, featured styles, faqs, cta heading
PAGES = [
    ("hi-vis-safety-apparel.html", "Hi-Vis Safety Apparel",
     "Custom Hi-Vis Shirts & Safety Vests with Logo | Monmouth County, NJ",
     "Custom hi-vis shirts, ANSI Class 2 and Class 3 safety vests, hoodies and jackets with your company logo. Bulk crew orders in Monmouth County, NJ.",
     "Hi-vis & safety apparel",
     "Hi-vis safety apparel with your logo",
     "Crews working near traffic, equipment and loading docks need to be seen. We decorate ANSI-rated hi-vis vests, hoodies and jackets from Carhartt and Port Authority, plus enhanced-visibility caps and bright safety-color tees, with your company logo - in the quantities a crew needs.",
     "What's available",
     ["ANSI Class 2 vests for crews working near traffic",
      "ANSI Class 3 hoodies, sweatshirts, jackets and parkas for the highest visibility",
      "Enhanced-visibility caps and jackets with reflective taping",
      "Safety-green and safety-orange tees for everyday crew wear"],
     "IMG_8845", "Hi-vis safety shirts printed with a company logo by Meadow Prints &amp; Embroidery",
     "Hi-vis gear we decorate",
     ["CT106171", "CT104987", "CT104988", "CT106694", "CT106693", "J799S", "SRJ754", "J754R", "C836", "C804", "C806"],
     [("What's the difference between ANSI Class 2 and Class 3?",
       "Both are high-visibility ratings under the ANSI/ISEA 107 standard. Class 3 garments carry more fluorescent and reflective material - including on the sleeves - for the highest visibility. Check your job site or employer requirements to see which class you need."),
      ("Will printing or embroidering a logo affect the safety rating?",
       "We keep logos off the reflective striping and place them on the chest or another solid panel. If your safety program has specific rules for decoration, tell us on your quote and we'll plan around them."),
      ("Who certifies the ANSI rating?",
       "The ANSI/ISEA 107 class is certified by the garment's manufacturer, and it's printed on the label inside each garment. We only sell hi-vis items as Class 2 or Class 3 when the manufacturer certifies them that way, and we keep decoration off the reflective tape. Always confirm the class on the label meets your job site's requirements."),
      ("Can you add our logo to safety vests in bulk?",
       "Yes. Hi-vis vests, hoodies and jackets can be ordered in crew quantities with your logo, and we keep the file on hand for reorders."),
      ("Do you have hi-vis caps?",
       "Yes. Port Authority enhanced-visibility caps in safety yellow and orange take embroidered logos.")],
     "Get your crew seen"),
    ("team-uniforms.html", "Team Uniforms",
     "Custom Team Uniforms & Jerseys | Monmouth County, NJ | Meadow Prints",
     "Custom team uniforms, jerseys, warmups and fan gear with names and numbers for rec leagues, travel teams and schools in Monmouth County, NJ.",
     "Team uniforms",
     "Custom team uniforms & fan gear",
     "From rec leagues to travel teams, we make jerseys, practice shirts, warmups, hoodies and fan gear with names and numbers. Everything comes with a free proof, youth and adult sizes can go in one order, and parents can order matching fan shirts.",
     "What teams order",
     ["Performance jerseys and practice tees with names and numbers",
      "Warmup hoodies, quarter-zips and shorts",
      "Coach polos and caps",
      "Fan and parent shirts in team colors"],
     "IMG_9689", "Full team merch set made by Meadow Prints &amp; Embroidery",
     "Popular team gear",
     ["ST350", "YST350", "ST307", "ST310", "F244", "PC78H", "18500B", "C112"],
     [("Can you add names and numbers?",
       "Yes. Send us a roster with names, numbers and sizes and we'll put them on jerseys, shirts and hoodies."),
      ("Can youth and adult sizes go in one order?",
       "Yes. Mix youth and adult sizes freely in one team order."),
      ("How long does a team order take?",
       "About two weeks after you approve your proof, with rush production available in as few as 3 business days. Tell us your first game date when you request a quote."),
      ("Do you do fan shirts for parents?",
       "Yes. Fan and parent shirts in team colors are a popular add-on to team orders.")],
     "Suit up your team"),
    ("school-spirit-wear.html", "School Spirit Wear",
     "Custom School Spirit Wear & Club Shirts | Monmouth County, NJ",
     "Custom school spirit wear, club shirts, class tees, PTA merch and staff apparel for schools across Monmouth County, NJ. Free design help and proofs.",
     "Schools & clubs",
     "School spirit wear & club shirts",
     "Class shirts, club tees, spirit wear, PTA merch and staff apparel - organized, on-brand and easy to collect orders for. We help with the design, send a free proof and handle youth through adult sizes in one order.",
     "What schools order",
     ["Spirit wear tees, hoodies and crewnecks",
      "Club, team and class shirts",
      "PTA and booster-club merch",
      "Staff polos and quarter-zips"],
     "IMG_9175", "Embroidered school backpacks by Meadow Prints &amp; Embroidery",
     "Popular spirit wear",
     ["PC54Y", "5000B", "PC54", "BC3001", "18500B", "PC78H", "1717", "STC15"],
     [("Can you help design our spirit wear?",
       "Yes. Send us your school logo or a rough idea and we'll create a mockup at no cost."),
      ("Do you offer special rates for schools?",
       "Yes. We offer special rates for schools, nonprofits and fundraisers - just mention it on your quote request."),
      ("Can we order youth and adult sizes together?",
       "Yes. Youth and adult sizes can go in one order, and you can mix garment styles too."),
      ("Can staff get embroidered polos?",
       "Yes. Embroidered polos and quarter-zips for teachers and staff are a popular part of school orders.")],
     "Show your school spirit"),
    ("fundraiser-shirts.html", "Fundraiser Shirts",
     "Custom Fundraiser T-Shirts for Nonprofits & Causes | Monmouth County, NJ",
     "Custom fundraiser t-shirts and hoodies for nonprofits, schools, fire companies and causes in Monmouth County, NJ. Special nonprofit rates and free design help.",
     "Fundraisers & nonprofits",
     "Fundraiser shirts for your cause",
     "Raising money for a team, a school, a fire company or a cause? You place the order and we print and stitch it. We help with the design, send a free proof, and offer special rates for nonprofits and fundraisers.",
     "What groups order",
     ["Fundraiser tees and hoodies to sell or give to donors",
      "Walk, run and memorial event shirts",
      "Volunteer shirts for event day",
      "Hats and totes for raffles and giveaways"],
     "IMG_0835", "Screen-printed fundraiser t-shirts by Meadow Prints &amp; Embroidery",
     "Popular fundraiser items",
     ["PC54", "5000", "BC3001", "1717", "PC78H", "18500", "C112", "BG85"],
     [("Do you offer nonprofit pricing?",
       "Yes. We offer special rates for schools, nonprofits and fundraisers - mention it when you request a quote."),
      ("Can you help with the design?",
       "Yes. Send us your logo or idea and we'll mock it up for free before anything is printed."),
      ("How does ordering work for a fundraiser?",
       "You place one order with the sizes you need and we print and deliver it. Tell us your event date and we'll plan the timeline around it.")],
     "Support your cause"),
    ("event-shirts.html", "Event Shirts",
     "Custom Event, Reunion & Party Shirts | Monmouth County, NJ | Meadow Prints",
     "Custom shirts for family reunions, 5Ks, weddings, bachelorette trips, birthdays and company events in Monmouth County, NJ. Free design help and proof.",
     "Events & groups",
     "Custom shirts for events & get-togethers",
     "Family reunions, 5Ks, bachelorette weekends, birthdays, company outings and beach weeks - matching shirts make every photo better. Order as few or as many as you need, mix sizes and styles, and get a free proof first.",
     "What people order",
     ["Family reunion and beach-week shirts",
      "5K, walk and charity race shirts",
      "Bachelorette, wedding party and birthday shirts",
      "Company picnic and outing apparel"],
     "IMG_9817", "Two-color custom event t-shirts by Meadow Prints &amp; Embroidery",
     "Popular event shirts",
     ["BC3001", "1717", "NL3600", "DT6000", "PC54", "6014", "1566", "C112"],
     [("Is there a minimum for event shirts?",
       "Many products have no minimum, so small groups can order just what they need. Screen printing is most cost-effective at 12 shirts and up."),
      ("Can you design our event shirt?",
       "Yes. Send us the event name, date and any ideas and we'll create a free mockup."),
      ("Can you deliver by our event date?",
       "Tell us your date when you request a quote. Standard turnaround is about two weeks after proof approval, and rush production is available in as few as 3 business days.")],
     "Make your event one to remember"),
]


def build(B):
    import catalog_pages as C
    from work_pages import featured
    products = C.load_products(B.ROOT)
    by_style = {p.get("style"): p for p in products if p.get("style")}
    paths = []
    for (path, label, title, desc, eyebrow, h1, lead, list_h, items, photo, photo_alt,
         feat_h, styles, faqs, cta_h) in PAGES:
        schemas = [
            B.service_ld(h1, path, {"@type": "AdministrativeArea", "name": "Monmouth County, New Jersey"}, desc),
            B.breadcrumb_ld([("Home", "index.html"), (label, path)]),
            B.faq_ld([(q, B.strip_tags(a)) for q, a in faqs]),
        ]
        lis = "".join(f"\n        <li>{B.esc(i)}</li>" for i in items)
        others = "".join(f'\n      <a class="chip" href="{B.href(p[0])}">{B.esc(p[1])}</a>' for p in PAGES if p[0] != path)
        body = f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="/">Home</a> / {B.esc(label)}</div>
    <span class="eyebrow">{B.esc(eyebrow)}</span>
    <h1>{B.esc(h1)}</h1>
    <p class="lead" style="max-width:68ch">{B.esc(lead)}</p>
    <div class="hero-cta">
      <a class="btn btn-primary btn-lg" href="quote">Get a Free Quote</a>
      <a class="btn btn-outline btn-lg" href="tel:+17327636078">Call (732) 763-6078</a>
    </div>
  </div>
</section>

<section class="container split">
  <div class="reveal">
    <span class="eyebrow">{B.esc(list_h)}</span>
    <h2>{B.esc(list_h)}</h2>
    <ul class="checklist mt2">{lis}
    </ul>
    <div class="hero-cta"><a class="btn btn-primary" href="quote">Get a Quote</a><a class="btn btn-outline" href="gallery">See Our Work</a></div>
  </div>
  <div class="card reveal" style="padding:0;overflow:hidden"><img src="images/products/{photo}.jpg?v=8" alt="{photo_alt}" loading="lazy" style="width:100%;height:100%;object-fit:cover;display:block;aspect-ratio:4/3"></div>
</section>

<section class="band-cream">
  <div class="container">
    <div class="center" style="max-width:660px;margin:0 auto 36px">
      <span class="eyebrow">Popular picks</span>
      <h2>{B.esc(feat_h)}</h2>
      <p class="lead">Every item can be printed or embroidered. <a href="products">Browse 2,100+ more styles</a>.</p>
    </div>
    <div class="grid g4">{featured(B, by_style, styles)}
    </div>
  </div>
</section>

<section>
  <div class="container" style="max-width:820px">
    <h2 style="margin-bottom:20px">{B.esc(label)} FAQ</h2>
    {B.accordion(faqs)}
  </div>
</section>

<section class="band-cream">
  <div class="container center">
    <span class="eyebrow">More ways we help</span>
    <h2>Custom apparel for every group</h2>
    <div class="chip-row mt3" style="justify-content:center">{others}
      <a class="chip" href="work-apparel">Work Apparel</a>
      <a class="chip" href="bulk-t-shirts">Bulk T-Shirts</a>
    </div>
  </div>
</section>
{B.cta(cta_h, "Send us your idea and quantity and we'll reply within one business day with a quote and a free proof.")}"""
        B.ROOT.joinpath(path).write_text(B.page(path, title, desc, schemas, body))
        paths.append(path)
    return paths
