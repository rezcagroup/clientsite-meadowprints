#!/usr/bin/env python3
"""Builds the local-SEO layer of the Meadow Prints site.

Run from the repo root:  python3 tools/build_seo.py

It (re)writes:
  - the <head> SEO block (title, description, canonical, Open Graph, JSON-LD) of every page
  - one landing page per town in TOWNS, plus service-areas.html
  - screen-printing.html and custom-t-shirts.html
  - sitemap.xml and robots.txt

Business facts live in BUSINESS below - update them here (phone, address, domain)
and re-run, rather than editing the generated pages by hand.
"""
import datetime
import html
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://www.meadowprintsandembroidery.com"
ASSET_V = "67"
TODAY = datetime.date.today().isoformat()

BUSINESS = {
    "name": "Meadow Prints & Embroidery",
    "legal": "Meadow Prints & Embroidery LLC",
    "founder": "Roger Padalec",
    "founder_title": "Founder & Head of Operations",
    "founded": "2024",
    "county": "Monmouth County",
    "region": "NJ",
    # Fill these in once confirmed with the client, then re-run. Empty values are left out.
    "phone": "+1-732-763-6078",
    "email": "meadowprintsembroidery@gmail.com",
    "street": "",
    "city": "",
    "zip": "",
}

# ---------------------------------------------------------------- towns
# slug, name, intro (unique copy), what that town orders most, nearby slugs
TOWNS = [
    ("freehold", "Freehold",
     "Freehold is the Monmouth County seat, and between the restaurants and shops along Main Street, the offices around the courthouse, and the stores near Freehold Raceway Mall there is always a crew that needs to look the part. We print and embroider for Freehold Borough and Freehold Township businesses, school groups, and rec teams.",
     ["Embroidered polos and quarter-zips for downtown offices and professional firms",
      "Staff tees and aprons for Main Street restaurants, bars and cafes",
      "Spirit wear and booster-club merch for Freehold school teams",
      "Hi-vis hoodies and work shirts for local contractors and trades"],
     ["freehold-township", "manalapan", "howell", "colts-neck", "marlboro", "farmingdale"]),
    ("red-bank", "Red Bank",
     "Red Bank packs a lot into a small downtown: the boutiques and restaurants on Broad Street, the theaters and galleries, and a riverfront that fills up for events all year. We make custom apparel for Red Bank shops, restaurants, nonprofits and event organizers who want merch people actually keep wearing.",
     ["Branded tees and hats for Broad Street boutiques, salons and restaurants",
      "Event shirts for festivals, 5Ks and fundraisers along the Navesink",
      "Embroidered jackets and polos for real estate and professional offices",
      "Short-run merch for bands, artists and theater groups"],
     ["shrewsbury-little-silver", "middletown", "rumson-fair-haven", "tinton-falls"]),
    ("middletown", "Middletown",
     "Middletown is the largest township in Monmouth County, stretching from Lincroft to Belford, Leonardo and Port Monmouth on the bayshore. That means a lot of youth leagues, school clubs, swim teams and family businesses - and we outfit all of them with custom printed and embroidered gear.",
     ["Team jerseys, warmups and fan gear for Middletown youth sports leagues",
      "Class shirts, club tees and PTA merch for township schools",
      "Embroidered workwear for landscapers, plumbers, electricians and builders",
      "Family reunion and block-party shirts in any size mix"],
     ["red-bank", "holmdel", "hazlet", "atlantic-highlands"]),
    ("howell", "Howell",
     "Howell is one of the biggest townships in the county, with busy Route 9 storefronts, a huge base of contractors and landscapers, and rec leagues that run in every season. We print and stitch durable, good-looking gear for Howell crews, teams and small businesses.",
     ["Hi-vis shirts, hoodies and embroidered hats for landscaping and construction crews",
      "Rec league and travel team uniforms with names and numbers",
      "Logo tees and hoodies for Route 9 gyms, garages and shops",
      "Fundraiser shirts for school and community groups"],
     ["freehold", "wall", "manalapan", "colts-neck"]),
    ("marlboro", "Marlboro",
     "Marlboro is one of our busiest towns. Contractors, landscapers and service companies work out of Marlboro and Morganville, businesses line Routes 9, 79 and 520, and families are always on a field, in a gym or at a school event. We make crew shirts, company uniforms, spirit wear and team apparel for all of it.",
     ["Crew tees, hoodies and hi-vis gear for Marlboro contractors, landscapers and pool companies",
      "Embroidered polos and jackets for medical, dental and professional offices",
      "Spirit wear and team apparel for Marlboro school and rec programs",
      "Dance, cheer and gymnastics studio jackets, plus bar and bat mitzvah and family event shirts"],
     ["morganville", "manalapan", "englishtown", "freehold-township", "freehold", "holmdel", "colts-neck", "matawan-aberdeen", "old-bridge"]),
    ("manalapan", "Manalapan",
     "From the Route 9 corridor to the fields at the rec complex, Manalapan and neighboring Englishtown keep busy with youth sports, school activities and family-run businesses. We supply custom t-shirts, hoodies and embroidered gear for all of it.",
     ["Uniforms and sideline gear for Manalapan rec and travel teams",
      "School club, band and graduating-class shirts",
      "Branded apparel for Route 9 retailers, restaurants and fitness studios",
      "Embroidered caps and jackets for local trades"],
     ["marlboro", "englishtown", "freehold-township", "millstone-upper-freehold", "howell", "jamesburg"]),
    ("holmdel", "Holmdel",
     "Holmdel mixes quiet neighborhoods and farms with the companies and shops at Bell Works. We make polished embroidered apparel for Holmdel offices and startups, plus team and school gear for local families.",
     ["Embroidered polos, vests and quarter-zips for offices and tech teams",
      "Company swag and onboarding kits for growing businesses",
      "Spirit wear for Holmdel school teams and clubs",
      "Golf outing and charity event apparel"],
     ["middletown", "hazlet", "marlboro", "colts-neck"]),
    ("asbury-park", "Asbury Park",
     "Asbury Park runs on its boardwalk, its music venues and the restaurants and shops along Cookman Avenue. We print merch that fits the city's style - band tees, bar and restaurant shirts, surf-shop hoodies and event apparel in small or large runs.",
     ["Band, venue and festival merch in short runs or bulk",
      "Staff shirts and hats for boardwalk and downtown bars and restaurants",
      "Retail-quality tees and hoodies for surf shops and boutiques",
      "Event shirts for races, parades and community organizations"],
     ["neptune", "ocean-township", "belmar", "long-branch"]),
    ("long-branch", "Long Branch",
     "Long Branch is a year-round oceanfront city, from the shops and restaurants at Pier Village to the neighborhoods along Broadway. We produce custom apparel for Long Branch hospitality businesses, beach clubs, schools and summer events.",
     ["Uniform tees and polos for restaurants, hotels and beach clubs",
      "Lifeguard, camp and summer-staff shirts",
      "Team apparel for Long Branch school and rec sports",
      "Branded merch for shops and seasonal pop-ups"],
     ["west-long-branch", "oceanport", "ocean-township", "asbury-park"]),
    ("wall", "Wall Township",
     "Wall Township sits where the Shore meets the highway corridors of Routes 34, 35 and 138, with Allaire State Park in its backyard. It is home to a lot of trades, service companies and competitive sports programs, and we outfit them with custom printed and embroidered gear.",
     ["Embroidered workwear and hats for HVAC, plumbing and electrical companies",
      "Team uniforms, warmups and spirit wear for Wall sports programs",
      "Logo apparel for car dealerships, marinas and service shops",
      "Event tees for charity runs and community days"],
     ["manasquan", "belmar", "howell", "spring-lake"]),
    ("neptune", "Neptune",
     "Neptune Township covers a lot of ground, from the Victorian streets of Ocean Grove to the medical campus and the businesses along Routes 33 and 35. We make custom apparel for Neptune healthcare teams, churches, schools and local companies.",
     ["Embroidered scrubs jackets, fleeces and polos for healthcare and office teams",
      "Church, youth group and community organization shirts",
      "Team and spirit apparel for Neptune schools",
      "Shop merch for Ocean Grove stores and cafes"],
     ["asbury-park", "ocean-township", "tinton-falls", "wall"]),
    ("tinton-falls", "Tinton Falls",
     "Tinton Falls is a hub for corporate parks, medical offices and retail around the Garden State Parkway. We handle branded apparel programs for Tinton Falls employers along with team and event shirts for residents.",
     ["Company polos, jackets and caps with embroidered logos",
      "Trade-show and conference giveaways",
      "Retail and restaurant staff uniforms",
      "Rec team and school club apparel"],
     ["eatontown", "red-bank", "neptune", "shrewsbury-little-silver"]),
    ("ocean-township", "Ocean Township",
     "Ocean Township includes Oakhurst, Wanamassa and Wayside, with a long stretch of Route 35 businesses and a very active sports community. We print and embroider for Ocean Township teams, schools, temples, churches and shops.",
     ["Team uniforms and fan apparel for township sports",
      "School, camp and swim-club shirts",
      "Embroidered apparel for Route 35 retailers and offices",
      "Shirts for charity events and family celebrations"],
     ["asbury-park", "long-branch", "eatontown", "neptune"]),
    ("eatontown", "Eatontown",
     "Eatontown sits at the crossroads of Routes 35 and 36, with retail, restaurants and new businesses moving into the former Fort Monmouth. We supply those employers with uniforms and branded merch, and local teams with custom gear.",
     ["Uniform shirts for retail, auto and restaurant staff",
      "Embroidered polos and outerwear for offices and contractors",
      "Grand-opening and promotional giveaway tees",
      "Youth sports and school apparel"],
     ["tinton-falls", "oceanport", "ocean-township", "shrewsbury-little-silver"]),
    ("colts-neck", "Colts Neck",
     "Colts Neck is horse country - farms, orchards, equestrian barns and farm markets along Route 34 and Route 537. We embroider the barn jackets, vests, caps and polos that suit it, and print tees for farm stands, teams and events.",
     ["Embroidered vests, quarter-zips and caps for farms and equestrian barns",
      "Farm market and orchard staff shirts and retail merch",
      "Team and spirit wear for Colts Neck schools",
      "Golf, charity and hunt-club event apparel"],
     ["freehold", "holmdel", "howell", "tinton-falls"]),
    ("hazlet", "Hazlet",
     "Hazlet is a tight-knit bayshore township with busy storefronts on Routes 35 and 36 and strong youth sports. We make affordable, good-looking custom apparel for Hazlet teams, schools, first responders and small businesses.",
     ["Youth league uniforms, hoodies and parent fan gear",
      "Shirts for fire companies, first aid squads and benefit events",
      "Logo tees and hats for local shops and restaurants",
      "School club and graduation shirts"],
     ["holmdel", "middletown", "keyport", "matawan-aberdeen"]),
    ("matawan-aberdeen", "Matawan & Aberdeen",
     "Matawan and Aberdeen share a train station, a school district and a Main Street full of independent businesses. We print and embroider for both towns - commuter-town startups, restaurants, school groups and rec teams alike.",
     ["Spirit wear for Matawan-Aberdeen school teams and clubs",
      "Branded tees and hats for Main Street shops and restaurants",
      "Embroidered workwear for local trades and service companies",
      "Community event, fundraiser and memorial shirts"],
     ["hazlet", "keyport", "marlboro", "holmdel"]),
    ("belmar", "Belmar",
     "Belmar is a classic Shore town: the beach and boardwalk, the marina, the Main Street bars and restaurants, and events that draw crowds all year. We make the staff shirts, event tees and beach-town merch Belmar businesses sell and wear.",
     ["Staff tees, tanks and hats for bars, restaurants and beach concessions",
      "Shirts for races, parades and summer events",
      "Fishing charter and marina apparel",
      "Rental-house and family beach-week shirts"],
     ["wall", "spring-lake", "asbury-park", "manasquan"]),
    ("manasquan", "Manasquan",
     "Manasquan has a walkable Main Street, a beachfront and inlet that define its summers, and sports teams the whole town follows. We print and embroider for Manasquan shops, surf and fishing businesses, teams and beach clubs.",
     ["Retail tees and hoodies for Main Street and beachfront shops",
      "Team apparel and booster-club gear",
      "Embroidered hats and outerwear for marine and fishing businesses",
      "Summer camp, lifeguard and beach-club shirts"],
     ["wall", "spring-lake", "belmar", "howell"]),
    ("rumson-fair-haven", "Rumson & Fair Haven",
     "Rumson and Fair Haven sit side by side between the Navesink and Shrewsbury rivers, with active school communities, clubs and small downtowns. We produce clean, well-made embroidered and printed apparel for both towns.",
     ["Embroidered quarter-zips, vests and caps for clubs and teams",
      "School, sailing and swim-team apparel",
      "Staff apparel for River Road shops and restaurants",
      "Charity event, gala and golf outing gear"],
     ["red-bank", "shrewsbury-little-silver", "middletown", "oceanport"]),
    ("shrewsbury-little-silver", "Shrewsbury & Little Silver",
     "Shrewsbury and Little Silver are home to the shops along Broad Street and Route 35, medical and professional offices, and busy school and rec programs. We make custom apparel for the businesses and families in both towns.",
     ["Embroidered polos and fleeces for medical and professional offices",
      "Boutique and restaurant staff apparel",
      "Spirit wear for school teams and clubs",
      "Rec league shirts and coach gear"],
     ["red-bank", "tinton-falls", "eatontown", "rumson-fair-haven"]),
    ("keyport", "Keyport",
     "Keyport is a bayshore town with a waterfront promenade, an old-fashioned downtown on Front Street, and a calendar full of festivals. We print and embroider for Keyport restaurants, antique and specialty shops, marinas and community groups.",
     ["Staff shirts and hats for waterfront restaurants and bars",
      "Festival and event tees",
      "Shop merch for downtown retailers",
      "Apparel for fire companies, civic groups and school teams"],
     ["hazlet", "matawan-aberdeen", "middletown", "holmdel"]),
    ("spring-lake", "Spring Lake",
     "Spring Lake is known for its boardwalk, its inns and the shops on Third Avenue. We make refined embroidered apparel and retail-quality printed pieces for Spring Lake businesses, clubs and events, including neighboring Spring Lake Heights and Sea Girt.",
     ["Embroidered polos, quarter-zips and caps for inns, clubs and shops",
      "Retail sweatshirts and tees for Third Avenue stores",
      "Race and charity event apparel",
      "Beach-club and lifeguard gear"],
     ["belmar", "wall", "manasquan", "asbury-park"]),
    ("oceanport", "Oceanport",
     "Oceanport is home to Monmouth Park and a growing mix of businesses on the former Fort Monmouth property. We supply custom apparel for Oceanport stables and racing teams, new businesses, schools and community events.",
     ["Embroidered jackets, vests and caps for stables and racing outfits",
      "Branded apparel for new and relocating businesses",
      "School and rec team gear",
      "Shirts for community days and charity events"],
     ["long-branch", "eatontown", "west-long-branch", "rumson-fair-haven"]),
    ("west-long-branch", "West Long Branch",
     "West Long Branch is a college town, home to Monmouth University alongside family neighborhoods and the shops on Route 36 and Route 71. We print for student organizations, clubs, local businesses and teams.",
     ["Club, Greek life and student organization shirts and hoodies",
      "Intramural and rec team apparel",
      "Staff uniforms for local restaurants and retailers",
      "Event, fundraiser and alumni gear"],
     ["long-branch", "oceanport", "eatontown", "ocean-township"]),
    ("millstone-upper-freehold", "Millstone & Upper Freehold",
     "Western Monmouth County - Millstone, Upper Freehold and Allentown - is farm and horse country with wineries, nurseries and open space. We embroider and print for farms, equestrian businesses, 4-H and school groups, and the trades that work out here.",
     ["Embroidered caps, vests and jackets for farms, nurseries and barns",
      "4-H, scouting and school club shirts",
      "Workwear for excavation, tree-service and landscaping companies",
      "Winery, farm-market and agritourism merch"],
     ["manalapan", "freehold", "howell", "marlboro"]),
    ("atlantic-highlands", "Atlantic Highlands & Highlands",
     "Atlantic Highlands and Highlands sit at the gateway to Sandy Hook, with a busy marina, a ferry to the city, and waterfront restaurants and seafood spots. We make custom apparel for marine businesses, restaurants, charter boats and community groups on the bayshore.",
     ["Staff shirts for waterfront restaurants and seafood markets",
      "Charter boat, marina and yacht-club apparel",
      "Shirts for clam fests, regattas and local events",
      "School and rec team gear"],
     ["middletown", "rumson-fair-haven", "hazlet", "red-bank"]),
    ("bradley-beach-avon", "Bradley Beach & Avon-by-the-Sea",
     "Bradley Beach and Avon-by-the-Sea are small beach towns with busy Main Street restaurants, boardwalks and a loyal summer crowd. We print and embroider staff shirts, beach-badge-season merch and event tees for the businesses and groups in both towns.",
     ["Staff tees and hats for Main Street restaurants, cafes and ice cream shops",
      "Lifeguard, beach-staff and summer camp shirts",
      "Retail sweatshirts and tees for beach shops",
      "Shirts for races, block parties and family beach weeks"],
     ["belmar", "asbury-park", "neptune", "spring-lake"]),
    ("sea-girt-brielle", "Sea Girt & Brielle",
     "Sea Girt and Brielle sit at the southern tip of the county, between the ocean and the Manasquan River. Brielle's marinas and charter fleet and Sea Girt's beachfront and clubs keep us busy with embroidered caps, outerwear and crew shirts.",
     ["Embroidered caps, quarter-zips and jackets for charter boats and marinas",
      "Beach-club, yacht-club and golf apparel",
      "Staff shirts for waterfront restaurants",
      "Team and school spirit wear"],
     ["manasquan", "spring-lake", "wall", "belmar"]),
    ("keansburg-union-beach", "Keansburg & Union Beach",
     "Keansburg and Union Beach are close-knit bayshore communities, known for the boardwalk amusements in Keansburg and strong volunteer fire and first aid companies in both towns. We make affordable custom shirts, hoodies and hats for local teams, squads and small businesses.",
     ["Shirts and hoodies for fire companies, first aid squads and benefit events",
      "Youth league uniforms and fan gear",
      "Staff tees for boardwalk and bayfront businesses",
      "School, club and memorial shirts"],
     ["hazlet", "keyport", "middletown", "matawan-aberdeen"]),
    ("sea-bright-monmouth-beach", "Sea Bright & Monmouth Beach",
     "Sea Bright and Monmouth Beach run along the narrow strip between the ocean and the Shrewsbury River, lined with beach clubs, marinas and restaurants. We supply the staff uniforms, club apparel and retail merch those businesses go through every season.",
     ["Beach-club and cabana-staff polos, tees and hats",
      "Uniforms for oceanfront restaurants and bars",
      "Marina, boating and fishing apparel",
      "Retail sweatshirts and tees for club shops"],
     ["rumson-fair-haven", "long-branch", "oceanport", "atlantic-highlands"]),
    # ---- Ocean County
    ("toms-river", "Toms River",
     "Toms River is the Ocean County seat and one of the biggest towns at the Shore, with busy Route 37 and Hooper Avenue businesses, contractors of every kind and a youth baseball tradition the whole state knows. We make custom work shirts, team uniforms and business apparel for Toms River from just up the Parkway in Monmouth County.",
     ["Crew shirts, hi-vis tops and hoodies for contractors and service companies",
      "Little League, travel ball and rec team uniforms with names and numbers",
      "Embroidered polos and jackets for offices, dealerships and medical practices",
      "Event and fundraiser shirts for schools and community groups"],
     ["brick", "lakewood", "jackson", "point-pleasant"]),
    ("brick", "Brick",
     "Brick sits between Barnegat Bay and the Garden State Parkway, with Routes 70 and 88 lined with shops, restaurants and service businesses. We print and embroider uniforms, crew shirts and team gear for Brick businesses, marinas, schools and leagues.",
     ["Work tees and hoodies for landscapers, builders and trades",
      "Staff shirts and hats for restaurants and shops on Routes 70 and 88",
      "Marina and boating apparel for the bayfront",
      "Youth sports and school spirit wear"],
     ["toms-river", "point-pleasant", "lakewood", "wall"]),
    ("lakewood", "Lakewood",
     "Lakewood is one of the fastest-growing towns in New Jersey and home to one of the state's largest industrial parks, full of warehouses, distributors and manufacturers. We supply Lakewood companies with bulk work shirts, hi-vis apparel and embroidered uniforms for their crews and staff.",
     ["Bulk tees and hi-vis shirts for warehouse and distribution crews",
      "Embroidered polos and jackets for office and sales staff",
      "Hoodies, beanies and outerwear for loading-dock and yard crews",
      "Uniform reorders for growing teams"],
     ["toms-river", "jackson", "howell", "brick"]),
    ("jackson", "Jackson",
     "Jackson is a big, spread-out township known for Six Flags Great Adventure, farms and a large base of contractors and landscapers. We make durable crew shirts, workwear and team apparel for Jackson businesses, leagues and schools.",
     ["Crew tees, pocket tees and hoodies for landscaping and construction companies",
      "Embroidered jackets, vests and caps for trades",
      "Rec league and travel team uniforms",
      "Seasonal staff shirts for local attractions and events"],
     ["lakewood", "howell", "toms-river", "millstone-upper-freehold"]),
    ("point-pleasant", "Point Pleasant & Point Pleasant Beach",
     "Point Pleasant and Point Pleasant Beach are home to the boardwalk at Jenkinson's, the Manasquan Inlet fishing fleet and a long list of marinas, restaurants and summer businesses. We print and embroider staff shirts, charter boat apparel and beach-town merch.",
     ["Staff tees, tanks and hats for boardwalk and beach businesses",
      "Charter boat, fishing fleet and marina apparel",
      "Restaurant and bar uniforms",
      "Retail tees and hoodies for shops"],
     ["brick", "manasquan", "sea-girt-brielle", "toms-river"]),
    ("stafford-lbi", "Manahawkin & Long Beach Island",
     "Manahawkin and Stafford Township are the gateway to Long Beach Island, where summer businesses, builders and service companies work flat out from spring through fall. We make crew shirts, staff uniforms and retail merch for LBI and the mainland.",
     ["Staff shirts and hats for LBI restaurants, shops and rentals",
      "Crew tees and hoodies for builders, landscapers and pool companies",
      "Retail tees and sweatshirts for island shops",
      "Lifeguard, camp and summer-staff shirts"],
     ["toms-river", "brick", "point-pleasant", "lakewood"]),
    # ---- Middlesex County
    ("old-bridge", "Old Bridge",
     "Old Bridge is one of the largest townships in Middlesex County, bordering Monmouth County along Routes 9 and 18. We outfit Old Bridge contractors, businesses, schools and rec teams with custom printed and embroidered apparel.",
     ["Work shirts and hi-vis apparel for contractors and trades",
      "Rec league and travel team uniforms",
      "Embroidered polos for offices and retail staff",
      "School club, class and fundraiser shirts"],
     ["matawan-aberdeen", "sayreville", "east-brunswick", "marlboro"]),
    ("sayreville", "Sayreville & South Amboy",
     "Sayreville and South Amboy sit on the Raritan Bay and River, with industrial businesses, contractors and busy Route 9 and 35 corridors. We make bulk work shirts, uniforms and team gear for local companies and community groups.",
     ["Bulk work tees and hi-vis shirts for industrial and warehouse crews",
      "Embroidered jackets and caps for trades",
      "First responder, fire company and community event shirts",
      "Youth sports uniforms and fan gear"],
     ["old-bridge", "woodbridge", "east-brunswick", "keyport"]),
    ("east-brunswick", "East Brunswick",
     "East Brunswick's Route 18 corridor is packed with offices, medical practices, retailers and service businesses. We make embroidered polos and outerwear for professional teams, plus printed crew shirts and school and league apparel.",
     ["Embroidered polos and quarter-zips for offices and medical practices",
      "Staff shirts for retail and restaurants on Route 18",
      "Crew tees for contractors and service companies",
      "School spirit wear and rec team uniforms"],
     ["old-bridge", "new-brunswick", "monroe", "sayreville"]),
    ("edison", "Edison",
     "Edison is a business hub at the crossroads of Route 1, Route 27 and the Turnpike, with warehouses, distribution centers, offices and service companies of every size. We supply Edison businesses with bulk work shirts, hi-vis apparel and embroidered company uniforms.",
     ["Bulk tees and hi-vis tops for warehouse and logistics crews",
      "Embroidered polos and jackets for company staff",
      "Trade-show and corporate event apparel",
      "Uniform programs with easy reorders for growing teams"],
     ["woodbridge", "new-brunswick", "east-brunswick", "sayreville"]),
    ("new-brunswick", "New Brunswick",
     "New Brunswick is the Middlesex County seat, home to Rutgers University, major hospitals and a busy downtown of restaurants and theaters. We print and embroider for student organizations, healthcare teams, restaurants and local businesses.",
     ["Club, Greek life and student organization shirts and hoodies",
      "Embroidered apparel for healthcare and office teams",
      "Restaurant and bar staff uniforms",
      "Event, fundraiser and 5K shirts"],
     ["edison", "east-brunswick", "monroe", "old-bridge"]),
    ("monroe", "Monroe Township",
     "Monroe Township is a large, growing community in southern Middlesex County with active adult communities, schools, warehouses and businesses along Route 33. We make custom apparel for Monroe companies, clubs, schools and teams.",
     ["Bulk work shirts for warehouse and distribution crews",
      "Club and community group apparel",
      "School spirit wear and rec team uniforms",
      "Embroidered polos for local businesses"],
     ["east-brunswick", "manalapan", "millstone-upper-freehold", "new-brunswick"]),
    ("woodbridge", "Woodbridge",
     "Woodbridge Township sits at the junction of the Turnpike, Parkway and Route 1, with ports, warehouses and industrial businesses alongside retail and offices. We outfit Woodbridge companies with bulk work tees, hi-vis apparel and embroidered uniforms.",
     ["Hi-vis and work shirts for port, warehouse and trucking crews",
      "Embroidered polos and jackets for company staff",
      "Retail and restaurant uniforms",
      "Youth sports and school apparel"],
     ["edison", "sayreville", "new-brunswick", "old-bridge"]),
]

