#!/usr/bin/env python3
"""Generate the static service pages in frontend/public/services/.

Each page is plain HTML (fully readable by Google and AI crawlers without
JavaScript), styled by /assets/insights.css + /assets/services.css.

Edit the PAGES content below, then run:
    python3 scripts/build_service_pages.py
and commit the regenerated HTML.

Only state facts that are true. Prices: only the show-unit package has a
published price; everything else is "quoted per project" until the owner
gives a figure.
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "frontend" / "public"
SITE = "https://virtualproperty.my"
UPDATED = "2026-12-11"
WA = "https://wa.me/60172029996?text="
ORG = {
    "@type": "Organization",
    "@id": SITE + "/#org",
    "name": "VirtualProperty.my",
    "legalName": "Novo Reperio Sdn Bhd",
    "url": SITE + "/",
    "logo": SITE + "/vp-icon.png",
}

PROJECTS = {
    "pavonia": ("Pavonia, Shah Alam", "Worldwide Holdings Berhad",
                "A 3D-rendered virtual show unit of a low-density residential enclave.",
                "/experiences/pavonia-worldwide-holdings.jpg",
                "https://my.treedis.com/tour/pavonia-worldwide"),
    "royallexis": ("Royal Lexis", "KL Metro Group",
                   "A residential 360° virtual tour buyers explore room by room.",
                   "/experiences/royal-lexis-kl-metro.jpg",
                   "/360tour/royallexis/"),
    "maeps": ("MAEPS, Serdang", "Malaysia Agro Exposition Park Serdang",
              "A large commercial site captured as a 360° tour with aerial views.",
              "/experiences/maeps-serdang.jpg",
              "https://novoreperio.com/360tour/maeps/"),
    "peellane": ("Peel Lane", "Development",
                 "A development brought to life in immersive 360° with CGI and aerial views.",
                 "/experiences/peel-lane.jpg",
                 "https://novoreperio.com/360tour/peel-lane/"),
}

LIVE_TOURS = [
    ("Royal Lexis", "/360tour/royallexis/"),
    ("Hijauan", "/360tour/hijauan/"),
    ("Lexis Hibiscus 2", "/360tour/lexis-hibiscus-2/"),
    ("D'Halona", "/D_Halona/"),
    ("Parkland Avenue by the Sea", "/360tour/parkland/parkland-avenue-by-the-sea/"),
]

SERVICES = [
    ("virtual-show-unit", "Virtual Show Unit",
     "A walkable 3D show unit buyers open on any phone, before or after the gallery is built. Matterport show unit from RM3,599."),
    ("matterport-virtual-tour", "Matterport Virtual Tours",
     "Measurable Matterport Digital Twins of show units, completed units and commercial space, by a Certified Service Partner."),
    ("360-virtual-tour", "360° Virtual Tours",
     "Connected 360° panoramas, including drone aerials, for developments, large sites and listings."),
    ("3d-rendering", "3D Rendering & CGI",
     "Photoreal exterior and interior renders, walkthrough animation and virtual staging for pre-launch projects."),
]

CREDS = ("VirtualProperty.my is the property service of Novo Reperio Sdn Bhd, a Malaysian spatial "
         "technology studio at Solaris Mont Kiara, Kuala Lumpur, with 12+ years of reality capture "
         "and 400+ projects delivered. Novo Reperio is a Matterport Certified Service Partner with "
         "MDEC Malaysia Digital status.")

PAGES = [
    {
        "slug": "virtual-show-unit",
        "name": "Virtual Show Unit",
        "title": "Virtual Show Unit Malaysia, from RM3,599 | VirtualProperty.my",
        "description": "Virtual show units for Malaysian developers: a walkable 3D show unit on any phone. Matterport-scanned from RM3,599 incl. hosting, or rendered before it's built.",
        "h1": "Virtual Show Unit for Property Developers in Malaysia",
        "eyebrow": "Services · Virtual Show Unit",
        "dek": "Let every buyer walk your show unit from their phone, including the ones who never make it to the sales gallery.",
        "service_type": "Virtual show unit",
        "price": "3599",
        "image": "/experiences/pavonia-worldwide-holdings.jpg",
        "image_alt": "A 3D-rendered virtual show unit for the Pavonia development in Shah Alam",
        "answer": "A <strong>virtual show unit</strong> is a walkable 3D or 360° version of your show unit that buyers open on any phone, tablet or laptop. VirtualProperty.my builds them for Malaysian developers in two ways: by scanning a finished show unit with Matterport, or by rendering it in 3D before it's built. A Matterport-scanned show unit starts from <strong>RM3,599</strong>, including one year of hosting; rendered show units are quoted per project.",
        "facts": [("From RM3,599", "Matterport show unit"), ("1 year", "Hosting included"), ("Any device", "Phone, tablet, laptop, VR"), ("Pre- or post-build", "Rendered or scanned")],
        "body": """
