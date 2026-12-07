"""Guides: in-depth buying guides that build topical authority. Called from build_seo.py.

Each guide answers one main question plus the follow-up questions people (and AI search) ask
around it, links to the service, product and town pages it relates to, and gets Article + FAQ schema.
A "Related guides" block is also injected into the service pages each guide supports, so every
guide is linked from the pages that rank for its topic (hub and spoke).

To add a guide: append to GUIDES and re-run tools/build_seo.py.
"""
import re
import shutil

UPDATED = "2026-12-06"
UPDATED_TEXT = "December 6, 2026"

# Topic clusters, in the order they appear on the hub
CLUSTERS = [
    ("methods", "Decoration methods", "How screen printing, embroidery and DTG work, and which one fits your design."),
    ("ordering", "Planning an order", "Pricing, sizing and timing, so your order shows up right and on time."),
    ("workwear", "Work apparel & safety", "Outfitting crews: what to buy, how to decorate it and what the safety rules say."),
]

# slug, cluster, nav title, SEO title, meta description, h1, quick answer (html), sections [(h2, html)],
# faqs [(q, a)], related site pages [(label, href)], pages to show this guide on, featured product styles
GUIDES = [
    ("screen-printing-vs-embroidery-vs-dtg", "methods",
     "Screen printing vs embroidery vs DTG",
     "Screen Printing vs Embroidery vs DTG: Which Should You Choose?",
     "Screen printing, embroidery or DTG? Compare cost, look, durability, minimums and best uses so you pick the right decoration method for your shirts, polos or hats.",
     "Screen printing vs embroidery vs DTG: which should you choose?",
     "Choose <strong>screen printing</strong> for 12 or more shirts with a design of a few solid colors. Choose <strong>embroidery</strong> for logos on polos, hats and jackets where you want a premium, long-lasting look. Choose <strong>DTG (direct-to-garment)</strong> for small runs or full-color, photo-style artwork on cotton. Many orders use more than one: printed tees for the crew and embroidered polos for the office.",
     [("The short version",
       """<div class="table-wrap"><table class="guide-table">
<thead><tr><th></th><th>Screen printing</th><th>Embroidery</th><th>DTG</th></tr></thead>
<tbody>
<tr><th>Best quantity</th><td>12+ pieces; cost per piece drops as quantity rises</td><td>Any quantity; no minimum on many items</td><td>1 to a few dozen pieces</td></tr>
<tr><th>Best artwork</th><td>Bold logos and designs with a few solid colors</td><td>Simple logos and text; no photos or gradients</td><td>Full color, photos, gradients, fine detail</td></tr>
<tr><th>Best garments</th><td>Tees, hoodies, tanks, many bags and performance fabrics</td><td>Polos, caps, jackets, fleece, bags, work shirts</td><td>100% cotton or high-cotton tees and hoodies</td></tr>
<tr><th>Look &amp; feel</th><td>Vivid, opaque ink that sits on the fabric</td><td>Raised, textured thread; reads as premium</td><td>Soft, printed into the fibers</td></tr>
<tr><th>Durability</th><td>Excellent; holds up to heavy wear and washing</td><td>Excellent; thread won't crack, peel or fade</td><td>Good; best with gentle washing</td></tr>
<tr><th>What drives price</th><td>Number of ink colors and print locations</td><td>Stitch count (size and density of the logo)</td><td>Print size and garment color</td></tr>
</tbody></table></div>"""),
      ("How screen printing works and when it wins",
       """<p>Screen printing pushes ink through a fine mesh screen onto the garment. Every ink color in your design needs its own screen, which is why setup is the same whether you print 12 shirts or 500. That setup is spread across the order, so the more pieces you print, the less each one costs.</p>
<p>It is the right call when you have <a href="bulk-t-shirts">a bulk order of tees</a>, a design with a handful of solid colors, and shirts that need to survive job sites, practices or a season of washing. It is the most common choice for <a href="event-shirts">event shirts</a>, <a href="team-uniforms">team gear</a> and <a href="work-apparel">crew shirts</a>.</p>
<p>Where it struggles: tiny runs of one or two shirts, and photo-realistic art with many colors or soft gradients. Each extra color adds a screen, so a 6-color design costs more to set up than a 1-color design.</p>"""),
      ("How embroidery works and when it wins",
       """<p>Embroidery stitches your design with thread. Before anything is stitched, your logo is "digitized": converted into a stitch file that tells the machine where every stitch goes. We do that for free and keep the file, so reorders match exactly.</p>
<p>Embroidery is the standard for logos on <a href="products/polos">polos</a>, <a href="products/hats">caps</a>, <a href="products/jackets">jackets</a>, fleece and bags. It looks professional, it is very durable, and it works on heavy and textured fabrics that ink does not like. Price is driven by stitch count: a small left-chest logo costs less than a full jacket back.</p>
<p>Where it struggles: very small text, thin lines, photos and color gradients. See our guide on <a href="guides/how-to-prepare-your-logo-for-embroidery">preparing your logo for embroidery</a> for the details.</p>"""),
      ("How DTG works and when it wins",
       """<p>Direct-to-garment printing works like an inkjet printer for shirts. It prints the full design in one pass, so there are no screens and no extra cost per color. That makes it ideal for one-offs, small runs, samples and artwork with photos or lots of colors.</p>
<p>DTG works best on 100% cotton or high-cotton blends. On dark shirts the printer lays down a white base first so the colors stay bright. For large orders of a simple design, screen printing is usually more cost-effective.</p>"""),
      ("Which method for which job",
       """<ul>
<li><strong>Crew tees for a contractor:</strong> screen printing. Bold logo, big quantity, heavy wear.</li>
<li><strong>Office or sales polos:</strong> embroidery on the left chest.</li>
<li><strong>Company hats:</strong> embroidery on the front panel.</li>
<li><strong>Hi-vis shirts and vests:</strong> screen printing or embroidery on a solid panel, kept off the reflective tape. See <a href="guides/ansi-hi-vis-class-2-vs-class-3">ANSI Class 2 vs Class 3</a>.</li>
<li><strong>Family reunion shirts with a photo:</strong> DTG.</li>
<li><strong>Team jerseys with names and numbers:</strong> screen printing or heat-applied names and numbers.</li>
<li><strong>A dozen shirts for a one-time event:</strong> screen printing if the design is 1 to 3 colors, DTG if it is full color.</li>
</ul>
<p>Not sure? Send the design and quantity on a <a href="quote">free quote request</a>. We are method-agnostic and will recommend what looks best for your budget.</p>"""),
      ],
     [("Is embroidery more expensive than screen printing?",
       "Per piece it often is, especially at higher quantities, because embroidery is priced by stitch count and takes longer per garment. For small orders and premium items like polos, hats and jackets, embroidery is usually the better value because it has no per-color setup and lasts for years."),
      ("Which lasts longer, screen printing or embroidery?",
       "Both are very durable. Embroidery thread does not crack, peel or fade. A quality screen print holds up to heavy wear and many washes. DTG is durable too but lasts longest with gentle washing."),
      ("Can I mix screen printing and embroidery in one order?",
       "Yes. A common combination is screen-printed tees for the crew and embroidered polos, jackets or hats for the office, all with the same logo. One quote can cover both."),
      ("What is the minimum for screen printing?",
       "Screen printing is most cost-effective at 12 pieces and up. For fewer pieces we usually recommend DTG or embroidery instead. Many of our products have no minimum at all."),
      ("Can you embroider a photo or a gradient?",
       "Not well. Thread cannot blend colors the way ink can. For photos and gradients, DTG printing is the better choice, or we can simplify the artwork into solid colors for embroidery.")],
     [("Screen printing", "screen-printing"), ("Embroidery", "embroidery"), ("Custom t-shirts", "custom-t-shirts"), ("How it works", "how-it-works")],
     ["screen-printing.html", "embroidery.html", "custom-t-shirts.html", "how-it-works.html", "faq.html"],
     []),

    ("how-to-prepare-your-logo-for-embroidery", "methods",
     "Preparing your logo for embroidery",
     "How to Prepare Your Logo for Embroidery (Sizes, Files & Detail)",
     "What makes a logo stitch well: file types, minimum text size, left-chest and hat sizes, thread colors and what to simplify. A practical embroidery artwork guide.",
     "How to prepare your logo for embroidery",
     "Send the cleanest version of your logo you have; a vector file (AI, EPS, SVG or PDF) is ideal, but a clear PNG or JPG works. Expect a left-chest logo to be about 3.5 to 4 inches wide and a cap front about 2 inches tall, keep text at least about 1/4 inch tall, and plan to simplify thin lines, tiny details and gradients. We digitize the logo into a stitch file for free and show you a proof before anything is stitched.",
     [("What file to send",
       """<p>Any file works to get started, but the cleaner the source, the more accurate the stitch file:</p>
<ul>
<li><strong>Best:</strong> vector files (AI, EPS, SVG or a vector PDF). Lines and letters stay sharp at any size.</li>
<li><strong>Good:</strong> a large, high-resolution PNG or JPG on a plain background.</li>
<li><strong>Workable:</strong> a screenshot, a photo of a sign or a business card. We can redraw it, it just takes an extra look.</li>
</ul>
<p>Email it to <a href="mailto:meadowprintsembroidery@gmail.com">meadowprintsembroidery@gmail.com</a> after you send your quote request. Clean-up and digitizing are free.</p>"""),
      ("Typical embroidery sizes",
       """<div class="table-wrap"><table class="guide-table">
<thead><tr><th>Placement</th><th>Typical size</th><th>Common on</th></tr></thead>
<tbody>
<tr><th>Left chest</th><td>About 3.5 to 4 in wide</td><td>Polos, work shirts, fleece, jackets</td></tr>
<tr><th>Cap front</th><td>About 2 to 2.25 in tall, up to about 4.5 in wide</td><td>Structured and trucker caps</td></tr>
<tr><th>Sleeve</th><td>About 2.5 to 3 in wide</td><td>Polos and jackets (flags, secondary logos)</td></tr>
<tr><th>Beanie cuff</th><td>About 1.75 in tall</td><td>Knit beanies and watch caps</td></tr>
<tr><th>Jacket back</th><td>Up to about 10 to 12 in wide</td><td>Jackets, hoodies, fleece</td></tr>
</tbody></table></div>
<p>These are starting points. We size each logo to the garment and show it on your proof. A wide logo will be limited by height on a cap, and a tall logo by width on a left chest, so a stacked or horizontal version of your logo can be useful.</p>"""),
      ("Details that do not stitch well",
       """<ul>
<li><strong>Very small text.</strong> Letters under about 1/4 inch tall blur together. Taglines and phone numbers inside a logo are often dropped on a left chest or cap and kept for larger placements.</li>
<li><strong>Hairline strokes.</strong> Very thin lines and outlines need to be thickened or removed.</li>
<li><strong>Gradients, shadows and photos.</strong> Thread cannot blend colors. We convert them to solid color areas.</li>
<li><strong>Too many colors.</strong> Each thread color is a change on the machine. Most logos look best with a few strong colors.</li>
<li><strong>Tiny gaps between shapes.</strong> Fine negative space fills in. We open it up when digitizing.</li>
</ul>"""),
      ("Thread colors and dark garments",
       """<p>We match thread to your brand colors as closely as the thread range allows and show the colors on your proof. On a garment the same color as part of your logo, that part disappears: navy thread on a navy polo, for example. The usual fixes are a contrasting outline, a white or light version of the logo, or a different garment color. We flag this on the proof.</p>"""),
      ("Why digitizing matters",
       """<p>Digitizing is the step that turns artwork into stitch instructions: direction, density, underlay and the order the machine sews each color. Good digitizing is the difference between a crisp logo and a puckered one. We do it in-house for free and keep the file, so every reorder, new hire shirt or added hat matches the first order.</p>"""),
      ],
     [("Do I need a vector file for embroidery?",
       "No. A vector file (AI, EPS, SVG or PDF) is ideal, but we can work from a PNG, JPG or even a photo of your logo. We clean it up and digitize it for free."),
      ("Is there a digitizing fee?",
       "No. Logo digitizing is free with your embroidery order, and we keep the stitch file on hand for fast, consistent reorders."),
      ("How small can embroidered text be?",
       "As a rule of thumb, letters should be at least about 1/4 inch tall to stay readable. Smaller text is usually removed for left-chest and cap placements and kept for larger ones."),
      ("What size is a left-chest embroidered logo?",
       "Typically about 3.5 to 4 inches wide. We recommend the best size for your logo and garment on the proof."),
      ("Will I see my logo before it is stitched?",
       "Yes. You get a digital proof, usually within 24 hours, showing size, placement and thread colors. Nothing is stitched until you approve it.")],
     [("Embroidery", "embroidery"), ("Polos", "products/polos"), ("Hats & caps", "products/hats"), ("Get a quote", "quote")],
     ["embroidery.html", "faq.html"],
     ["K500", "C112", "CT104597", "J317"]),

    ("best-t-shirts-for-screen-printing", "methods",
     "Best t-shirts for custom printing",
     "Best T-Shirts for Custom Printing: Cotton, Blends & Performance Compared",
     "Which blank tee should you print on? Compare heavy cotton, ring-spun, blend, garment-dyed and performance shirts from Gildan, Bella+Canvas, Comfort Colors, Port & Company and more.",
     "The best t-shirts for custom printing",
     "For crews and big events, a heavy cotton tee such as the <a href=\"/product/heavy-cotton-tee\">Gildan 5000</a> or <a href=\"/product/core-cotton-tee\">Port &amp; Company PC54</a> is the durable, budget-friendly pick. For a softer, retail-style fit, choose a ring-spun tee like the Bella+Canvas 3001 or Next Level 3600. For a heavyweight, vintage feel, choose <a href=\"/product/heavyweight-ring-spun-tee\">Comfort Colors 1717</a>. For sports and hot job sites, choose a polyester performance tee like the <a href=\"/product/posicharge-competitor-tee\">Sport-Tek ST350</a>.",
     [("The main types of blank tee",
       """<ul>
<li><strong>Heavy cotton (open-end) tees</strong> are thicker, sturdier and the most economical. They take bold screen prints very well and survive hard use. Ideal for work crews, events and giveaways.</li>
<li><strong>Ring-spun cotton tees</strong> use finer, softer yarn. They feel lighter and smoother, fit closer and print with crisp detail. Ideal for retail-style merch, brands and anything people will choose to wear on weekends.</li>
<li><strong>Cotton/poly blends</strong> (50/50 or similar) shrink less, wrinkle less and keep their shape. A practical middle ground for uniforms.</li>
<li><strong>Tri-blends</strong> (cotton, polyester and rayon) are the softest and drapiest, with a slightly faded print look.</li>
<li><strong>Garment-dyed tees</strong> are dyed after sewing for a broken-in, vintage color and a heavyweight hand.</li>
<li><strong>Performance (polyester) tees</strong> wick moisture and dry fast. Good for teams, runs and summer job sites; many come with UV protection.</li>
</ul>"""),
      ("Popular tees we print, compared",
       """<div class="table-wrap"><table class="guide-table">
<thead><tr><th>Style</th><th>Type</th><th>Feel</th><th>Best for</th></tr></thead>
<tbody>
<tr><th><a href="/product/heavy-cotton-tee">Gildan 5000 Heavy Cotton</a></th><td>Heavy cotton</td><td>Thick, classic, sturdy</td><td>Crew shirts, events, bulk orders on a budget</td></tr>
<tr><th><a href="/product/core-cotton-tee">Port &amp; Company PC54 Core Cotton</a></th><td>Heavy cotton</td><td>Classic, durable</td><td>Work tees, giveaways, school events</td></tr>
<tr><th><a href="/product/essential-tee">Port &amp; Company PC61 Essential</a></th><td>Heavyweight cotton</td><td>Thicker, more substantial</td><td>Work shirts that need to last</td></tr>
<tr><th><a href="/product/softstyle-tee">Gildan 64000 Softstyle</a></th><td>Ring-spun cotton</td><td>Softer, lighter, modern fit</td><td>Staff tees, events, merch on a budget</td></tr>
<tr><th>Bella+Canvas 3001</th><td>Ring-spun cotton</td><td>Soft, lightweight, retail fit</td><td>Brand merch, boutiques, anything sold</td></tr>
<tr><th>Next Level 3600</th><td>Ring-spun cotton</td><td>Soft, fitted, retail feel</td><td>Merch, events, lifestyle brands</td></tr>
<tr><th><a href="/product/heavyweight-ring-spun-tee">Comfort Colors 1717</a></th><td>Garment-dyed heavyweight</td><td>Thick, broken-in, vintage</td><td>Spirit wear, reunions, premium merch</td></tr>
<tr><th><a href="/product/core-blend-tee">Port &amp; Company PC55 Core Blend</a></th><td>50/50 blend</td><td>Lighter, holds shape</td><td>Uniforms, schools, everyday wear</td></tr>
<tr><th><a href="/product/posicharge-competitor-tee">Sport-Tek ST350 Competitor</a></th><td>100% polyester performance</td><td>Light, moisture-wicking</td><td>Teams, races, hot job sites</td></tr>
<tr><th>Carhartt CTK87 Workwear Pocket Tee</th><td>Heavyweight cotton workwear</td><td>Rugged, pocket, relaxed fit</td><td>Contractors and trades</td></tr>
</tbody></table></div>
<p>Browse every option on our <a href="products/t-shirts">t-shirts page</a>, or see all 2,100+ styles by <a href="brands">brand</a>.</p>"""),
      ("How the blank affects the print",
       """<ul>
<li><strong>Fiber content matters for DTG.</strong> DTG prints look best on 100% cotton or high-cotton shirts. Screen printing handles cotton, blends and many performance fabrics.</li>
<li><strong>Polyester needs the right ink.</strong> Performance shirts are printed with inks made for polyester so colors do not shift. Tell us if you are choosing a performance tee and we plan for it.</li>
<li><strong>Heathers and tri-blends</strong> give a slightly softer, more vintage print look because the fabric shows through a little.</li>
<li><strong>Dark shirts</strong> need a white base layer under the colors so they stay bright, which we account for in the quote.</li>
</ul>"""),
      ("How to pick in 30 seconds",
       """<ol>
<li>Is it for work or heavy use? Heavy cotton or a workwear tee.</li>
<li>Will people buy it or wear it by choice? Ring-spun or garment-dyed.</li>
<li>Will they sweat in it? Performance polyester.</li>
<li>Is budget the main driver at high quantity? Heavy cotton.</li>
</ol>
<p>Still deciding? We can send you to a couple of options at different price points on your <a href="quote">quote</a>.</p>"""),
      ],
     [("What is the best t-shirt brand for screen printing?",
       "There is no single best. Gildan and Port & Company heavy cotton tees are the durable, economical standard; Bella+Canvas and Next Level are the go-to soft ring-spun tees; Comfort Colors is the favorite garment-dyed heavyweight; Sport-Tek is the common performance choice. Pick based on how the shirt will be used."),
      ("What is the difference between ring-spun and regular cotton?",
       "Ring-spun cotton is spun into a finer, smoother yarn, so the shirt feels softer and lighter and prints crisp detail. Regular (open-end) cotton is thicker and sturdier and usually costs less."),
      ("Can you print on polyester performance shirts?",
       "Yes. We screen print performance tees with inks made for polyester. They are popular for teams, races and summer crews."),
      ("Do 2XL and larger shirts cost more?",
       "Usually, yes. Larger sizes cost more as blanks, so most suppliers and printers charge a little more for 2XL and up. Your quote shows it clearly.")],
     [("Custom t-shirts", "custom-t-shirts"), ("Bulk t-shirts", "bulk-t-shirts"), ("All t-shirts", "products/t-shirts"), ("Brands", "brands")],
     ["custom-t-shirts.html", "bulk-t-shirts.html", "screen-printing.html"],
     ["5000", "PC54", "1717", "ST350", "BC3001", "NL3600", "CTK87", "64000"]),

    ("how-much-do-custom-shirts-cost", "ordering",
     "What custom shirts cost",
     "How Much Do Custom Shirts Cost? What Drives the Price",
     "What sets the price of custom t-shirts, polos and hats: quantity, garment, ink colors, stitch count, print locations and rush. How to get the best price per shirt.",
     "How much do custom shirts cost? What actually drives the price",
     "The price of a custom shirt comes down to six things: the blank garment, the quantity, the number of ink colors (or the stitch count for embroidery), the number of print locations, the shirt color, and your deadline. Ordering more pieces, using fewer colors and choosing a mid-range blank lower the price per shirt the most. We quote every project individually, with free art setup and no hidden fees.",
     [("The six things that set the price",
       """<ol>
<li><strong>The garment.</strong> A basic heavy cotton tee, a soft ring-spun tee, a Carhartt pocket tee and a North Face jacket are very different starting prices. See <a href="guides/best-t-shirts-for-screen-printing">the best tees for printing</a>.</li>
<li><strong>Quantity.</strong> Screen print setup is spread over the whole order, so 48 shirts cost noticeably less per piece than 12. Larger orders unlock volume pricing automatically.</li>
<li><strong>Number of ink colors.</strong> Each screen-printed color needs its own screen and its own pass on press. A 1-color design is the most economical.</li>
<li><strong>Print locations.</strong> Front only is cheaper than front plus back plus sleeve. Each location is its own setup and its own print.</li>
<li><strong>Stitch count (embroidery).</strong> Bigger and denser logos have more stitches and take longer to sew.</li>
<li><strong>Timing.</strong> Standard turnaround costs the least. Rush production is available in as few as 3 business days.</li>
</ol>"""),
      ("Ways to lower your price per shirt",
       """<ul>
<li><strong>Order once for the year,</strong> not five times. Combining crew, staff and event shirts into one run lowers the price on all of them.</li>
<li><strong>Reduce the color count.</strong> A 1 or 2-color version of a logo often looks just as sharp and costs less to print.</li>
<li><strong>Pick one great location.</strong> A strong front print or left chest plus back often beats three small ones.</li>
<li><strong>Choose the blank for the job.</strong> Heavy cotton for crews and giveaways, premium blanks where people will choose to wear it.</li>
<li><strong>Keep one garment color</strong> where you can, so the same ink colors work on every shirt.</li>
<li><strong>Plan ahead</strong> and skip rush charges. See <a href="guides/custom-shirt-order-timeline">how far ahead to order</a>.</li>
</ul>"""),
      ("What is included with every Meadow quote",
       """<ul>
<li>Free art setup and clean-up, including vectorizing a low-res logo</li>
<li>Free logo digitizing for embroidery, kept on file for reorders</li>
<li>A digital proof, usually within 24 hours, before anything prints</li>
<li>Volume pricing on larger orders and special rates for schools, nonprofits and fundraisers</li>
<li>Free shipping on orders over $100</li>
<li>The Meadow Happiness Guarantee: if your order is not right, we reprint it or refund it</li>
</ul>"""),
      ("How to get an accurate quote fast",
       """<p>Send us these five things on a <a href="quote">quote request</a> and you will get a price and a mockup within one business day:</p>
<ol>
<li>The garment (or "something like a heavy cotton tee")</li>
<li>Approximate quantity and the size split, if you know it</li>
<li>Your logo or design, and how many colors it has</li>
<li>Where it goes: front, back, left chest, sleeve</li>
<li>Your in-hand date</li>
</ol>"""),
      ],
     [("Why do more shirts cost less per shirt?",
       "Setup work such as making screens and preparing the press is the same for 12 shirts or 500. On a bigger order that cost is spread over more pieces, so each shirt costs less."),
      ("Is there a setup fee?",
       "Every Meadow quote includes free art setup, with no hidden fees. Your quote shows the full price per item."),
      ("Is embroidery or screen printing cheaper?",
       "For larger runs of tees, screen printing is usually cheaper per piece. For small quantities and premium items like polos and hats, embroidery is often the better value. See our screen printing vs embroidery vs DTG guide."),
      ("Do you offer discounts for nonprofits and schools?",
       "Yes. We offer special rates for schools, nonprofits and fundraisers, and larger orders unlock volume pricing automatically. Mention it on your quote request.")],
     [("Get a free quote", "quote"), ("Bulk t-shirts", "bulk-t-shirts"), ("How it works", "how-it-works"), ("Help & FAQ", "faq")],
     ["bulk-t-shirts.html", "how-it-works.html", "custom-t-shirts.html", "faq.html", "fundraiser-shirts.html"],
     []),

    ("how-to-order-shirt-sizes-for-a-group", "ordering",
     "Ordering sizes for a group",
     "How to Figure Out T-Shirt Sizes for a Group Order",
     "How many of each size should you order for a team, crew, school or event? A starting size breakdown for adult and youth orders, plus how to collect sizes without the headache.",
     "How to figure out t-shirt sizes for a group order",
     "The most accurate way is to collect each person's size. When you cannot, a common starting split for an adult group is roughly 10% S, 25% M, 30% L, 20% XL, 10% 2XL and 5% 3XL, then adjust for your group: shift larger for work crews and men's teams, smaller for school and women's groups. Order a few extra in M and L for late sign-ups. Adult and youth sizes can go in the same order.",
     [("A starting size breakdown",
       """<div class="table-wrap"><table class="guide-table">
<thead><tr><th>Size</th><th>General adult group</th><th>Work crew (mostly men)</th><th>Example: 50 shirts, general group</th></tr></thead>
<tbody>
<tr><th>S</th><td>~10%</td><td>~5%</td><td>5</td></tr>
<tr><th>M</th><td>~25%</td><td>~20%</td><td>12</td></tr>
<tr><th>L</th><td>~30%</td><td>~30%</td><td>15</td></tr>
<tr><th>XL</th><td>~20%</td><td>~25%</td><td>10</td></tr>
<tr><th>2XL</th><td>~10%</td><td>~13%</td><td>5</td></tr>
<tr><th>3XL</th><td>~5%</td><td>~7%</td><td>3</td></tr>
</tbody></table></div>
<p>These are rule-of-thumb starting points, not data about your group. Fit also varies by shirt: a soft, retail-fit tee like the Bella+Canvas 3001 runs smaller than a classic heavy cotton tee, so many people size up one.</p>"""),
      ("Youth and school orders",
       """<p>Youth tees usually run YXS, YS, YM, YL and YXL. For elementary schools, the middle youth sizes (YS to YL) make up most of the order; middle schools shift toward YL and adult S and M. Teachers, coaches and parents are adult sizes, and everything can go in one order.</p>"""),
      ("How to collect sizes without the chaos",
       """<ul>
<li><strong>Use a simple form or shared sheet</strong> with name, size and, for teams, number. Set a deadline a few days before you need to place the order.</li>
<li><strong>Tell people which shirt it is,</strong> and link the product page so they can check the fit.</li>
<li><strong>Add a buffer:</strong> 5 to 10% extra in the middle sizes for new hires, late sign-ups and swaps.</li>
<li><strong>For teams,</strong> collect the roster with names and numbers at the same time. We can put names and numbers on jerseys and shirts.</li>
<li><strong>For crews,</strong> order once with a buffer and reorder later. We keep your logo on file, so new hire shirts match.</li>
</ul>"""),
      ("Fit notes by garment",
       """<ul>
<li><strong>Heavy cotton tees</strong> have a classic, roomier fit and can shrink slightly when washed hot.</li>
<li><strong>Ring-spun and retail-fit tees</strong> run trimmer.</li>
<li><strong>Women's cut tees and polos</strong> are tailored; people between sizes often size up.</li>
<li><strong>Performance tees</strong> hold their size and do not shrink much.</li>
<li><strong>Hoodies and jackets</strong> are usually ordered true to size or one up for layering.</li>
</ul>"""),
      ],
     [("What is the most common t-shirt size?",
       "For adult groups, large is usually the most ordered size, followed by medium and XL. The exact split depends on your group."),
      ("Can I mix youth and adult sizes in one order?",
       "Yes. Mix youth and adult sizes freely in one order. We confirm print sizing for each on your proof."),
      ("How many extra shirts should I order?",
       "About 5 to 10% extra, mostly in M, L and XL, covers late sign-ups, new hires and swaps without much waste."),
      ("Do larger sizes cost more?",
       "Usually 2XL and up cost a little more because the blank costs more. Your quote shows it clearly.")],
     [("Team uniforms", "team-uniforms"), ("School spirit wear", "school-spirit-wear"), ("Event shirts", "event-shirts"), ("Get a quote", "quote")],
     ["team-uniforms.html", "school-spirit-wear.html", "event-shirts.html", "bulk-t-shirts.html"],
     []),

    ("custom-shirt-order-timeline", "ordering",
     "How far ahead to order",
     "How Far in Advance Should You Order Custom Shirts? (Timeline)",
     "Plan backward from your event or start date: proof in 24 hours, about two weeks of production after approval, rush in as few as 3 business days. A week-by-week order timeline.",
     "How far in advance should you order custom shirts?",
     "Start about 3 to 4 weeks before you need the shirts in hand. That leaves time to finalize the design and sizes, approve your proof (we send it within about 24 hours), allow about two weeks of production after approval, and ship. If you are short on time, rush production is available in as few as 3 business days.",
     [("Plan backward from your in-hand date",
       """<div class="table-wrap"><table class="guide-table">
<thead><tr><th>When</th><th>What to do</th></tr></thead>
<tbody>
<tr><th>4 weeks out</th><td>Pick the garment and decoration, send your logo and rough quantity for a <a href="quote">free quote</a>.</td></tr>
<tr><th>3 to 4 weeks out</th><td>Collect sizes (see <a href="guides/how-to-order-shirt-sizes-for-a-group">sizing a group order</a>). Review your proof, usually within 24 hours of your request.</td></tr>
<tr><th>About 3 weeks out</th><td>Approve the proof. Production starts once you approve.</td></tr>
<tr><th>1 to 3 weeks out</th><td>Production, about two weeks after approval.</td></tr>
<tr><th>Final days</th><td>Shipping to your door, office or job site. Free on orders over $100.</td></tr>
</tbody></table></div>"""),
      ("What causes delays (and how to avoid them)",
       """<ul>
<li><strong>Waiting on sizes.</strong> The most common delay. Set a size deadline and order a small buffer.</li>
<li><strong>Proof back-and-forth.</strong> Send your best logo file and decide on placement up front. One round of changes is normal.</li>
<li><strong>Blank stock.</strong> Popular colors in popular styles can sell out at suppliers, especially before the school year and the holidays. Ordering earlier gives you more options.</li>
<li><strong>Busy seasons.</strong> Spring sports, summer events, back-to-school and the holidays are the busiest times. Add a week if your date falls in one of them.</li>
</ul>"""),
      ("When you need it fast",
       """<p>Rush production is available in as few as 3 business days after proof approval. To make a rush work:</p>
<ul>
<li>Call <a href="tel:+17327636078">(732) 763-6078</a> and tell us the in-hand date up front</li>
<li>Pick an in-stock blank and color</li>
<li>Keep the design simple and approve the proof right away</li>
<li>Have sizes ready when you order</li>
</ul>"""),
      ("Typical lead times by order type",
       """<ul>
<li><strong>Event and reunion shirts:</strong> start 3 to 4 weeks out. See <a href="event-shirts">event shirts</a>.</li>
<li><strong>Team uniforms:</strong> start 4 to 6 weeks before the first game so rosters and numbers are settled. See <a href="team-uniforms">team uniforms</a>.</li>
<li><strong>Fundraiser shirts:</strong> add the length of your sales window before the production time. See <a href="fundraiser-shirts">fundraiser shirts</a>.</li>
<li><strong>Company and crew reorders:</strong> fastest of all, because your logo and stitch file are already on file. See <a href="work-apparel">work apparel</a>.</li>
</ul>"""),
      ],
     [("How long does a custom shirt order take?",
       "About two weeks after you approve your proof, plus shipping. Proofs usually arrive within 24 hours of your request."),
      ("Can I get custom shirts in a week?",
       "Often, yes. Rush production is available in as few as 3 business days after proof approval. Call us with your date and we will tell you what is possible."),
      ("When should I order shirts for an event?",
       "About 3 to 4 weeks before the event. Add a week if it falls in a busy season like spring sports, back-to-school or the holidays."),
      ("Do reorders take as long as the first order?",
       "Reorders are usually faster because your artwork and embroidery file are already on file and approved.")],
     [("Event shirts", "event-shirts"), ("Fundraiser shirts", "fundraiser-shirts"), ("How it works", "how-it-works"), ("Get a quote", "quote")],
     ["event-shirts.html", "fundraiser-shirts.html", "team-uniforms.html", "how-it-works.html", "faq.html"],
     []),

    ("ansi-hi-vis-class-2-vs-class-3", "workwear",
     "ANSI hi-vis Class 2 vs Class 3",
     "ANSI Hi-Vis Class 2 vs Class 3 Explained (and Adding Your Logo)",
     "What ANSI/ISEA 107 Class 1, 2 and 3 mean, Type O, R and P, when roadwork crews need Class 2 or 3, and how to add a company logo to hi-vis vests and shirts.",
     "ANSI hi-vis Class 2 vs Class 3, explained",
     "Under the ANSI/ISEA 107 standard, <strong>Class 2</strong> garments (usually vests and shirts) are for workers near traffic or equipment moving above about 25 mph, and <strong>Class 3</strong> garments add more fluorescent and reflective material, including on the sleeves, for the highest visibility near faster traffic, at night or in bad weather. Federal rules require Class 2 or 3 for workers on federal-aid highways. You can add a logo, as long as it stays off the reflective striping and does not cover so much fluorescent background that the garment drops below its class.",
     [("The classes at a glance",
       """<div class="table-wrap"><table class="guide-table">
<thead><tr><th></th><th>Class 1</th><th>Class 2</th><th>Class 3</th></tr></thead>
<tbody>
<tr><th>Typical use</th><td>Off-road work away from traffic: parking lots, warehouses</td><td>Work near roads or equipment; traffic above about 25 mph</td><td>Highest risk: faster traffic, night work, poor weather</td></tr>
<tr><th>Typical garments</th><td>Vests, shirts</td><td>Vests, t-shirts, polos</td><td>Jackets, sweatshirts, long-sleeve shirts, vests worn with Class E pants</td></tr>
<tr><th>Fluorescent background (min.)</th><td>217 sq in</td><td>775 sq in</td><td>1,240 sq in</td></tr>
<tr><th>Reflective material (min.)</th><td>155 sq in</td><td>201 sq in</td><td>310 sq in</td></tr>
<tr><th>Sleeves</th><td>Not required</td><td>Not required</td><td>Required (or a Class E pant combination)</td></tr>
</tbody></table></div>
<p>Minimums are from ANSI/ISEA 107-2020. Your employer, job site, utility or municipality may set stricter rules, so check what your contract or safety program requires.</p>"""),
      ("Type O, Type R and Type P",
       """<ul>
<li><strong>Type O</strong> (off-road): Class 1 only. For workers not exposed to public road traffic.</li>
<li><strong>Type R</strong> (roadway): Class 2 or 3. For road construction, utility crews, survey crews, towing and anyone working in the right-of-way.</li>
<li><strong>Type P</strong> (public safety): Class 2 or 3. For police, fire and EMS, with options like breakaway vests.</li>
</ul>
<p>Most contractor and utility crews working near traffic need <strong>Type R, Class 2</strong> at a minimum. Night work and higher-speed roads usually call for <strong>Class 3</strong>.</p>"""),
      ("Colors: yellow-green, orange-red or red",
       """<p>The standard recognizes three fluorescent background colors: fluorescent yellow-green, fluorescent orange-red and fluorescent red. Yellow-green stands out best in most daytime settings; orange-red is common for road crews and stands out against foliage and in snow. Many companies pick one and stick with it so crews are recognizable.</p>"""),
      ("Adding your company logo to hi-vis",
       """<ul>
<li><strong>Keep it off the reflective tape.</strong> Logos go on a solid fluorescent panel: usually the left chest or the upper back.</li>
<li><strong>Keep it reasonably sized.</strong> A logo covers fluorescent background. A left-chest logo or a moderate back print is normal; a full back print can push a garment below its class minimum.</li>
<li><strong>Pick the method for the fabric.</strong> Mesh vests take screen printing well; sweatshirts and jackets can be printed or embroidered. Ask us and we will recommend what holds up.</li>
<li><strong>Follow your program's rules.</strong> If your safety program limits decoration, tell us on the quote and we plan around it.</li>
</ul>
<p>See what we carry on our <a href="hi-vis-safety-apparel">hi-vis &amp; safety apparel page</a>.</p>"""),
      ("Which class does my crew need?",
       """<ul>
<li><strong>Warehouse, parking lot or yard work away from traffic:</strong> Class 1 may be enough, but many companies standardize on Class 2.</li>
<li><strong>Landscaping, tree service, utility, paving or any work along a road:</strong> Class 2, Type R minimum.</li>
<li><strong>Highway work, night work, flaggers, bad weather:</strong> Class 3.</li>
</ul>
<p>When in doubt, ask your general contractor, municipality or safety officer which class the job requires before ordering a crew's worth of gear.</p>"""),
      ],
     [("What is the difference between ANSI Class 2 and Class 3?",
       "Class 3 garments have more fluorescent background and reflective material than Class 2 and must include sleeves (or be worn with Class E pants). Class 3 is for the highest-risk conditions: faster traffic, night work and poor weather. Class 2 is the common minimum for work near roads."),
      ("Do I need Class 2 or Class 3 for roadwork?",
       "Federal rules require Class 2 or 3 for workers on federal-aid highways. Class 2 is the usual minimum near traffic; Class 3 is typical for higher speeds, night work and flaggers. Check your contract or safety program."),
      ("Can I put a logo on a hi-vis vest?",
       "Yes. Keep it off the reflective striping and keep it moderately sized so it does not cover too much fluorescent background. Left chest and upper back are the usual spots."),
      ("Is a hi-vis t-shirt ANSI rated?",
       "Some are and some are not. Safety-green and safety-orange tees are popular for everyday crew wear, but only garments labeled as meeting ANSI/ISEA 107 for a specific class count toward a requirement. Check the label or ask us."),
      ("What does Type R mean on a safety vest?",
       "Type R means roadway. Type R garments are Class 2 or 3 and are meant for workers exposed to traffic in the public right-of-way.")],
     [("Hi-vis & safety apparel", "hi-vis-safety-apparel"), ("Work apparel", "work-apparel"), ("Construction", "work-apparel/construction"), ("Landscaping", "work-apparel/landscaping")],
     ["hi-vis-safety-apparel.html", "work-apparel.html"],
     ["CT106171", "CT104987", "CT104988", "J799S"]),

    ("company-work-shirts-guide", "workwear",
     "Choosing company work shirts",
     "How to Choose Custom Work Shirts for Your Crew (Company Uniform Guide)",
     "A practical guide to company work shirts: which garments crews actually wear, fabrics for heat and cold, logo placement, how many per employee, and keeping reorders consistent.",
     "How to choose custom work shirts for your crew",
     "Most crews do best with a durable cotton or blend work tee as the everyday shirt, a moisture-wicking or UV tee for summer, a hoodie or jacket for cold months, and hi-vis where there is traffic or equipment. Put the logo on the left chest with a larger back print, plan on about 5 shirts per employee for a work week, and keep your logo file on record so every reorder matches.",
     [("Build a simple uniform kit",
       """<ul>
<li><strong>Everyday tee.</strong> Heavy cotton or a cotton/poly blend; a pocket tee like the Carhartt CTK87 or <a href="/product/essential-pocket-tee">Port &amp; Company PC61P</a> is a crew favorite.</li>
<li><strong>Summer shirt.</strong> A moisture-wicking performance tee, ideally with UV protection, for roofing, landscaping, pool and outdoor crews.</li>
<li><strong>Cold-weather layer.</strong> A heavyweight hoodie, quarter-zip or soft shell jacket, embroidered on the chest.</li>
<li><strong>Hi-vis.</strong> ANSI Class 2 or 3 vests, shirts or sweatshirts for anyone near traffic. See <a href="guides/ansi-hi-vis-class-2-vs-class-3">Class 2 vs Class 3</a>.</li>
<li><strong>Office and estimators.</strong> Embroidered polos, so the people meeting clients look the part.</li>
<li><strong>Hats.</strong> Embroidered caps and beanies are cheap, visible branding that crews actually wear.</li>
</ul>"""),
      ("Fabric by job",
       """<div class="table-wrap"><table class="guide-table">
<thead><tr><th>Work</th><th>Best fabric</th><th>Why</th></tr></thead>
<tbody>
<tr><th>General contracting, trades</th><td>Heavy cotton or cotton/poly blend</td><td>Durable, comfortable, takes a bold print</td></tr>
<tr><th>Roofing, landscaping, pool service</th><td>Polyester performance with UV protection</td><td>Wicks sweat, dries fast, helps with sun</td></tr>
<tr><th>Electrical, welding, hot work</th><td>Check your safety program</td><td>Some work requires flame-resistant (FR) clothing; standard tees are not FR</td></tr>
<tr><th>Restaurants, cleaning, retail</th><td>Blend tees and polos</td><td>Hold shape and color through frequent washing</td></tr>
<tr><th>Road and utility crews</th><td>ANSI-rated hi-vis</td><td>Required near traffic</td></tr>
</tbody></table></div>"""),
      ("Where to put the logo",
       """<ul>
<li><strong>Left chest:</strong> the standard. Readable up close, works on every garment.</li>
<li><strong>Full back:</strong> the billboard. Customers and drivers read it from across the street, so add your phone number or website here, not on the chest.</li>
<li><strong>Sleeve:</strong> a small secondary mark, a flag or a license number.</li>
<li><strong>Hat front:</strong> embroidered logo, simplified if needed. See <a href="guides/how-to-prepare-your-logo-for-embroidery">preparing your logo for embroidery</a>.</li>
</ul>"""),
      ("How many shirts per employee?",
       """<p>A common starting point is about 5 tees per full-time field employee, enough for a work week, plus 2 to 3 summer performance shirts and 1 to 2 cold-weather layers. Many companies give the starter kit at hire and replace shirts once or twice a year. Order a small buffer in M, L and XL for new hires. Our <a href="guides/how-to-order-shirt-sizes-for-a-group">group sizing guide</a> has a size split for crews.</p>"""),
      ("Keep every reorder consistent",
       """<p>The quickest way to look like a real company is for every shirt to match. Pick a short list of garments and colors, and we keep your logo and embroidery file on file, so new hires and reorders come out the same as the first order. Reorders are as easy as a phone call to <a href="tel:+17327636078">(732) 763-6078</a>.</p>
<p>See what crews in your trade order most on our <a href="work-apparel">work apparel</a> pages.</p>"""),
      ],
     [("What are the best work shirts for contractors?",
       "A durable heavy cotton or cotton/poly blend tee, often with a pocket, for everyday wear, plus a performance tee for summer and a heavyweight hoodie or jacket for winter. Carhartt, Port & Company and Gildan are common choices."),
      ("How many shirts should each employee get?",
       "A common starting point is about 5 tees per field employee, plus a couple of summer performance shirts and a cold-weather layer."),
      ("Should work shirts be printed or embroidered?",
       "Tees are usually screen printed for cost and a bold back print. Polos, jackets, hoodies and hats are usually embroidered for a premium look. Many companies use both."),
      ("Can you keep our logo on file for new hires?",
       "Yes. We keep your artwork and embroidery file after the first order, so reorders for new hires match what the crew already wears.")],
     [("Work apparel", "work-apparel"), ("Hi-vis & safety", "hi-vis-safety-apparel"), ("Construction", "work-apparel/construction"), ("Get a crew quote", "quote")],
     ["work-apparel.html", "hi-vis-safety-apparel.html", "bulk-t-shirts.html"],
     ["CTK87", "PC61P", "ST420", "CTK121", "K500", "C112"]),
]