# Towns outside Monmouth County (everything else in TOWNS is Monmouth)
COUNTY = {s: "Ocean" for s in ("toms-river", "brick", "lakewood", "jackson", "point-pleasant", "stafford-lbi")}
COUNTY.update({s: "Middlesex" for s in ("old-bridge", "sayreville", "east-brunswick", "edison", "new-brunswick", "monroe", "woodbridge")})
from towns_tristate import EXTRA_TOWNS, PLACE as _PLACE, REGIONS
TOWNS += EXTRA_TOWNS
TOWN_BY_SLUG = {t[0]: t for t in TOWNS}


def place(slug):
    """State, region and county for a town page (Monmouth, Ocean and Middlesex towns live in TOWNS above)."""
    if slug in _PLACE:
        return _PLACE[slug]
    return {"st": "NJ", "state": "New Jersey", "region": "Central Jersey & the Shore",
            "county": f'{COUNTY.get(slug, "Monmouth")} County'}


def town_file(slug):
    return f"custom-apparel-{slug}-{place(slug)['st'].lower()}.html"


def town_href(slug):
    return href(town_file(slug))


# ---------------------------------------------------------------- helpers
def esc(s):
    return html.escape(s, quote=True)


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>"


def href(path):
    """Site-relative link for a page file: clean URLs, no .html (see vercel.json)."""
    name, _, frag = path.partition("#")
    name = "/" if name == "index.html" else name[:-5] if name.endswith(".html") else name
    return name + ("#" + frag if frag else "")