<h2 id="who">Who it's for</h2>
<ul>
<li><strong>Developers before launch</strong>: open bookings while the gallery is still being fitted out, using a rendered show unit.</li>
<li><strong>Developers after the gallery opens</strong>: put the real, scanned show unit in front of buyers who can't visit, including overseas buyers.</li>
<li><strong>Sales galleries and agents</strong>: send a WhatsApp link after the first call, so only interested buyers book a viewing.</li>
</ul>

<h2 id="options">Two ways to build it</h2>
<table>
<tr><th></th><th>Scanned show unit</th><th>Rendered show unit</th></tr>
<tr><td>When</td><td>The show unit is built and furnished</td><td>Before the show unit exists</td></tr>
<tr><td>How</td><td>Matterport scan of the real unit, turned into a Digital Twin</td><td>3D model from your architectural drawings, interior design and materials</td></tr>
<tr><td>Buyers see</td><td>The actual unit, room by room, with dollhouse and floor plan views</td><td>A photoreal unit with the finishes you specify</td></tr>
<tr><td>Best for</td><td>Proof and trust: what you see is what was built</td><td>Speed to market and pre-launch campaigns</td></tr>
</table>
<p>Many developers do both: a rendered unit for the pre-launch campaign, then a scanned unit once the gallery opens. See <a href="/services/matterport-virtual-tour/">Matterport virtual tours</a> and <a href="/services/3d-rendering/">3D rendering</a>.</p>

<h2 id="get">What you get</h2>
<ul>
<li>A walkable show unit on its own link, ready to share on WhatsApp, email and social media</li>
<li>Embed code for your project website, microsite or property portal listing</li>
<li>Highlight tags on key features, such as finishes, appliances and views</li>
<li>One year of hosting in the RM3,599 Matterport show unit package</li>
</ul>

<h2 id="how">How it works</h2>
<ol class="steps">
<li><strong>Scope.</strong> Tell us the unit type, size and launch date on WhatsApp or through the quote form. We confirm whether to scan or render, and the price.</li>
<li><strong>Capture or model.</strong> We scan the show unit on site, or build it in 3D from your drawings and finishes.</li>
<li><strong>Review.</strong> You check the tour and request changes before it goes live.</li>
<li><strong>Launch.</strong> You receive the link and embed code, and the tour is live for your campaign.</li>
</ol>