def guide_path(slug):
    return f"guides/{slug}.html"


def article_ld(B, path, headline, desc):
    return {
        "@context": "https://schema.org", "@type": "Article",
        "headline": headline, "description": desc,
        "url": B.url(path), "mainEntityOfPage": B.url(path),
        "datePublished": UPDATED, "dateModified": UPDATED,
        "author": {"@type": "Organization", "name": B.BUSINESS["name"], "url": B.BASE + "/"},
        "publisher": {"@id": B.BASE + "/#business"},
        "image": B.BASE + "/images/hero/hero.jpg",
    }


def slug_id(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def build_guide(B, g, by_style):
    import work_pages
    (slug, cluster, short, title, desc, h1, answer, sections, faqs, related, _targets, styles) = g
    path = guide_path(slug)
    cluster_name = next(n for c, n, _ in CLUSTERS if c == cluster)
    schemas = [
        article_ld(B, path, h1, desc),
        B.breadcrumb_ld([("Home", "index.html"), ("Guides", "guides.html"), (short, path)]),
        B.faq_ld([(q, B.strip_tags(a)) for q, a in faqs]),
    ]
    toc = "".join(f'\n        <li><a href="{path.replace(".html", "")}#{slug_id(h)}">{B.esc(h)}</a></li>' for h, _ in sections)
    secs = "".join(f'\n    <h2 id="{slug_id(h)}">{B.esc(h)}</h2>\n    {body}\n' for h, body in sections)
    rel = "".join(f'\n        <a class="chip" href="{h}">{B.esc(l)}</a>' for l, h in related)
    others = [o for o in GUIDES if o[0] != slug]
    others.sort(key=lambda o: o[1] != cluster)   # same cluster first
    more = "".join(
        f'\n      <a class="card reveal" style="padding:22px" href="guides/{o[0]}"><span class="eyebrow" style="margin-bottom:8px">'
        f'{B.esc(next(n for c, n, _ in CLUSTERS if c == o[1]))}</span><h3 style="margin-bottom:0;font-size:1.1rem">{B.esc(o[2])}</h3></a>'
        for o in others[:3])
    products = ""
    if styles:
        cards = work_pages.featured(B, by_style, styles)
        if cards:
            products = f"""
<section class="band-cream">
  <div class="container">
    <div class="center" style="max-width:660px;margin:0 auto 36px">
      <span class="eyebrow">Mentioned in this guide</span>
      <h2>Styles we decorate</h2>
      <p class="lead">Every item can be printed or embroidered with your logo. <a href="products">Browse 2,100+ more styles</a>.</p>
    </div>
    <div class="grid g4">{cards}
    </div>
  </div>
</section>"""
    body = f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="/">Home</a> / <a href="guides">Guides</a> / {B.esc(short)}</div>
    <span class="eyebrow">{B.esc(cluster_name)}</span>
    <h1 style="font-size:clamp(1.9rem,4.4vw,3.1rem)">{B.esc(h1)}</h1>
    <p class="muted mb0">By the {B.esc(B.BUSINESS["name"])} team &middot; Updated {UPDATED_TEXT}</p>
  </div>
</section>

<section>
  <div class="container guide" style="max-width:820px">
    <div class="quick-answer"><span class="eyebrow">Quick answer</span><p class="mb0">{answer}</p></div>
    <nav class="guide-toc" aria-label="In this guide"><strong>In this guide</strong>
      <ol>{toc}
        <li><a href="{path.replace(".html", "")}#faq">Questions people also ask</a></li>
      </ol>
    </nav>
{secs}
    <div class="chip-row mt3">{rel}
    </div>
  </div>
</section>
{products}
<section{" class=\"band-cream\"" if not products else ""} id="faq">
  <div class="container" style="max-width:820px">
    <h2 style="margin-bottom:20px">Questions people also ask</h2>
    {B.accordion(faqs)}
  </div>
</section>

<section>
  <div class="container">
    <div class="center" style="max-width:640px;margin:0 auto 32px">
      <span class="eyebrow">Keep reading</span>
      <h2>More guides</h2>
    </div>
    <div class="grid g3">{more}
    </div>
    <p class="center mt3"><a class="btn btn-outline" href="guides">All guides</a></p>
  </div>
</section>
{B.cta("Have a project in mind?", "Send us your logo, quantity and date and we'll reply within one business day with a quote and a mockup.")}"""
    (B.ROOT / path).write_text(work_pages.with_base(B.page(path, title, desc, schemas, body)))
    return path


def build_hub(B):
    path = "guides.html"
    title = "Custom Apparel Guides: Printing, Embroidery, Sizing & Workwear | Meadow Prints"
    desc = ("Practical guides to ordering custom apparel: screen printing vs embroidery vs DTG, pricing, sizing a group order, "
            "timelines, hi-vis ANSI classes and choosing work shirts.")
    blocks = ""
    items = []
    for c, name, blurb in CLUSTERS:
        cards = ""
        for g in GUIDES:
            if g[1] != c:
                continue
            items.append(g)
            cards += (f'\n      <a class="card reveal" style="padding:24px" href="guides/{g[0]}"><h3 style="margin-bottom:8px">{B.esc(g[2])}</h3>'
                      f'<p class="muted mb0" style="font-size:.92rem">{B.esc(g[4])}</p></a>')
        blocks += f"""
<section{' class="band-cream"' if c == "ordering" else ""}>
  <div class="container">
    <div style="max-width:680px;margin:0 0 28px">
      <span class="eyebrow">{B.esc(name)}</span>
      <h2>{B.esc(name)}</h2>
      <p class="lead mb0">{B.esc(blurb)}</p>
    </div>
    <div class="grid g3">{cards}
    </div>
  </div>
</section>"""
    schemas = [
        {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Custom apparel guides", "url": B.url(path),
         "description": desc,
         "hasPart": [{"@type": "Article", "headline": g[5], "url": B.url(guide_path(g[0]))} for g in items]},
        B.breadcrumb_ld([("Home", "index.html"), ("Guides", path)]),
    ]
    body = f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="/">Home</a> / Guides</div>
    <span class="eyebrow">Guides</span>
    <h1>Custom apparel guides</h1>
    <p class="lead" style="max-width:68ch">Straight answers to the questions we hear every day: which decoration method to choose, what drives the price, how to size a group, how far ahead to order and what hi-vis rules mean for your crew.</p>
  </div>
</section>
{blocks}
{B.cta("Ready to start?", "Send us your logo, quantity and date and we'll reply within one business day with a quote and a mockup.")}"""
    (B.ROOT / path).write_text(B.page(path, title, desc, schemas, body))
    return path


def inject_related(B):
    """Add a 'Related guides' block to each service page a guide supports."""
    targets = {}
    for g in GUIDES:
        for t in g[10]:
            targets.setdefault(t, []).append(g)
    pat = re.compile(r"<!-- guides:start.*?<!-- guides:end -->\n*", re.S)
    for t, gs in targets.items():
        f = B.ROOT / t
        if not f.exists():
            continue
        src = pat.sub("", f.read_text())
        cards = "".join(
            f'\n      <a class="card reveal" style="padding:22px" href="guides/{g[0]}"><span class="eyebrow" style="margin-bottom:8px">Guide</span>'
            f'<h3 style="margin-bottom:6px;font-size:1.1rem">{B.esc(g[2])}</h3><p class="muted mb0" style="font-size:.9rem">{B.esc(g[4])}</p></a>'
            for g in gs)
        block = f"""
<!-- guides:start (generated by tools/guide_pages.py) -->
<section class="section-sm">
  <div class="container">
    <div style="max-width:640px;margin:0 0 24px"><span class="eyebrow">Helpful guides</span><h2 class="mb0">Before you order</h2></div>
    <div class="grid g3">{cards}
    </div>
    <p class="mt3 mb0"><a href="guides">See all guides</a></p>
  </div>
</section>
<!-- guides:end -->"""
        cta_at = src.find('<section class="band-mesh cta-band">')
        at = cta_at if cta_at != -1 else src.find('<div id="site-footer">')
        src = src[:at] + block.lstrip("\n") + "\n\n" + src[at:]
        f.write_text(src)


def build(B):
    import catalog_pages as C
    products = C.load_products(B.ROOT)
    by_style = {p.get("style"): p for p in products if p.get("style")}
    shutil.rmtree(B.ROOT / "guides", ignore_errors=True)
    (B.ROOT / "guides").mkdir()
    paths = [build_hub(B)] + [build_guide(B, g, by_style) for g in GUIDES]
    inject_related(B)
    return paths