def url(path):
    return BASE + "/" + ("" if path == "index.html" else href(path))


def business_ld():
    b = BUSINESS
    address = {"@type": "PostalAddress", "addressRegion": b["region"], "addressCountry": "US"}
    if b["street"]:
        address["streetAddress"] = b["street"]
    if b["city"]:
        address["addressLocality"] = b["city"]
    if b["zip"]:
        address["postalCode"] = b["zip"]
    data = {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "@id": BASE + "/#business",
        "name": b["name"],
        "legalName": b["legal"],
        "url": BASE + "/",
        "logo": BASE + "/images/logo/newlogo.png",
        "image": BASE + "/images/hero/hero.jpg",
        "description": "Custom apparel shop based in Monmouth County, New Jersey, serving New Jersey, New York City and the tri-state area, offering screen printing, embroidery, and custom t-shirts, hoodies, hats and workwear for businesses, teams, schools and events.",
        "foundingDate": b["founded"],
        "founder": {"@type": "Person", "name": b["founder"], "jobTitle": b["founder_title"]},
        "address": address,
        "areaServed": [{"@type": "State", "name": "New Jersey"},
                       {"@type": "City", "name": "New York, New York"},
                       {"@type": "AdministrativeArea", "name": "Westchester County, New York"},
                       {"@type": "AdministrativeArea", "name": "Long Island, New York"},
                       {"@type": "State", "name": "Connecticut"},
                       {"@type": "AdministrativeArea", "name": "Monmouth County, New Jersey"},
                       {"@type": "AdministrativeArea", "name": "Ocean County, New Jersey"},
                       {"@type": "AdministrativeArea", "name": "Middlesex County, New Jersey"}]
                      + [{"@type": "City", "name": f"{n.replace(' & ', ' and ')}, {place(sl)['st']}"} for sl, n, *_ in TOWNS],
        "knowsAbout": ["Screen printing", "Custom embroidery", "Custom t-shirts", "Direct-to-garment printing",
                       "Team uniforms", "Corporate apparel", "Custom hats", "Workwear"],
        "hasOfferCatalog": {
            "@type": "OfferCatalog", "name": "Custom apparel services",
            "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n, "url": url(u)}}
                for n, u in [("Screen printing", "screen-printing"), ("Custom embroidery", "embroidery"),
                             ("Custom t-shirts", "custom-t-shirts"), ("Custom apparel catalog", "products.html")]
            ],
        },
    }
    data["openingHoursSpecification"] = [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
         "opens": "08:00", "closes": "19:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "10:00", "closes": "16:00"},
    ]
    if b["phone"]:
        data["telephone"] = b["phone"]
    if b["email"]:
        data["email"] = b["email"]
    return data