<h2 id="price">Pricing</h2>
<div class="price"><b>From RM3,599</b><p>Matterport virtual show unit: a scanned show unit tour, including one year of cloud hosting. Rendered show units and multi-unit projects are quoted per project.</p><a class="btn grad" href="/#start">Get a quote →</a></div>
""",
        "projects": ["pavonia", "royallexis"],
        "faq": [
            ("What is a virtual show unit?", "A virtual show unit is an interactive 3D or 360° version of a property show unit that buyers can walk through online, on a phone, tablet or laptop, without visiting the sales gallery."),
            ("How much does a virtual show unit cost in Malaysia?", "A Matterport-scanned virtual show unit from VirtualProperty.my starts from RM3,599, including one year of hosting. Rendered show units and projects with several unit types are quoted per project."),
            ("Can you make a virtual show unit before the show unit is built?", "Yes. We render the unit in 3D from your architectural drawings, interior design and material choices, so buyers can walk it before the physical show unit exists."),
            ("Can buyers open it on WhatsApp?", "Yes. Each show unit has its own link that opens in the phone's browser, so sales teams can send it on WhatsApp, email or social media. No app is needed."),
            ("Does a virtual show unit replace the sales gallery?", "No. It brings more buyers to the sales gallery. Buyers who have already walked the unit online arrive informed, and remote and overseas buyers can still take part."),
        ],
    },
    {
        "slug": "matterport-virtual-tour",
        "name": "Matterport Virtual Tours",
        "title": "Matterport Virtual Tours Malaysia | Certified Service Partner",
        "description": "Matterport virtual tours by a Certified Service Partner in Kuala Lumpur: measurable 3D Digital Twins of show units, homes, offices and commercial space.",
        "h1": "Matterport Virtual Tours in Malaysia",
        "eyebrow": "Services · Matterport",
        "dek": "A measurable 3D Digital Twin of any property, captured by a Matterport Certified Service Partner based in Kuala Lumpur.",
        "service_type": "Matterport 3D virtual tour",
        "price": "3599",
        "image": "/experiences/royal-lexis-kl-metro.jpg",
        "image_alt": "A residential interior captured as an explorable 3D virtual tour",
        "answer": "A <strong>Matterport virtual tour</strong> is a 3D Digital Twin of a real space: buyers and tenants walk through it, view it as a dollhouse or floor plan, and measure rooms. Novo Reperio, the company behind VirtualProperty.my, is a <strong>Matterport Certified Service Partner</strong> in Kuala Lumpur, scanning show units, completed homes, offices and commercial space across Malaysia.",
        "facts": [("Certified", "Matterport Service Partner"), ("12+ years", "Reality capture"), ("400+", "Projects delivered"), ("Malaysia-wide", "Based in Kuala Lumpur")],
        "body": """
<h2 id="what">What a Matterport tour includes</h2>
<ul>
<li><strong>Walkthrough</strong>: move room to room as if on site</li>
<li><strong>Dollhouse view</strong>: the whole property as a 3D model, to understand layout at a glance</li>
<li><strong>Floor plan view</strong>: a top-down view of every level</li>
<li><strong>Measurements</strong>: measure walls, openings and spaces inside the tour</li>
<li><strong>Tags</strong>: highlight finishes, fittings, views and selling points</li>
<li><strong>Embed and share</strong>: one link for WhatsApp, plus embed code for websites and listings</li>
</ul>

<h2 id="uses">Where it's used</h2>
<table>
<tr><th>Property</th><th>Why Matterport</th></tr>
<tr><td>Developer show units</td><td>Buyers walk the real unit remotely. See <a href="/services/virtual-show-unit/">virtual show units</a></td></tr>
<tr><td>Completed units and resale</td><td>Listings that qualify buyers before a viewing</td></tr>
<tr><td>Offices, retail and industrial space</td><td>Tenants check floor plates, ceiling heights and access before visiting</td></tr>
<tr><td>Handover and facilities</td><td>An accurate as-built record for strata and facilities teams</td></tr>
</table>

<h2 id="vs">Matterport or 360° tour?</h2>
<p>Choose <strong>Matterport</strong> for interiors where buyers need to understand layout and size: show units, homes and offices. Choose a <a href="/services/360-virtual-tour/">360° virtual tour</a> for large outdoor sites, drone aerials and quick listings. Many projects combine both: Matterport inside, 360° aerials outside.</p>

<h2 id="how">How it works</h2>
<ol class="steps">
<li><strong>Scope.</strong> Send the property type, floor area and location. We confirm the price and the scan date.</li>
<li><strong>Scan.</strong> Our team scans the space on site with Matterport.</li>
<li><strong>Process and tag.</strong> The scan becomes a Digital Twin; we add tags and check every room.</li>
<li><strong>Deliver.</strong> You receive the tour link and embed code.</li>
</ol>