def breadcrumb_ld(trail):
    return {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": name, "item": url(path)}
            for i, (name, path) in enumerate(trail)
        ],
    }


def service_ld(name, path, area, description):
    return {
        "@context": "https://schema.org", "@type": "Service",
        "name": name, "serviceType": name, "url": url(path), "description": description,
        "provider": {"@id": BASE + "/#business"},
        "areaServed": area,
    }


def faq_ld(pairs):
    return {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pairs
        ],
    }


def seo_block(path, title, desc, schemas, image="images/hero/hero.jpg"):
    lines = [
        "<!-- seo:start (generated by tools/build_seo.py) -->",
        f"<title>{esc(title)}</title>",
        f'<meta name="description" content="{esc(desc)}">',
        f'<link rel="canonical" href="{url(path)}">',
        '<meta name="robots" content="index,follow,max-image-preview:large">',
        '<meta name="geo.region" content="US-NJ">',
        '<meta name="geo.placename" content="Monmouth County, New Jersey">',
        '<meta property="og:type" content="website">',
        f'<meta property="og:site_name" content="{esc(BUSINESS["name"])}">',
        '<meta property="og:locale" content="en_US">',
        f'<meta property="og:title" content="{esc(title)}">',
        f'<meta property="og:description" content="{esc(desc)}">',
        f'<meta property="og:url" content="{url(path)}">',
        f'<meta property="og:image" content="{BASE}/{image}">',
        '<meta name="twitter:card" content="summary_large_image">',
        '<link rel="icon" href="/favicon.ico" sizes="48x48">',
        '<link rel="icon" href="/favicon.svg" type="image/svg+xml">',
        '<link rel="apple-touch-icon" href="/apple-touch-icon.png">',
    ] + [ld(s) for s in schemas] + ["<!-- seo:end -->"]
    return "\n".join(lines)


FONTS = '<link rel="preload" href="/fonts/anton.woff2" as="font" type="font/woff2" crossorigin>'


def page(path, title, desc, schemas, body, scripts=""):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{seo_block(path, title, desc, schemas)}
{FONTS}
<link rel="stylesheet" href="css/styles.css?v={ASSET_V}">
</head>
<body>
<div id="site-header"></div>
{body}
<div id="site-footer"></div>
<script src="js/main.js?v={ASSET_V}"></script>
{scripts}</body>
</html>
"""


def gallery():
    src = (ROOT / "js/products-data.js").read_text()
    items = re.findall(r'\{ f:"([^"]+)", cat:"[^"]+", cap:"([^"]+)" \}', src)
    return [(f, cap) for f, cap in items if (ROOT / f"images/products/{f}.jpg").exists()]


def accordion(pairs):
    rows = "".join(
        f'\n      <div class="acc-item"><button class="acc-head">{esc(q)}<span class="chev">▾</span></button>'
        f'<div class="acc-body"><div class="acc-body-inner">{a}</div></div></div>'
        for q, a in pairs)
    return f'<div class="accordion">{rows}\n    </div>'


def strip_tags(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def cta(heading, text):
    return f"""
<section class="band-mesh cta-band">
  <div class="container">
    <span class="eyebrow" style="background:rgba(255,255,255,.15);color:#fff">Ready when you are</span>
    <h2>{heading}</h2>
    <p class="lead" style="color:#cfe0ee;max-width:52ch;margin:0 auto 10px">{text}</p>
    <div class="mt3">
      <a class="btn btn-accent btn-lg" href="quote">Get a Free Quote</a>
      <a class="btn btn-ghost btn-lg" href="products">Browse Products</a>
    </div>
  </div>
</section>
"""


SERVICE_CARDS = [
    ("printer", "Screen Printing", "Bold, durable prints that get more affordable per shirt as the order grows.", "screen-printing"),
    ("thread", "Custom Embroidery", "Stitched logos for polos, hats, jackets and bags with a premium finish.", "embroidery"),
    ("shirt", "Custom T-Shirts", "Tees for teams, events and businesses, from one-offs to hundreds.", "custom-t-shirts"),
    ("cap", "Hats &amp; Caps", "Truckers, snapbacks and beanies, embroidered or patched.", "products/hats"),
    ("hoodie", "Hoodies &amp; Outerwear", "Hoodies, crews, quarter-zips and jackets for crews and fans.", "products/hoodies"),
    ("target", "Team &amp; Spirit Wear", "Uniforms, warmups and fan gear with names and numbers.", "use-cases/sports"),
]


def service_grid():
    cards = "".join(
        f'\n      <a class="card reveal" style="padding:26px" href="{href}"><div style="font-size:2rem"><span data-icon="{icon}"></span></div>'
        f'<h3 class="mt2">{name}</h3><p class="muted mb0">{text}</p></a>'
        for icon, name, text, href in SERVICE_CARDS)
    return f'<div class="grid g3">{cards}\n    </div>'


def work_chips():
    import work_pages
    return "".join(f'\n      <a class="chip" href="work-apparel/{s}">{esc(n)}</a>' for s, n, *_ in work_pages.INDUSTRIES)


def town_chips(slugs, light=False):
    return "".join(
        f'\n      <a class="chip" href="{town_href(s)}">{esc(TOWN_BY_SLUG[s][1])}</a>' for s in slugs)


# ---------------------------------------------------------------- town pages
def build_town(i, town, photos):
    import zlib
    import town_variety as V
    slug, name, intro, orders, nearby = town
    path = town_file(slug)
    pl = place(slug)
    st, state, county, region = pl["st"], pl["state"], pl["county"], pl["region"]
    plural = " & " in name
    ranks = V.profile(intro, orders)
    main, second = ranks[0], ranks[1]
    F, F2 = V.FOCUS[main], V.FOCUS[second]
    fmt = lambda t: t.format(name=esc(name), st=st)
    seed = zlib.crc32(slug.encode())

    title = html.unescape(F["title"].format(name=name, st=st)) + " | Meadow Prints"
    desc = (html.unescape(F["meta"].format(name=name, st=st)) + ". "
            + ("Local delivery or free pickup in Monmouth County." if county == "Monmouth County"
               else "Free proof within 24 hours, shipped to your door."))
    photo, cap = V.pick_photo(photos, F["photo"], i)
    tier, del_head, del_text, del_faq = V.delivery(name, st, county, region)

    faqs = [(html.unescape(fmt(F["faqs"][seed % 2][0])), fmt(F["faqs"][seed % 2][1])),
            (del_faq[0], del_faq[1]),
            (html.unescape(fmt(F2["faqs"][(seed >> 3) % 2][0])), fmt(F2["faqs"][(seed >> 3) % 2][1]))]
    if seed % 3 == 0:
        faqs.append((f"Is there a minimum order in {name}?",
                     "Many products have no minimum. Screen printing is most cost-effective at 12 pieces and up, and we'll "
                     "point you to the best method for your quantity."))
    schemas = [
        service_ld(html.unescape(F["title"].format(name=name, st=st)), path,
                   {"@type": "City", "name": f"{name.replace(' & ', ' and ')}, {state}"}, desc),
        breadcrumb_ld([("Home", "index.html"), ("Service Areas", "service-areas.html"), (name, path)]),
        faq_ld([(q, strip_tags(a)) for q, a in faqs]),
    ]

    order_items = "".join(f"\n        <li>{esc(o)}</li>" for o in orders)
    sec = {}
    sec["orders"] = f"""
<section class="container split">
  <div class="reveal">
    <span class="eyebrow">Popular in {esc(name)}</span>
    <h2>What {esc(name)} {"order" if plural else "orders"} most</h2>
    <ul class="checklist mt2">{order_items}
    </ul>
    <div class="hero-cta"><a class="btn btn-primary" href="quote">Start My {esc(V.lead_word(name))} Order</a><a class="btn btn-outline" href="gallery">See Our Work</a></div>
  </div>
  <div class="card reveal" style="padding:0;overflow:hidden"><img src="images/products/{photo}.jpg?v=8" alt="{esc(cap)} by Meadow Prints &amp; Embroidery" loading="lazy" style="width:100%;height:100%;object-fit:cover;display:block;aspect-ratio:4/3"></div>
</section>"""

    links = "".join(f'\n      <a class="chip" href="{h}">{t}</a>' for t, h in F["links"])
    extra = ""
    if F.get("chips") == "work":
        extra = f'\n    <div class="chip-row trade-grid mt2" style="justify-content:center">{work_chips()}\n    </div>'
    g_title, g_href = F["guide"]
    f_head, f_text = V.focus_copy(main, seed, esc(name), st)
    sec["focus"] = f"""
<section class="band-cream">
  <div class="container center">
    <span class="eyebrow">{F["eyebrow"]}</span>
    <h2>{f_head}</h2>
    <p class="lead" style="max-width:62ch;margin:0 auto">{f_text}</p>
    <div class="chip-row mt3" style="justify-content:center">{links}
    </div>{extra}
    <p class="muted mt2">Guide: <a href="{g_href}">{g_title}</a></p>
  </div>
</section>"""

    links2 = " &middot; ".join(f'<a href="{h}">{t}</a>' for t, h in F2["links"][:3])
    sec["second"] = f"""
<section>
  <div class="container" style="max-width:820px">
    <span class="eyebrow">Also popular here</span>
    <h2>{F2["eyebrow"]}</h2>
    <p>{V.focus_copy(second, seed >> 5, esc(name), st)[1]}</p>
    <p class="muted">{links2}</p>
  </div>
</section>"""

    names = V.SERVICE_ORDER[main]
    cards = [c for n in names for c in SERVICE_CARDS if c[1] == n]
    card_html = "".join(
        f'\n      <a class="card reveal" style="padding:26px" href="{h}"><div style="font-size:2rem"><span data-icon="{ic}"></span></div>'
        f'<h3 class="mt2">{n}</h3><p class="muted mb0">{t}</p></a>' for ic, n, t, h in cards)
    sec["services"] = f"""
<section>
  <div class="container">
    <h2 class="center" style="margin-bottom:32px">Where {esc(name)} orders usually start</h2>
    <div class="grid g2">{card_html}
    </div>
  </div>
</section>"""

    sec["delivery"] = f"""
<section class="band-cream">
  <div class="container" style="max-width:820px">
    <span class="eyebrow">{esc(county)} &middot; {esc(region)}</span>
    <h2>{esc(del_head)}</h2>
    <p class="lead">{esc(del_text)}</p>
    <p>You get a digital proof within 24 hours of sending your idea, and nothing is made until you approve it. Production is about two weeks after approval, with rush available on many orders. <a href="how-it-works">How ordering works</a> &middot; <a href="shipping">Shipping &amp; delivery</a></p>
  </div>
</section>"""

    sec["faq"] = f"""
<section>
  <div class="container" style="max-width:820px">
    <h2 style="margin-bottom:20px">Questions from {esc(name)} customers</h2>
    {accordion(faqs)}
  </div>
</section>"""

    sec["nearby"] = f"""
<section class="band-cream">
  <div class="container center">
    <h2>Near {esc(name)}</h2>
    <div class="chip-row mt3" style="justify-content:center">{town_chips(nearby)}
      <a class="chip" href="service-areas">All service areas</a>
    </div>
  </div>
</section>"""

    layouts = [["orders", "focus", "services", "second", "delivery", "faq", "nearby"],
               ["focus", "orders", "delivery", "services", "faq", "second", "nearby"],
               ["orders", "delivery", "focus", "faq", "second", "services", "nearby"],
               ["focus", "services", "orders", "second", "faq", "delivery", "nearby"]]
    order = layouts[seed % len(layouts)]
    if tier == "tier1" and order.index("delivery") > 3:
        order.remove("delivery"); order.insert(2, "delivery")

    body = f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="/">Home</a> / <a href="service-areas">Service Areas</a> / {esc(name)}</div>
    <span class="eyebrow">{esc(name)}, {st} &middot; {esc(county)}</span>
    <h1 style="font-size:clamp(1.9rem,4.4vw,3.2rem)">{fmt(F["h1"])}</h1>
    <p class="lead" style="max-width:68ch">{esc(intro)}</p>
    <div class="hero-cta">
      <a class="btn btn-primary btn-lg" href="quote">Get a Free Quote</a>
      <a class="btn btn-outline btn-lg" href="{F["links"][0][1]}">{F["links"][0][0]}</a>
    </div>
  </div>
</section>
{"".join(sec[k] for k in order)}
{cta(f"Ready to order for {esc(V.lead_word(name))}?", "Tell us what you need and a real Meadow specialist will reply within one business day.")}"""
    (ROOT / path).write_text(page(path, title, desc, schemas, body))
    return path


# ---------------------------------------------------------------- hub + service pages
def build_hub():
    path = "service-areas.html"
    title = "Service Areas: NJ, NYC & the Tri-State Area | Meadow Prints & Embroidery"
    desc = ("Custom apparel, screen printing and embroidery for New Jersey, New York City, Westchester, Long Island "
            "and Connecticut from our Monmouth County, NJ shop.")

    def cards(region):
        return "".join(
            f'\n      <a class="card reveal" style="padding:22px" href="{town_href(slug)}"><h3 style="margin-bottom:6px">{esc(name)}</h3>'
            f'<p class="muted mb0" style="font-size:.92rem">{esc(place(slug)["county"])}, {place(slug)["st"]}</p></a>'
            for slug, name, *_ in TOWNS if place(slug)["region"] == region)

    groups = "".join(f"""
    <h2 class="center" style="margin:{'0' if i == 0 else '56px'} 0 24px">{esc(region)}</h2>
    <div class="grid g3">{cards(region)}
    </div>""" for i, region in enumerate(REGIONS))
    area_links = "".join(f'\n      <a class="chip" href="{href(p)}">{esc(label)}</a>' for p, label, *_ in AREAS)
    schemas = [business_ld(), breadcrumb_ld([("Home", "index.html"), ("Service Areas", path)])]
    body = f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="/">Home</a> / Service Areas</div>
    <span class="eyebrow">NJ, NYC &amp; the tri-state area</span>
    <h1>Custom apparel across the tri-state area</h1>
    <p class="lead" style="max-width:66ch">Meadow Prints &amp; Embroidery is based in Monmouth County, New Jersey and works with businesses, crews, teams and schools across New Jersey, New York City, Westchester, Long Island and Connecticut. We screen print and embroider custom t-shirts, work shirts, hoodies, hats and uniforms and deliver them wherever you are.</p>
    <div class="hero-cta">
      <a class="btn btn-primary btn-lg" href="quote">Get a Free Quote</a>
      <a class="btn btn-outline btn-lg" href="work-apparel">Work Apparel</a>
    </div>
    <div class="chip-row mt3">{area_links}
    </div>
  </div>
</section>

<section>
  <div class="container">{groups}
    <p class="center muted mt4" style="max-width:60ch;margin-left:auto;margin-right:auto">Don't see your town? We work with customers all over the tri-state area. <a href="quote">Ask us for a quote</a>.</p>
  </div>
</section>

<section class="band-cream">
  <div class="container">
    <div class="center" style="max-width:640px;margin:0 auto 44px">
      <span class="eyebrow">What we do</span>
      <h2>Services across the tri-state area</h2>
    </div>
    {service_grid()}
  </div>
</section>
{cta("Let's make something worth wearing", "Tell us your town, your quantity and your idea - we will take it from there.")}"""
    (ROOT / path).write_text(page(path, title, desc, schemas, body))
    return path


# Area landing pages: path, label, title, h1, lead, regions shown, schema area, FAQs
AREAS = [
    ("custom-apparel-new-jersey.html", "New Jersey",
     "Custom T-Shirts, Screen Printing & Embroidery in New Jersey | Meadow Prints",
     "Custom t-shirts, work shirts & embroidery for New Jersey",
     "Meadow Prints & Embroidery is a New Jersey custom apparel shop based in Monmouth County. We specialize in bulk work shirts and uniforms for contractors and trades, and we screen print and embroider for businesses, teams, schools and events in every corner of the state - North, Central and South Jersey.",
     ["Central Jersey & the Shore", "North Jersey", "South Jersey"], {"@type": "State", "name": "New Jersey"},
     [("Where in New Jersey are you located?",
       "We're based in Monmouth County. We don't have a walk-in storefront - orders are placed by phone, email or online."),
      ("Do you work with businesses outside Monmouth County?",
       "Yes. We serve all of New Jersey - North Jersey, Central Jersey and South Jersey - and deliver finished orders anywhere in the state.")]),
    ("custom-apparel-new-york-city.html", "New York City",
     "Custom T-Shirts, Work Shirts & Embroidery in NYC | Meadow Prints",
     "Custom t-shirts, work shirts & embroidery for New York City",
     "From our shop in New Jersey we make bulk crew shirts, hi-vis apparel, embroidered company uniforms, restaurant staff shirts and event apparel for businesses in Manhattan, Brooklyn, Queens, the Bronx and Staten Island.",
     ["New York City"], {"@type": "City", "name": "New York, New York"},
     [("Do you work with New York City businesses?",
       "Yes. We work with contractors, restaurants, offices and organizations in all five boroughs and deliver finished orders to your site, shop or office."),
      ("Where are you located?",
       "Our shop is in Monmouth County, New Jersey. We don't have a walk-in storefront - orders are placed by phone, email or online.")]),
    ("custom-apparel-westchester-ny.html", "Westchester",
     "Custom T-Shirts, Work Shirts & Embroidery in Westchester, NY | Meadow Prints",
     "Custom apparel for Westchester County",
     "We make embroidered company apparel, bulk crew shirts, hi-vis gear and team uniforms for businesses and organizations in White Plains, Yonkers, New Rochelle, Mount Vernon, Scarsdale, Rye, Port Chester, Mamaroneck, Tarrytown, Ossining, Peekskill, Mount Kisco and across Westchester County.",
     ["Westchester County, NY"], {"@type": "AdministrativeArea", "name": "Westchester County, New York"},
     [("Do you serve Westchester County?",
       "Yes. We work with businesses, crews, schools and teams throughout Westchester and deliver finished orders to you."),
      ("Where are you located?",
       "Our shop is in Monmouth County, New Jersey. Orders are placed by phone, email or online.")]),
    ("custom-apparel-long-island-ny.html", "Long Island",
     "Custom T-Shirts, Work Shirts & Embroidery on Long Island | Meadow Prints",
     "Custom apparel for Long Island",
     "We make bulk crew shirts for contractors and landscapers, embroidered company apparel, staff uniforms and team gear for businesses across Nassau and Suffolk Counties.",
     ["Long Island, NY"], {"@type": "AdministrativeArea", "name": "Long Island, New York"},
     [("Do you serve Long Island?",
       "Yes. We work with businesses and organizations in Nassau and Suffolk Counties and deliver finished orders to you."),
      ("Where are you located?",
       "Our shop is in Monmouth County, New Jersey. Orders are placed by phone, email or online.")]),
    ("custom-apparel-connecticut.html", "Connecticut",
     "Custom T-Shirts, Work Shirts & Embroidery in Connecticut | Meadow Prints",
     "Custom apparel for Connecticut",
     "We make embroidered company apparel, bulk work shirts, hi-vis gear and staff uniforms for businesses in Stamford, Greenwich, Norwalk, Bridgeport and across Fairfield County.",
     ["Connecticut"], {"@type": "State", "name": "Connecticut"},
     [("Do you serve Connecticut?",
       "Yes. We work with businesses and organizations in Fairfield County and beyond and deliver finished orders to you."),
      ("Where are you located?",
       "Our shop is in Monmouth County, New Jersey. Orders are placed by phone, email or online.")]),
]


def build_areas():
    paths = []
    for path, label, title, h1, lead, regions, area, faqs in AREAS:
        faqs = faqs + [("What's the best way to start a company or crew order?",
                        "Send a quote request or call (732) 763-6078 with the garments, rough quantity and your logo. You'll get a quote and a free digital proof within 24 hours.")]
        desc = lead.split(". ")[0] + ". Bulk work shirts, free proof in 24 hours."
        schemas = [
            service_ld(f"Custom apparel, screen printing and embroidery in {label}", path, area, desc),
            breadcrumb_ld([("Home", "index.html"), ("Service Areas", "service-areas.html"), (label, path)]),
            faq_ld([(q, strip_tags(a)) for q, a in faqs]),
        ]
        groups = "".join(f"""
    <h3 class="mt3" style="margin-bottom:12px">{esc(region)}</h3>
    <div class="chip-row" style="justify-content:center">{"".join(f'<a class="chip" href="{town_href(t[0])}">{esc(t[1])}</a>' for t in TOWNS if place(t[0])["region"] == region)}
    </div>""" for region in regions)
        others = "".join(f'\n      <a class="chip" href="{href(p)}">{esc(l)}</a>' for p, l, *_ in AREAS if p != path)
        body = f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="/">Home</a> / <a href="service-areas">Service Areas</a> / {esc(label)}</div>
    <span class="eyebrow">{esc(label)} custom apparel</span>
    <h1>{esc(h1)}</h1>
    <p class="lead" style="max-width:66ch">{esc(lead)}</p>
    <div class="hero-cta">
      <a class="btn btn-primary btn-lg" href="quote">Get a Free Quote</a>
      <a class="btn btn-outline btn-lg" href="tel:+17327636078">Call (732) 763-6078</a>
    </div>
  </div>
</section>

<section class="band-cream">
  <div class="container">
    <div class="center" style="max-width:640px;margin:0 auto 44px">
      <span class="eyebrow">What we do</span>
      <h2>Printing &amp; embroidery services</h2>
    </div>
    {service_grid()}
  </div>
</section>

<section>
  <div class="container center">
    <span class="eyebrow">Where we work</span>
    <h2>Towns we serve in {esc(label)}</h2>{groups}
    <h3 class="mt4" style="margin-bottom:12px">Also serving</h3>
    <div class="chip-row" style="justify-content:center">{others}
    </div>
  </div>
</section>

<section class="band-cream">
  <div class="container" style="max-width:820px">
    <h2 style="margin-bottom:20px">{esc(label)} custom apparel FAQ</h2>
    {accordion(faqs)}
  </div>
</section>
{cta("Ready to get started?", "Tell us your town, your quantity and your logo and we'll reply within one business day.")}"""
        (ROOT / path).write_text(page(path, title, desc, schemas, body))
        paths.append(path)
    return paths