<h2 id="price">Pricing</h2>
<div class="price"><b>Show unit from RM3,599</b><p>A Matterport virtual show unit starts from RM3,599, including one year of hosting. Larger homes, multi-unit projects and commercial space are quoted by floor area, number of units and hosting period.</p><a class="btn grad" href="/#start">Get a quote →</a></div>
""",
        "projects": ["royallexis", "pavonia"],
        "faq": [
            ("What is a Matterport virtual tour?", "A Matterport virtual tour is a 3D Digital Twin of a real space, captured with a Matterport camera. Viewers can walk through it, see it as a dollhouse or floor plan, and take measurements."),
            ("Is Novo Reperio a Matterport Certified Service Partner?", "Yes. Novo Reperio Sdn Bhd, the company behind VirtualProperty.my, is a Matterport Certified Service Partner based at Solaris Mont Kiara, Kuala Lumpur."),
            ("How much does a Matterport tour cost in Malaysia?", "A Matterport virtual show unit starts from RM3,599, including one year of hosting. Larger homes, multi-unit projects and commercial space are quoted by floor area, number of units and hosting period."),
            ("Can I measure rooms in a Matterport tour?", "Yes. Matterport tours include a measurement tool, so buyers, tenants and facilities teams can measure walls, openings and spaces inside the tour."),
            ("Do you scan outside Kuala Lumpur?", "Yes. We are based in Kuala Lumpur and scan properties across Malaysia. Travel is included in the quote."),
        ],
    },
    {
        "slug": "360-virtual-tour",
        "name": "360° Virtual Tours",
        "title": "360 Virtual Tour Malaysia for Property | VirtualProperty.my",
        "description": "360° virtual tours for Malaysian property: developments, show units and large sites, with drone aerial 360°. Share on WhatsApp or embed on any website.",
        "h1": "360° Virtual Tours for Property in Malaysia",
        "eyebrow": "Services · 360° Virtual Tour",
        "dek": "Panoramic walkthroughs of developments, show units and large sites, including drone aerials, that open on any phone.",
        "service_type": "360-degree virtual tour",
        "price": None,
        "image": "/experiences/maeps-serdang.jpg",
        "image_alt": "Aerial 360-degree virtual tour of a large commercial site in Serdang",
        "answer": "A <strong>360° virtual tour</strong> connects panoramic photos into a walkthrough that people explore on any phone or computer. For property in Malaysia, VirtualProperty.my captures 360° tours of developments, show units, completed units and large sites, including <strong>drone aerial 360°</strong> that shows the location, access and surroundings.",
        "facts": [("Ground + aerial", "360° photos and drone"), ("Any device", "No app needed"), ("Embeddable", "Website, portal, ads"), ("Malaysia-wide", "Based in Kuala Lumpur")],
        "body": """
<h2 id="what">What you get</h2>
<ul>
<li>A connected 360° walkthrough with clickable hotspots between rooms and viewpoints</li>
<li>Drone aerial 360° of the site, its surroundings and access roads (where flying is permitted)</li>
<li>Information hotspots for features, unit types and amenities</li>
<li>A shareable link and embed code for your website, microsite or listing</li>
</ul>

<h2 id="when">When to choose a 360° tour</h2>
<table>
<tr><th>Situation</th><th>Best choice</th></tr>
<tr><td>Large sites, landscaping, facilities and surroundings</td><td>360° tour with aerials</td></tr>
<tr><td>Interiors where layout and size matter</td><td><a href="/services/matterport-virtual-tour/">Matterport tour</a></td></tr>
<tr><td>A unit that isn't built yet</td><td><a href="/services/3d-rendering/">Rendered 360° views</a> or a <a href="/services/virtual-show-unit/">virtual show unit</a></td></tr>
<tr><td>Quick listings and resale units</td><td>360° tour</td></tr>
</table>

<h2 id="how">How it works</h2>
<ol class="steps">
<li><strong>Scope.</strong> Send the location, size and what buyers need to see. We plan viewpoints and aerials and confirm the price.</li>
<li><strong>Capture.</strong> We shoot 360° panoramas on site and fly the drone for aerials.</li>
<li><strong>Build.</strong> We connect the panoramas, add hotspots and brand the tour.</li>
<li><strong>Deliver.</strong> You receive the tour link and embed code.</li>
</ol>