def build_service(path, name, title, desc, eyebrow, h1, lead, best_for, photo, photo_alt, sections, faqs):
    schemas = [
        service_ld(f"{name} in Monmouth County, NJ", path,
                   {"@type": "AdministrativeArea", "name": "Monmouth County, New Jersey"}, desc),
        breadcrumb_ld([("Home", "index.html"), (name, path)]),
        faq_ld([(q, strip_tags(a)) for q, a in faqs]),
    ]
    best = "".join(f"\n        <li>{b}</li>" for b in best_for)
    cards = "".join(
        f'\n      <div class="card reveal" style="padding:26px"><h3>{h}</h3><p class="muted mb0">{p}</p></div>' for h, p in sections)
    top = [t[0] for t in TOWNS[:12]]
    body = f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="/">Home</a> / {name}</div>
    <span class="eyebrow">{eyebrow}</span>
    <h1>{h1}</h1>
    <p class="lead" style="max-width:66ch">{lead}</p>
    <div class="hero-cta">
      <a class="btn btn-primary btn-lg" href="quote">Get a Free Quote</a>
      <a class="btn btn-outline btn-lg" href="products">Browse Products</a>
    </div>
  </div>
</section>

<section class="container split">
  <div class="reveal">
    <span class="eyebrow">Best for</span>
    <h2>When {name.lower()} is the right call</h2>
    <ul class="checklist mt2">{best}
    </ul>
    <div class="hero-cta"><a class="btn btn-primary" href="quote">Price My Order</a><a class="btn btn-outline" href="gallery">See Our Work</a></div>
  </div>
  <div class="card reveal" style="padding:0;overflow:hidden"><img src="images/products/{photo}.jpg?v=8" alt="{photo_alt}" loading="lazy" style="width:100%;height:100%;object-fit:cover;display:block;aspect-ratio:4/3"></div>
</section>

<section class="band-cream">
  <div class="container">
    <div class="center" style="max-width:640px;margin:0 auto 44px">
      <span class="eyebrow">The details</span>
      <h2>What you get with Meadow</h2>
    </div>
    <div class="grid g3">{cards}
    </div>
  </div>
</section>

<section>
  <div class="container" style="max-width:820px">
    <h2 style="margin-bottom:20px">{name} FAQ</h2>
    {accordion(faqs)}
  </div>
</section>

<section class="band-cream">
  <div class="container center">
    <span class="eyebrow">Monmouth County, NJ</span>
    <h2>{name} near you</h2>
    <div class="chip-row mt3" style="justify-content:center">{town_chips(top)}
      <a class="chip" href="service-areas">All service areas</a>
    </div>
  </div>
</section>
{cta("Have a project in mind?", "Send us your logo and quantity and we will reply within one business day with a quote and a mockup.")}"""
    (ROOT / path).write_text(page(path, title, desc, schemas, body))
    return path


def build_services():
    out = []
    out.append(build_service(
        "screen-printing.html", "Screen Printing",
        "Screen Printing in Monmouth County, NJ | Meadow Prints & Embroidery",
        "Custom screen printing in Monmouth County, NJ for t-shirts, hoodies and team gear. Bold, durable prints and a free proof in 24 hours. Get a free quote.",
        "Monmouth County, NJ",
        "Screen printing in Monmouth County, NJ",
        "Screen printing is the classic way to put a bold, long-lasting design on a shirt. We print tees, hoodies, tanks and team gear for Monmouth County businesses, schools, leagues and events, and the more you order the less each piece costs.",
        ["Orders of 12 pieces or more, where it gives the best value per shirt",
         "Bold logos and designs with a few solid colors",
         "Team shirts, event tees, staff uniforms and fundraisers",
         "Prints that need to hold up to heavy wear and washing"],
        "IMG_0835", "Run of screen-printed t-shirts by Meadow Prints &amp; Embroidery in Monmouth County, NJ",
        [("Free art review", "Send a logo, a sketch or a rough idea. We clean it up and get it print-ready at no charge."),
         ("Proof in 24 hours", "You see exact colors, size and placement on a digital proof before anything is printed."),
         ("Printed in-house", "Your order is printed by our own team, so quality and timing stay in our hands."),
         ("Front, back and sleeve prints", "Left chest, full front, full back and sleeve locations can be combined on one garment."),
         ("Mix sizes freely", "Adult and youth sizes can go in the same order, and we confirm print sizing for each."),
         ("Rush when you need it", "Standard turnaround is about two weeks after proof approval, with rush options in as few as 3 days.")],
        [("How many shirts do I need to order for screen printing?",
          "Screen printing is most cost-effective at 12 pieces and up. For smaller quantities we will usually recommend direct-to-garment printing or embroidery instead."),
         ("How much does screen printing cost?",
          "It depends on the garment, the number of ink colors and the quantity - the more you order, the lower the price per piece. <a href=\"quote\">Request a free quote</a> and we will price your exact project."),
         ("Can you screen print on hoodies and other garments?",
          "Yes. We print tees, long sleeves, tanks, hoodies, crewneck sweatshirts and many bags and performance fabrics."),
         ("Do you serve my town?",
          "We're based in Monmouth County, NJ and serve New Jersey, New York City and the tri-state area. See our <a href=\"service-areas\">service areas</a>.")]))
    out.append(build_service(
        "custom-t-shirts.html", "Custom T-Shirts",
        "Custom T-Shirts in Monmouth County, NJ | Meadow Prints & Embroidery",
        "Custom t-shirts in Monmouth County, NJ for teams, businesses, schools, events and families. Screen printed, DTG or embroidered with free design help. Get a free quote.",
        "Monmouth County, NJ",
        "Custom t-shirts in Monmouth County, NJ",
        "Need shirts for a team, a staff, a fundraiser or a family reunion? We make custom t-shirts for groups all over Monmouth County - one shirt or five hundred - and help you pick the right blank and print method for your budget.",
        ["Business and staff shirts with your logo",
         "Team, club, class and spirit wear",
         "Events: 5Ks, fundraisers, reunions, bachelorette trips and birthdays",
         "Merch for shops, bands, gyms and restaurants"],
        "IMG_9817", "Folded two-color custom t-shirts by Meadow Prints &amp; Embroidery in Monmouth County, NJ",
        [("Hundreds of blanks", "Heavy cotton, soft ringspun, tri-blend and performance tees from brands like Gildan, Bella+Canvas and Next Level."),
         ("The right print method", "Screen printing for bigger runs, direct-to-garment for full-color or small orders, embroidery for a premium look."),
         ("Free design help", "No designer? Tell us the idea and we will mock it up for you."),
         ("No minimum on many items", "Order a handful or a few hundred. We will tell you where the price breaks are."),
         ("Adult and youth sizes", "Mix sizes and even shirt colors in a single order."),
         ("Happiness guarantee", "If something is not right with your order and you tell us within 7 days, we reprint it or refund it.")],
        [("What is the minimum order for custom t-shirts?",
          "Many products have no minimum. Screen printing is best at 12 pieces and up; smaller orders are usually done with direct-to-garment printing."),
         ("How long do custom t-shirts take?",
          "About two weeks after you approve your proof. Rush production is available in as few as 3 days."),
         ("Can you help with my design?",
          "Yes. Every order includes a free art review, and we can create a mockup from a rough idea or an existing logo."),
         ("Where are you located?",
          "Meadow Prints &amp; Embroidery is based in Monmouth County, New Jersey, and serves the tri-state area. See our <a href=\"service-areas\">service areas</a>.")]))
    return out


# ---------------------------------------------------------------- existing pages
EXISTING = {
    "index.html": (
        "Custom T-Shirts, Work Shirts & Embroidery | Monmouth County, NJ",
        "Monmouth County, NJ custom apparel shop: bulk work shirts and uniforms for contractors and trades, plus screen printing and embroidery for teams and events.",
        None),
    "products.html": (
        "Custom Apparel Catalog: Tees, Hoodies & Hats | Monmouth County, NJ",
        "Browse customizable t-shirts, hoodies, hats, bags, polos and promo items from Meadow Prints & Embroidery in Monmouth County, NJ. Add your logo and get a free proof.",
        "Products"),
    "product.html": (
        "Custom Apparel Product Details | Meadow Prints & Embroidery",
        "Request a quote on this custom product from Meadow Prints & Embroidery in Monmouth County, NJ. Tell us your quantity and email us your logo - mockup back within 24 hours.",
        None),
    "embroidery.html": (
        "Custom Embroidery in Monmouth County, NJ | Meadow Prints & Embroidery",
        "Custom embroidery in Monmouth County, NJ for polos, hats, jackets and bags. Premium stitched logos, free digitizing, no rush fees. Get a free embroidery quote.",
        "Custom Embroidery"),
    "use-cases.html": (
        "Custom Apparel for Businesses, Schools & Teams | Monmouth County, NJ",
        "Custom shirts and gear for Monmouth County businesses, schools, clubs, events, families and sports teams. Free design help from Meadow Prints & Embroidery.",
        "Use Cases"),
    "gallery.html": (
        "Our Work - Custom Apparel & Embroidery Portfolio | Monmouth County, NJ",
        "Real custom t-shirts, embroidered hats, polos and workwear made by Meadow Prints & Embroidery for Monmouth County, NJ businesses, teams and crews.",
        "Our Work"),
    "how-it-works.html": (
        "How Ordering Custom Apparel Works | Meadow Prints, Monmouth County",
        "How ordering custom printed and embroidered apparel works at Meadow Prints & Embroidery in Monmouth County, NJ: request, free proof, production and delivery.",
        "How It Works"),
    "about.html": (
        "About Meadow Prints & Embroidery | Monmouth County, NJ",
        "Meadow Prints & Embroidery is an independent custom apparel shop in Monmouth County, NJ, founded in 2024 by Roger Padalec. Screen printing and embroidery done with care.",
        "About"),
    "faq.html": (
        "Custom Apparel FAQ - Minimums, Turnaround & Artwork | Meadow Prints",
        "Answers about ordering custom apparel from Meadow Prints & Embroidery in Monmouth County, NJ: minimums, quotes, turnaround, artwork, embroidery and shipping.",
        "Help & FAQ"),
    "quote.html": (
        "Get a Free Custom Apparel Quote | Monmouth County, NJ | Meadow Prints",
        "Get a free, no-pressure quote for custom printed or embroidered apparel in Monmouth County, NJ. A Meadow specialist replies within one business day.",
        "Get a Quote"),
    "contact.html": (
        "Contact Meadow Prints & Embroidery | Monmouth County, NJ",
        "Contact Meadow Prints & Embroidery, a custom apparel, screen printing and embroidery shop serving all of Monmouth County, NJ. We reply within one business day.",
        "Contact"),
}


def faq_pairs_from_page(src):
    pairs = re.findall(r'<button class="acc-head">(.*?)<span class="chev">.*?<div class="acc-body-inner">(.*?)</div></div></div>', src, re.S)
    return [(strip_tags(q), strip_tags(a)) for q, a in pairs]


def patch_existing():
    for path, (title, desc, crumb) in EXISTING.items():
        f = ROOT / path
        src = f.read_text()
        schemas = []
        if path in ("index.html", "contact.html", "about.html"):
            schemas.append(business_ld())
        if path == "index.html":
            schemas.append({"@context": "https://schema.org", "@type": "WebSite", "name": BUSINESS["name"], "url": BASE + "/"})
        if crumb:
            schemas.append(breadcrumb_ld([("Home", "index.html"), (crumb, path)]))
        if path == "embroidery.html":
            schemas.append(service_ld("Custom embroidery in Monmouth County, NJ", path,
                                      {"@type": "AdministrativeArea", "name": "Monmouth County, New Jersey"}, desc))
        if path == "faq.html":
            schemas.append(faq_ld(faq_pairs_from_page(src)))
        block = seo_block(path, title, desc, schemas)
        if "<!-- seo:start" in src:
            src = re.sub(r"<!-- seo:start.*?<!-- seo:end -->", lambda m: block, src, count=1, flags=re.S)
        else:
            src, n = re.subn(r"<title>.*?</title>\s*<meta name=\"description\"[^>]*>", lambda m: block, src, count=1, flags=re.S)
            assert n == 1, path
        src = re.sub(r'<link rel="preconnect" href="https://fonts\.(?:googleapis|gstatic)\.com"[^>]*>\n?', '', src)
        src = re.sub(r'<link href="https://fonts\.googleapis\.com/css2\?[^"]*" rel="stylesheet">', FONTS, src, count=1)
        if FONTS not in src:   # every page must load the fonts itself (styles.css no longer imports them)
            src = src.replace('<link rel="stylesheet" href="css/styles.css', FONTS + '\n<link rel="stylesheet" href="css/styles.css', 1)
        src = re.sub(r"((?:css|js)/[a-z-]+\.(?:css|js)\?v=)\d+", lambda m: m.group(1) + ASSET_V, src)
        f.write_text(src)


# ---------------------------------------------------------------- sitemap / robots
def build_sitemap(extra, catalog):
    pages = [("index.html", "1.0"), ("products.html", "0.8"), ("embroidery.html", "0.9"), ("screen-printing.html", "0.9"),
             ("custom-t-shirts.html", "0.9"), ("service-areas.html", "0.9"), ("use-cases.html", "0.7"), ("gallery.html", "0.7"),
             ("how-it-works.html", "0.6"), ("about.html", "0.6"), ("faq.html", "0.6"), ("quote.html", "0.8"), ("contact.html", "0.7")]
    pages += [(p, "0.8") for p in extra]
    pages += [(p, "0.7") for p in catalog["listings"]]
    pages += [(p, "0.5") for p in catalog["products"]]
    rows = "".join(
        f"\n  <url><loc>{url(p)}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>" for p, pr in pages)
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{rows}\n</urlset>\n')
    return len(pages)


AI_BOTS = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "anthropic-ai",
           "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "Amazonbot", "DuckAssistBot",
           "Meta-ExternalAgent", "CCBot", "cohere-ai", "YouBot"]


def build_robots():
    bots = "\n".join(f"User-agent: {b}" for b in AI_BOTS)
    (ROOT / "robots.txt").write_text(
        "# Meadow Prints & Embroidery - everything on this site is public and may be crawled.\n"
        "User-agent: *\nAllow: /\n\n"
        "# AI search engines and assistants are welcome to read and cite this site.\n"
        f"{bots}\nAllow: /\n\n"
        f"Sitemap: {BASE}/sitemap.xml\n")


def build_llms(catalog):
    b = BUSINESS
    towns = "\n\n".join(f"### {region}\n\n" + "\n".join(f"- [{name}]({url(town_file(slug))})" for slug, name, *_ in TOWNS if place(slug)["region"] == region)
                          for region in REGIONS)
    towns = "\n".join(f"- [{label}]({url(p)})" for p, label, *_ in AREAS) + "\n\n" + towns
    brands = "\n".join(f"- [{name}]({BASE}/brands/{slug}): {count} styles" for name, slug, count, _ in catalog["brands"])
    import work_pages
    import guide_pages
    work_md = "\n".join(f"- [{name} uniforms]({BASE}/work-apparel/{slug})" for slug, name, *_ in work_pages.INDUSTRIES)
    guides_md = "\n".join(f"- [{g[5]}]({url(guide_pages.guide_path(g[0]))}): {g[4]}" for g in guide_pages.GUIDES)
    text = f"""# {b["name"]}

> {b["legal"]} is a custom apparel shop in Monmouth County, New Jersey. It screen prints, embroiders and direct-to-garment prints t-shirts, polos, hoodies, jackets, hats, bags and workwear for businesses, teams, schools and events. There is no walk-in storefront; customers order by phone, email or the website and receive a free digital proof before anything is produced.

## Key facts

- Location: based in Monmouth County, New Jersey; serves New Jersey, New York City, Westchester, Long Island and Connecticut
- Phone: (732) 763-6078
- Email: {b["email"]}
- Hours: Monday-Friday 8am-7pm, Saturday 10am-4pm, closed Sunday (Eastern Time)
- Founded: {b["founded"]} by {b["founder"]}, {b["founder_title"]}
- Pricing: quoted per order; there are no list prices on the site
- Proof: free digital proof within 24 hours; nothing is printed or stitched until the customer approves it
- Turnaround: about two weeks after proof approval; rush production in as few as 3 days
- Minimums: none on many products; screen printing is most cost-effective at 12 pieces or more
- Artwork: customers email their logo or design to {b["email"]}; art review and embroidery digitizing are free
- Catalog: {catalog["count"]:,} blank styles, none sold undecorated

## Services

- [Custom embroidery]({url("embroidery.html")}): stitched logos on polos, hats, jackets and bags
- [Screen printing]({url("screen-printing.html")}): bold, durable prints for orders of 12 or more
- [Custom t-shirts]({url("custom-t-shirts.html")}): tees for teams, events, businesses and families
- [Who we work with]({url("use-cases.html")}): businesses, schools and clubs, events, families, sports teams

## Work apparel for companies and trades

Meadow Prints focuses on crew and company orders: work tees, hi-vis and ANSI safety apparel, Carhartt workwear, polos, jackets and hats, with bulk pricing and the customer's logo kept on file for reorders.