<h2 id="price">Pricing</h2>
<div class="price"><b>Quoted per project</b><p>Price depends on the number of viewpoints, aerials and site size. Tell us what you need and we'll send a quote.</p><a class="btn grad" href="/#start">Get a quote →</a></div>
""",
        "projects": ["maeps", "peellane", "royallexis"],
        "faq": [
            ("What is a 360 virtual tour?", "A 360° virtual tour is a set of connected panoramic photos that people explore by dragging or moving their phone, clicking from one viewpoint to the next."),
            ("What is the difference between a 360° tour and a Matterport tour?", "A 360° tour connects panoramas and suits large sites and aerial views. A Matterport tour is a measurable 3D Digital Twin with dollhouse and floor plan views, which suits interiors."),
            ("Can you include drone views?", "Yes. We capture drone aerial 360° of the site and surroundings where flying is permitted, and link it into the tour."),
            ("Can I put the tour on my website?", "Yes. Every tour comes with embed code for websites, microsites and listings, plus a link to share on WhatsApp and social media."),
            ("Do you work outside Kuala Lumpur?", "Yes. We are based in Kuala Lumpur and capture 360° tours across Malaysia."),
        ],
    },
    {
        "slug": "3d-rendering",
        "name": "3D Rendering & CGI",
        "title": "3D Architectural Rendering Malaysia | Property CGI",
        "description": "3D architectural rendering for Malaysian developers: photoreal exterior and interior renders, walkthrough animation, virtual show units and virtual staging.",
        "h1": "3D Architectural Rendering and CGI for Malaysian Property",
        "eyebrow": "Services · 3D Rendering",
        "dek": "Photoreal visuals that sell a development before it's built, from hero renders to walkthrough animation.",
        "service_type": "3D architectural rendering",
        "price": None,
        "image": "/experiences/pavonia-worldwide-holdings.jpg",
        "image_alt": "3D-rendered residential development used in pre-launch property marketing",
        "answer": "<strong>3D architectural rendering</strong> turns drawings into photoreal images and animation of a building that doesn't exist yet. VirtualProperty.my produces exterior and interior renders, aerial views, walkthrough animation, <a href=\"/services/virtual-show-unit/\">virtual show units</a> and virtual staging for Malaysian developers' pre-launch and launch marketing.",
        "facts": [("Exterior + interior", "Photoreal stills"), ("Animation", "Walkthrough films"), ("Walkable", "Rendered show units"), ("Virtual staging", "Furnish empty units")],
        "body": """
<h2 id="what">What we render</h2>
<table>
<tr><th>Deliverable</th><th>Used for</th></tr>
<tr><td>Exterior hero renders</td><td>Launch campaigns, hoardings, brochures, portals</td></tr>
<tr><td>Interior renders</td><td>Unit types, show-unit previews, finishes</td></tr>
<tr><td>Aerial and masterplan views</td><td>Location, access and facilities</td></tr>
<tr><td>Walkthrough animation</td><td>Launch films, social media, sales gallery screens</td></tr>
<tr><td>Rendered virtual show unit</td><td>A walkable unit before the show unit is built. See <a href="/services/virtual-show-unit/">virtual show units</a></td></tr>
<tr><td>Virtual staging</td><td>Furnishing photos and tours of empty units</td></tr>
</table>

<h2 id="need">What we need from you</h2>
<ul>
<li>Architectural drawings or a 3D model (CAD, Revit, SketchUp or similar)</li>
<li>Interior design and material or finishes schedule, if interiors are included</li>
<li>Landscape plan and site context, for exteriors and aerials</li>
<li>Your launch date and where the visuals will be used</li>
</ul>

<h2 id="how">How it works</h2>
<ol class="steps">
<li><strong>Brief.</strong> Share drawings, finishes and deadlines. We confirm views, deliverables and price.</li>
<li><strong>Model.</strong> We build the 3D model and set up camera views for your approval.</li>
<li><strong>Render.</strong> We light, texture and render the approved views.</li>
<li><strong>Refine and deliver.</strong> You review and request changes; we deliver final files in the formats you need.</li>
</ol>

<h2 id="price">Pricing</h2>
<div class="price"><b>Quoted per project</b><p>Price depends on the number of views, interiors or exteriors, animation length and deadline. Send your drawings for a quote.</p><a class="btn grad" href="/#start">Get a quote →</a></div>
""",
        "projects": ["pavonia", "peellane"],
        "faq": [
            ("What is 3D architectural rendering?", "3D architectural rendering creates photoreal images and animation of a building from its drawings or 3D model, so it can be marketed before construction is finished."),
            ("What do you need to start 3D rendering?", "Architectural drawings or a 3D model, an interior design and finishes schedule if interiors are included, a landscape plan for exteriors, and your launch date."),
            ("Can renders become a walkable virtual show unit?", "Yes. The same 3D model can be turned into a walkable virtual show unit, so buyers explore the unit online before the physical show unit is built."),
            ("Do you produce walkthrough animation?", "Yes. We produce walkthrough films of developments and units for launch campaigns, social media and sales gallery screens."),
            ("Do you offer virtual staging?", "Yes. We furnish photos and tours of empty units digitally, so buyers and tenants can picture the space lived in."),
        ],
    },
]


def esc(s):
    return html.escape(s, quote=True)


def head(title, description, url, image, jsonld, og_type="website"):
    return f"""<!doctype html>
<html lang="en-MY">
    <head>
        <meta charset="utf-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        <meta name="robots" content="index, follow, max-image-preview:large" />
        <link rel="canonical" href="{url}" />
        <title>{esc(title)}</title>
        <meta name="description" content="{esc(description)}" />
        <meta name="theme-color" content="#f5f4f1" />
        <link rel="icon" href="/favicon.ico" sizes="any" />
        <meta property="og:type" content="{og_type}" />
        <meta property="og:site_name" content="VirtualProperty.my" />
        <meta property="og:title" content="{esc(title)}" />
        <meta property="og:description" content="{esc(description)}" />
        <meta property="og:url" content="{url}" />
        <meta property="og:image" content="{SITE}{image}" />
        <meta name="twitter:card" content="summary_large_image" />
        <meta name="twitter:title" content="{esc(title)}" />
        <meta name="twitter:image" content="{SITE}{image}" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
        <link href="https://api.fontshare.com/v2/css?f[]=cabinet-grotesk@800,700,500&display=swap" rel="stylesheet" />
        <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700&family=Azeret+Mono:wght@500&display=swap" rel="stylesheet" />
        <link rel="stylesheet" href="/assets/insights.css" />
        <link rel="stylesheet" href="/assets/services.css" />
        <script type="application/ld+json">
{json.dumps(jsonld, ensure_ascii=False, indent=2)}
        </script>
    </head>
    <body>
        <header class="topbar">
            <div class="tb-inner">
                <a class="brand" href="/"><img src="/vp-icon-64.png" alt="" /><b>VirtualProperty.my</b></a>
                <div class="tb-links">
                    <a href="/services/">Services</a>
                    <a href="/insights/">Insights</a>
                    <a class="btn dark" href="/#start">Start a Project</a>
                </div>
            </div>
        </header>
"""


def footer():
    links = "\n".join(f'                    <a href="/services/{s}/">{esc(n)}</a>' for s, n, _ in SERVICES)
    return f"""
        <footer class="site-foot">
            <div class="sf-top">
                <a class="brand" href="/"><img src="/vp-icon-64.png" alt="" /><b>VirtualProperty.my</b></a>
                <p class="sf-tag">Turn Property Into <span class="g">an Experience.</span></p>
                <nav class="sf-links" aria-label="Footer">
                    <a href="/">Home</a>
                    <a href="/services/">Services</a>
{links}
                    <a href="/insights/">Insights</a>
                    <a href="/#start">Start a Project</a>
                    <a href="/contact/">Contact</a>
                    <a href="/privacy-policy/">Privacy</a>
                    <a href="/terms-conditions/">Terms</a>
                </nav>
            </div>
            <div class="sf-bottom">
                <span>© 2026 VirtualProperty.my</span>
                <span>Powered by Novo Reperio Sdn Bhd</span>
            </div>
        </footer>
    </body>