- [Work shirts and company uniforms]({url("work-apparel.html")})
- [Bulk custom t-shirts]({url("bulk-t-shirts.html")})
- [Hi-vis safety apparel with logo]({url("hi-vis-safety-apparel.html")})
{work_md}

## Teams, schools and events

- [Team uniforms]({url("team-uniforms.html")})
- [School spirit wear]({url("school-spirit-wear.html")})
- [Fundraiser shirts]({url("fundraiser-shirts.html")})
- [Event and reunion shirts]({url("event-shirts.html")})

## Ordering

- [Get a free quote]({url("quote.html")})
- [How ordering works]({url("how-it-works.html")})
- [FAQ]({url("faq.html")})
- [Contact]({url("contact.html")})

## Guides

Buying guides that answer common questions about decoration methods, pricing, sizing, timelines and workwear. [All guides]({url("guides.html")})

{guides_md}

## Product catalog

- [All products]({url("products.html")})
- [T-shirts]({BASE}/products/t-shirts), [polos and activewear]({BASE}/products/polos), [hoodies and fleece]({BASE}/products/hoodies), [jackets and vests]({BASE}/products/jackets), [woven shirts]({BASE}/products/woven-shirts), [pants and shorts]({BASE}/products/pants-shorts), [hats and caps]({BASE}/products/hats), [bags and totes]({BASE}/products/bags), [promo and gifts]({BASE}/products/promo)

## Brands

{brands}

## Service areas (New Jersey and the tri-state area)

{towns}

## Other pages

- [About]({url("about.html")})
- [Our work (photo gallery)]({url("gallery.html")})
- [Service areas overview]({url("service-areas.html")})
- [Sitemap]({BASE}/sitemap.xml)
- [Full details for AI assistants]({BASE}/llms-full.txt)
"""
    (ROOT / "llms.txt").write_text(text)


def build_404():
    four = "M70 30H130V150H150V186H130V230H92V186H0V152Z M92 150V78L50 150Z"
    zero = ("M60 30H90A60 60 0 0 1 150 90V170A60 60 0 0 1 90 230H60A60 60 0 0 1 0 170V90A60 60 0 0 1 60 30Z "
            "M75 68A37 37 0 0 1 112 105V155A37 37 0 0 1 75 192A37 37 0 0 1 38 155V105A37 37 0 0 1 75 68Z")
    digits = [(four, 30), (zero, 225), (four, 420)]
    masks = "".join(
        f'<mask id="nf-m{i}" maskUnits="userSpaceOnUse" x="-20" y="0" width="200" height="260">'
        f'<rect class="nf-sweep nf-d{i}" x="-6" y="24" width="162" height="212" fill="#fff"/></mask>'
        f'<mask id="nf-r{i}" maskUnits="userSpaceOnUse" x="-20" y="0" width="200" height="260">'
        f'<path class="nf-run nf-d{i}" pathLength="1" d="{d}" fill="none" stroke="#fff" stroke-width="14"/></mask>'
        for i, (d, x) in enumerate(digits))
    glyphs = "".join(
        f'<path class="nf-satin" mask="url(#nf-m{i})" transform="translate({x} 0)" d="{d}"/>'
        f'<path class="nf-edge" mask="url(#nf-r{i})" transform="translate({x} 0)" d="{d}"/>'
        for i, (d, x) in enumerate(digits))
    body = f"""
<section class="page-hero nf-hero">
  <div class="container nf-grid">
    <div class="nf-copy">
      <span class="eyebrow">Error 404 &middot; Dropped stitch</span>
      <h1>We dropped a stitch.</h1>
      <p class="lead">This page came unthreaded. It moved, or the link has a typo. Pick a spot below and we will get you back on track, or call us at <a href="tel:+17327636078">(732) 763-6078</a>.</p>
      <p class="nf-path" aria-live="polite"><span>Missing:</span> <code id="nf-missing">this page</code></p>
      <div class="hero-cta">
        <a class="btn btn-primary btn-lg" href="/">Home</a>
        <a class="btn btn-outline btn-lg" href="products">Browse Products</a>
        <a class="btn btn-accent btn-lg" href="quote">Get a Free Quote</a>
      </div>
    </div>
    <button type="button" class="nf-patch" id="nf-patch" aria-label="Tap to restitch the 404 patch">
      <svg viewBox="0 0 600 300" role="img" aria-labelledby="nf-t">
        <title id="nf-t">An embroidered 404 patch with a loose thread and needle</title>
        <defs>
          <pattern id="nf-sat" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(38)">
            <rect width="8" height="8" fill="#ff2e7e"/>
            <rect width="3" height="8" fill="#ff6aa4"/>
            <rect x="6.5" width="1.5" height="8" fill="#c81a5e"/>
          </pattern>
          {masks}
        </defs>
        <g transform="translate(0 10)">{glyphs}</g>
        <g class="nf-thread">
          <path d="M550 240C574 246 590 258 580 272S560 292 582 298" fill="none" stroke="#2bb8ec" stroke-width="3" stroke-linecap="round"/>
          <g transform="translate(582 298) rotate(-70)">
            <rect x="-3" y="-2.5" width="58" height="5" rx="2.5" fill="#dfe4ee"/>
            <ellipse cx="46" cy="0" rx="5" ry="1.4" fill="#050c22"/>
          </g>
        </g>
      </svg>
      <span class="nf-hint" aria-hidden="true">Tap to restitch</span>
    </button>
  </div>
</section>

<section>
  <div class="container">
    <h2 class="nf-h2">Popular spots</h2>
    <div class="nf-chips">
      <a class="chip" href="custom-t-shirts">Custom T-Shirts</a>
      <a class="chip" href="embroidery">Embroidery</a>
      <a class="chip" href="screen-printing">Screen Printing</a>
      <a class="chip" href="work-apparel">Work Apparel</a>
      <a class="chip" href="team-uniforms">Team Uniforms</a>
      <a class="chip" href="gallery">Our Work</a>
      <a class="chip" href="guides">Guides</a>
      <a class="chip" href="faq">FAQ</a>
      <a class="chip" href="contact">Contact</a>
    </div>
    {service_grid()}
  </div>
</section>
"""
    script = """<script>
(function(){
  var p = location.pathname; if (p && p !== "/404" && p !== "/404.html") document.getElementById("nf-missing").textContent = p;
  var b = document.getElementById("nf-patch");
  b.addEventListener("click", function(){ b.classList.remove("nf-go"); void b.offsetWidth; b.classList.add("nf-go"); });
  b.classList.add("nf-go");
})();
</script>
"""
    html = page("404.html", "Page Not Found | Meadow Prints & Embroidery", "The page you were looking for could not be found.", [], body, script)
    html = html.replace('<meta name="robots" content="index,follow,max-image-preview:large">', '<meta name="robots" content="noindex">')
    html = html.replace('<meta name="viewport" content="width=device-width, initial-scale=1">',
                        '<meta name="viewport" content="width=device-width, initial-scale=1">\n<base href="/">')
    html = re.sub(r'<link rel="canonical"[^>]*>\n', "", html)
    (ROOT / "404.html").write_text(html)


PRELOAD = '<script>try{if(!sessionStorage.getItem("mp-intro")){document.documentElement.classList.add("mp-preload");sessionStorage.setItem("mp-intro","1")}}catch(e){}</script>'


def add_preloader():
    """Put the once-per-session preloader flag in the <head> of every page (generated and hand-written)."""
    import re as _re
    n = 0
    for f in ROOT.rglob("*.html"):
        if "node_modules" in f.parts or ".git" in f.parts:
            continue
        h = f.read_text()
        if "mp-intro" in h:
            continue
        h2, k = _re.subn(r'(<link rel="stylesheet" href="(?:/)?css/styles\.css[^"]*">)', r"\1\n" + PRELOAD.replace("\\", "\\\\"), h, count=1)
        if k:
            f.write_text(h2)
            n += 1
    return n


def main():
    import sys
    import catalog_pages
    for pattern in ("custom-apparel-*-nj.html", "custom-apparel-*-ny.html", "custom-apparel-*-ct.html"):
        for old in ROOT.glob(pattern):
            old.unlink()
    photos = gallery()
    towns = [build_town(i, t, photos) for i, t in enumerate(TOWNS)]
    build_hub()
    towns += build_areas()
    build_services()
    patch_existing()
    import ai_pages
    ai_pages.fill_facts(ROOT)
    catalog = catalog_pages.build(sys.modules[__name__], ROOT)
    import legal_pages
    legal = legal_pages.build(sys.modules[__name__])
    import work_pages
    work = work_pages.build(sys.modules[__name__])
    import more_pages
    more = more_pages.build(sys.modules[__name__])
    import guide_pages
    guides = guide_pages.build(sys.modules[__name__])
    import quiz_page
    quiz = quiz_page.build(sys.modules[__name__])
    total = build_sitemap(work + more + guides + towns + legal + quiz, catalog)
    build_robots()
    build_llms(catalog)
    import work_pages
    ai_pages.build_llms_full(sys.modules[__name__], [
        ("Services", ["custom-t-shirts.html", "screen-printing.html", "embroidery.html", "bulk-t-shirts.html", "hi-vis-safety-apparel.html"]),
        ("Work apparel for companies and trades", ["work-apparel.html"] + [f"work-apparel/{s}.html" for s, *_ in work_pages.INDUSTRIES]),
        ("Teams, schools and events", ["team-uniforms.html", "school-spirit-wear.html", "fundraiser-shirts.html", "event-shirts.html"]),
        ("Guides", guides[1:]),
        ("Frequently asked questions", ["faq.html"]),
        ("Service areas", ["custom-apparel-new-jersey.html"] + [town_file(t[0]) for t in TOWNS]),
    ])
    ai_pages.write_indexnow_key(ROOT)
    build_404()
    add_preloader()
    print(f"built {len(towns)} town pages, hub, 2 service pages, {len(catalog['listings'])} catalog landing pages, "
          f"{len(catalog['products'])} product pages; patched {len(EXISTING)} existing pages; sitemap has {total} URLs")


if __name__ == "__main__":
    main()