</html>
"""


def cta(service_name):
    msg = f"Hi VirtualProperty.my, I'd like a quote for {service_name}."
    from urllib.parse import quote
    return f"""
        <section class="cta-band">
            <div class="cta-inner">
                <h2>Get a quote for <span class="g">{esc(service_name)}</span></h2>
                <p>Tell us about your project and we'll reply with a price and timeline.</p>
                <div class="cta-actions">
                    <a class="btn grad" href="/#start">Start a Project →</a>
                    <a class="btn wa" href="{WA}{quote(msg)}" target="_blank" rel="noopener noreferrer">WhatsApp Us →</a>
                </div>
            </div>
        </section>
"""


def project_cards(keys):
    cards = []
    for k in keys:
        name, client, desc, img, link = PROJECTS[k]
        ext = link.startswith("http")
        target = ' target="_blank" rel="noopener"' if ext else ""
        cards.append(f"""                    <a class="card" href="{link}"{target}>
                        <img src="{img}" alt="{esc(name)}: {esc(desc)}" loading="lazy" />
                        <div class="cc"><span class="ce">{esc(client)}</span><h3>{esc(name)}</h3><p style="margin:6px 0 0;color:var(--muted);font-size:.9rem">{esc(desc)}</p></div>
                    </a>""")
    return "\n".join(cards)


def service_page(p):
    url = f"{SITE}/services/{p['slug']}/"
    service = {
        "@type": "Service",
        "@id": url + "#service",
        "name": p["name"],
        "serviceType": p["service_type"],
        "description": p["description"],
        "url": url,
        "provider": ORG,
        "areaServed": {"@type": "Country", "name": "Malaysia"},
        "audience": {"@type": "BusinessAudience", "audienceType": "Property developers, real estate agents, commercial landlords"},
    }
    if p["price"]:
        service["offers"] = {"@type": "Offer", "priceCurrency": "MYR", "price": p["price"],
                             "description": "Matterport virtual show unit (scanned show unit tour), including one year of cloud hosting",
                             "priceSpecification": {"@type": "PriceSpecification", "priceCurrency": "MYR", "minPrice": p["price"]}}
    jsonld = {"@context": "https://schema.org", "@graph": [
        service,
        {"@type": "WebPage", "@id": url, "url": url, "name": p["title"], "description": p["description"],
         "inLanguage": "en-MY", "dateModified": UPDATED, "about": {"@id": url + "#service"},
         "publisher": ORG},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Services", "item": SITE + "/services/"},
            {"@type": "ListItem", "position": 3, "name": p["name"], "item": url}]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]},
    ]}
    facts = "\n".join(f"<div><b>{esc(b)}</b><span>{esc(s)}</span></div>" for b, s in p["facts"])
    faq = "\n".join(
        f'<details{" open" if i == 0 else ""}><summary>{esc(q)}</summary><p>{esc(a)}</p></details>'
        for i, (q, a) in enumerate(p["faq"]))
    tours = "\n".join(f'<a href="{h}">{esc(n)}</a>' for n, h in LIVE_TOURS)
    others = "\n".join(
        f'<a class="svc" href="/services/{s}/"><h3>{esc(n)}</h3><p>{esc(d)}</p><span class="go">Learn more →</span></a>'
        for s, n, d in SERVICES if s != p["slug"])
    out = head(p["title"], p["description"], url, p["image"], jsonld)
    out += f"""
        <div class="container">
            <nav class="crumb" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/services/">Services</a> / {esc(p['name'])}</nav>
            <article>
                <p class="eyebrow">{esc(p['eyebrow'])}</p>
                <h1 class="title">{esc(p['h1'])}</h1>
                <p class="dek">{esc(p['dek'])}</p>
                <div class="answer">{p['answer']}</div>
                <div class="facts">
{facts}
                </div>
                <figure class="hero-img"><img src="{p['image']}" alt="{esc(p['image_alt'])}" /></figure>
                <div class="prose">
{p['body']}
                    <h2 id="projects">Recent projects</h2>
                </div>
            </article>
        </div>
        <div class="wide">
            <section class="related" style="padding-top:0">
                <div class="cards">
{project_cards(p['projects'])}
                </div>
            </section>
        </div>
        <div class="container">
            <div class="prose">
                <p><strong>Walk a live tour:</strong></p>
                <div class="tours">
{tours}
                </div>
                <h2 id="faq">Frequently asked questions</h2>
                <div class="faq">
{faq}
                </div>
                <div class="credibility">
                    <span class="lab">About</span>
                    <p>{esc(CREDS)} Last updated 11 December 2026.</p>
                </div>
            </div>
        </div>
{cta(p['name'])}
        <div class="wide">
            <section class="related">
                <h2>Other services</h2>
                <div class="svc-grid">
{others}
                </div>
            </section>
        </div>
"""
    out += footer()
    return out


def hub_page():
    url = SITE + "/services/"
    title = "Property Marketing Services Malaysia: Virtual Tours & 3D Rendering"
    description = ("Virtual show units, Matterport virtual tours, 360° virtual tours and 3D rendering for Malaysian "
                   "property developers, agents and landlords.")
    jsonld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": url, "url": url, "name": title, "description": description,
         "inLanguage": "en-MY", "dateModified": UPDATED, "publisher": ORG,
         "mainEntity": {"@type": "ItemList", "itemListElement": [
             {"@type": "ListItem", "position": i + 1, "url": f"{SITE}/services/{s}/", "name": n}
             for i, (s, n, _) in enumerate(SERVICES)]}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Services", "item": url}]},
    ]}
    cards = "\n".join(
        f'<a class="svc" href="/services/{s}/"><h3>{esc(n)}</h3><p>{esc(d)}</p><span class="go">Learn more →</span></a>'
        for s, n, d in SERVICES)
    out = head(title, description, url, "/experiences/peel-lane.jpg", jsonld)
    out += f"""
        <div class="container">
            <nav class="crumb" aria-label="Breadcrumb"><a href="/">Home</a> / Services</nav>
            <article>
                <p class="eyebrow">Services</p>
                <h1 class="title">Property Marketing Services in Malaysia</h1>
                <p class="dek">Everything a developer, agent or landlord needs to show a property online: captured, created and launched by one team.</p>
                <div class="answer">VirtualProperty.my helps Malaysian property developers, agents, sales galleries and commercial landlords sell and lease property online with <strong>virtual show units</strong>, <strong>Matterport virtual tours</strong>, <strong>360° virtual tours</strong> and <strong>3D rendering</strong>. Projects are scoped and quoted individually; a Matterport virtual show unit starts from RM3,599.</div>
            </article>
        </div>
        <div class="wide">
            <div class="svc-grid">
{cards}
            </div>
        </div>
        <div class="container">
            <div class="prose">
                <h2>Which service do I need?</h2>
                <table>
                <tr><th>Your situation</th><th>Start with</th></tr>
                <tr><td>Launching a development and the show unit isn't built</td><td><a href="/services/3d-rendering/">3D rendering</a> and a rendered <a href="/services/virtual-show-unit/">virtual show unit</a></td></tr>
                <tr><td>The show unit or property is built</td><td><a href="/services/matterport-virtual-tour/">Matterport virtual tour</a></td></tr>
                <tr><td>Large site, facilities or surroundings to show</td><td><a href="/services/360-virtual-tour/">360° virtual tour</a> with drone aerials</td></tr>
                <tr><td>Leasing office, retail or industrial space</td><td><a href="/services/matterport-virtual-tour/">Matterport virtual tour</a></td></tr>
                </table>
                <p>Also available on request: drone photography and video, virtual staging, walkthrough animation and LiDAR scanning for as-built records.</p>
                <div class="credibility">
                    <span class="lab">About</span>
                    <p>{esc(CREDS)}</p>
                </div>
            </div>
        </div>
{cta("your property project")}
"""
    out += footer()
    return out


def main():
    (ROOT / "services").mkdir(exist_ok=True)
    (ROOT / "services" / "index.html").write_text(hub_page())
    for p in PAGES:
        d = ROOT / "services" / p["slug"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(service_page(p))
    print("Wrote", 1 + len(PAGES), "pages")


if __name__ == "__main__":
    main()
