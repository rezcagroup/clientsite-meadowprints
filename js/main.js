/* ============================================================
   Meadow Prints & Embroidery - shared site behavior
   Injects header + footer, handles nav, cart, accordions, reveal
   ============================================================ */

/* All site forms post here (Formspree). */
const FORM_ENDPOINT = "https://formspree.io/f/xvkgyaze";

const LOGO = `<img class="brand-logo" src="images/logo/logo-nav.png" alt="Meadow Prints & Embroidery LLC - custom apparel in Monmouth County, NJ" width="200" height="143">`;

/* Inline SVG icon set (stroke = currentColor, sized by font-size) */
const ICONS = {
  pencil: '<path d="M4 20h4L20 8l-4-4L4 16v4z"/><path d="M14 6l4 4"/>',
  search: '<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/>',
  printer:'<path d="M6 9V3h12v6"/><rect x="4" y="9" width="16" height="8" rx="1"/><path d="M8 17h8v4H8z"/>',
  truck:  '<rect x="2" y="6" width="12" height="9"/><path d="M14 9h4l3 3v3h-7z"/><circle cx="7" cy="18" r="1.6"/><circle cx="17" cy="18" r="1.6"/>',
  box:    '<path d="M3 7l9-4 9 4-9 4-9-4z"/><path d="M3 7v10l9 4 9-4V7"/><path d="M12 11v10"/>',
  thread: '<rect x="3.5" y="3" width="12" height="3" rx="1"/><rect x="3.5" y="18" width="12" height="3" rx="1"/><path d="M5.5 6v12M13.5 6v12"/><path d="M5.5 9.5l8-2M5.5 12.5l8-2M5.5 15.5l8-2"/><path d="M17.5 21L21.5 3.5"/><path d="M21.5 3.5c-1.2 2.4-3.8 3.4-8 4"/>',
  palette:'<path d="M12 3a9 9 0 1 0 0 18c1.4 0 2-1 2-2 0-1.4 1-2 2-2h1a4 4 0 0 0 4-4c0-4.4-4-8-9-8z"/><circle cx="8" cy="10" r="1"/><circle cx="12" cy="7" r="1"/><circle cx="16" cy="10" r="1"/>',
  tag:    '<path d="M3 12l9-9 9 9-9 9-9-9z"/><circle cx="9" cy="9" r="1.3"/>',
  people: '<circle cx="8" cy="9" r="3"/><circle cx="17" cy="10" r="2.4"/><path d="M3 20c0-3 2.5-5 5-5s5 2 5 5"/><path d="M15 20c0-2.4 1.4-4 3-4"/>',
  gem:    '<path d="M6 4h12l3 5-9 11L3 9z"/><path d="M3 9h18M9 4l-3 5 6 11 6-11-3-5"/>',
  leaf:   '<path d="M20 4S6 4 6 15c0 3 2 5 5 5 11 0 9-16 9-16z"/><path d="M6 20c4-8 8-10 12-11"/>',
  star:   '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
  chat:   '<path d="M4 5h16v11H9l-4 4V5z"/><path d="M8 10h8M8 13h5"/>',
  phone:  '<path d="M5 3h4l2 5-3 2a12 12 0 0 0 5 5l2-3 5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
  mail:   '<rect x="3" y="5" width="18" height="14" rx="1"/><path d="M3 6l9 7 9-7"/>',
  pin:    '<path d="M12 21s7-6 7-11a7 7 0 0 0-14 0c0 5 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/>',
  grad:   '<path d="M2 8l10-4 10 4-10 4L2 8z"/><path d="M6 10v5c0 1.5 3 3 6 3s6-1.5 6-3v-5"/>',
  heart:  '<path d="M12 20S3 14 3 8.5A4.5 4.5 0 0 1 12 6a4.5 4.5 0 0 1 9 2.5C21 14 12 20 12 20z"/>',
  target: '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><circle cx="12" cy="12" r="1"/>',
  building:'<rect x="5" y="3" width="14" height="18"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2"/>',
  paperclip:'<path d="M21 11l-8.5 8.5a5 5 0 0 1-7-7L14 4a3.5 3.5 0 0 1 5 5l-8.5 8.5a2 2 0 0 1-3-3L15 7"/>',
  file:   '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4"/>',
  bolt:   '<path d="M13 3L5 13h5l-1 8 8-11h-5z"/>',
  shirt:  '<path d="M8.5 3.5L3.5 6 2 10l3.2 1.3L6.5 9.5V21h11V9.5l1.3 1.8L22 10l-1.5-4-5-2.5c-.6 1.6-1.9 2.6-3.5 2.6S9.1 5.1 8.5 3.5z"/>',
  polo:   '<path d="M8.5 3.5L3.5 6 2 10l3.2 1.3L6.5 9.5V21h11V9.5l1.3 1.8L22 10l-1.5-4-5-2.5"/><path d="M8.5 3.5L10.2 7 12 5.2 13.8 7l1.7-3.5"/><path d="M8.5 3.5h7"/><path d="M12 5.2V10.5"/>',
  cap:    '<path d="M4 15.5C4 10 7.6 6.5 12 6.5s7.5 3.5 7.5 9"/><path d="M3.5 15.5h16c2 0 3.5.7 3.5 1.6 0 .6-.6.9-1.5.9H12"/><path d="M12 6.5c-1.6 2.6-2 5.8-1.8 9"/><circle cx="12" cy="5.6" r=".9"/>',
  jacket: '<path d="M9 3.5L4.6 5.8 3 18l2.6.5L7 11.6V21h10v-9.4l1.4 6.9L21 18 19.4 5.8 15 3.5"/><path d="M9 3.5L12 6l3-2.5"/><path d="M9 3.5L8.2 6.5 10.5 8 12 6l1.5 2 2.3-1.5L15 3.5"/><path d="M12 6v15"/><path d="M8 14h2.4M13.6 14H16"/>',
  bag:    '<path d="M4 9h16l-1.2 12H5.2z"/><path d="M8 12V6.5a4 4 0 0 1 8 0V12"/>',
  gift:   '<rect x="3.5" y="8" width="17" height="4" rx=".5"/><path d="M5 12v9h14v-9"/><path d="M12 8v13"/><path d="M12 8C10.5 4 6.5 3.5 6.8 6.2 7 7.8 12 8 12 8zM12 8c1.5-4 5.5-4.5 5.2-1.8C17 7.8 12 8 12 8z"/>',
  run:    '<circle cx="14" cy="5" r="1.6"/><path d="M12 8l-3 3 2 3-1 5M12 8l4 2 3-1M11 14l-4 1"/>',
  hoodie: '<path d="M9 5.5C9 3.2 10.4 2 12 2s3 1.2 3 3.5"/><path d="M9 5.5L4.6 7.6 3 17.6l2.6.6 1.4-6.8V21h10v-9.6l1.4 6.8 2.6-.6-1.6-10L15 5.5"/><path d="M9 5.5c.4 2 1.6 3 3 3s2.6-1 3-3"/><path d="M11 8.4v3M13 8.4v3"/><path d="M8.6 15.5h6.8l-1 3.2H9.6z"/>',
  grid:   '<rect x="3.5" y="3.5" width="7" height="7" rx="1"/><rect x="13.5" y="3.5" width="7" height="7" rx="1"/><rect x="3.5" y="13.5" width="7" height="7" rx="1"/><rect x="13.5" y="13.5" width="7" height="7" rx="1"/>',
};
function iconify(root) {
  (root || document).querySelectorAll("[data-icon]").forEach(el => {
    const p = ICONS[el.getAttribute("data-icon")];
    if (p) el.innerHTML = `<svg viewBox="0 0 24 24" width="1em" height="1em" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="display:block">${p}</svg>`;
  });
}

const NAV_LINKS = [
  { label: "Products", href: "products", mega: [
    { icon: "", title: "Custom T-Shirts", sub: "Tees for any group", href: "custom-t-shirts" },
    { icon: "", title: "Screen Printing", sub: "Bold, durable prints", href: "screen-printing" },
    { icon: "", title: "Hoodies & Fleece", sub: "Cozy custom layers", href: "products/hoodies" },
    { icon: "", title: "Embroidery", sub: "Polos, caps, jackets", href: "embroidery" },
    { icon: "", title: "Hats & Caps", sub: "Stitched or printed", href: "products/hats" },
    { icon: "", title: "Bags & Totes", sub: "Custom carry-alls", href: "products/bags" },
    { icon: "", title: "Accessories & Gifts", sub: "Aprons, towels, socks, more", href: "products/promo" },
  ]},
  { label: "Use Cases", href: "use-cases", mega: [
    { icon: "", title: "Businesses", sub: "Branded team gear", href: "use-cases/businesses" },
    { icon: "", title: "Schools & Clubs", sub: "Spirit wear & merch", href: "school-spirit-wear" },
    { icon: "", title: "Events", sub: "Reunions, races, parties", href: "event-shirts" },
    { icon: "", title: "Family & Groups", sub: "Match the whole crew", href: "use-cases/family" },
    { icon: "", title: "Sports Teams", sub: "Jerseys & practice gear", href: "team-uniforms" },
    { icon: "", title: "Fundraisers", sub: "Shirts for your cause", href: "fundraiser-shirts" },
  ]},
  { label: "Embroidery", href: "embroidery" },
  { label: "Our Work", href: "gallery" },
  { label: "Work Apparel", href: "work-apparel", mega: [
    { icon: "", title: "Landscaping & Lawn Care", sub: "Landscaping crews", href: "work-apparel/landscaping" },
    { icon: "", title: "Construction & General Contractors", sub: "Construction crews", href: "work-apparel/construction" },
    { icon: "", title: "HVAC", sub: "HVAC technicians", href: "work-apparel/hvac" },
    { icon: "", title: "Plumbing", sub: "Plumbers", href: "work-apparel/plumbing" },
    { icon: "", title: "Electricians", sub: "Electricians", href: "work-apparel/electrical" },
    { icon: "", title: "Roofing & Siding", sub: "Roofing crews", href: "work-apparel/roofing" },
    { icon: "", title: "Painting Contractors", sub: "Painting crews", href: "work-apparel/painting" },
    { icon: "", title: "Pool Service & Installation", sub: "Pool crews", href: "work-apparel/pool-service" },
    { icon: "", title: "Auto Repair & Body Shops", sub: "Shop crews", href: "work-apparel/auto-repair" },
    { icon: "", title: "Hi-Vis & Safety", sub: "ANSI vests, hoodies, jackets", href: "hi-vis-safety-apparel" },
    { icon: "", title: "Bulk T-Shirts", sub: "50 to 1,000+ shirts", href: "bulk-t-shirts" },
    { icon: "", title: "All Trades", sub: "Every industry we outfit", href: "work-apparel" },
  ]},
  { label: "Service Areas", href: "service-areas" },
];

function buildHeader() {
  const megaHTML = (items) => `<div class="dropdown">${items.map(i => `
    <a href="${i.href}"><span>${i.title}<small>${i.sub}</small></span></a>`).join("")}</div>`;

  const links = NAV_LINKS.map(l => l.mega
    ? `<div class="nav-item"><a class="nav-top" href="${l.href}">${l.label}</a><button class="nav-caret" type="button" aria-expanded="false" aria-label="Show ${l.label} menu">▾</button>${megaHTML(l.mega)}</div>`
    : `<a href="${l.href}">${l.label}</a>`
  ).join("");

  return `
  <a class="skip-link" href="#content">Skip to content</a>
  <div class="topbar"><span class="tb-long">Free shipping on orders over $100 · Real humans, no order minimums on many items · </span><span class="tb-short">Free proof in 24 hours · </span><a href="quote">Get a free quote</a></div>
  <header class="site-header">
    <div class="container-wide nav">
      <a class="brand" href="/" aria-label="Meadow Prints & Embroidery LLC - home">${LOGO}</a>
      <nav class="nav-links" aria-label="Primary">${links}</nav>
      <div class="nav-cta">
        <a class="btn btn-outline btn-sm" href="quote">Get a Quote</a>
        <a class="btn btn-accent btn-sm" href="products">Start an Order</a>
      </div>
      <button class="hamburger" id="hamburger" aria-label="Menu"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 6h18M3 12h18M3 18h18"/></svg></button>
    </div>
  </header>
  <div class="overlay" id="overlay"></div>
  <nav class="mobile-nav" id="mobileNav" aria-label="Mobile">
    <div class="mn-head"><a class="brand" href="/" style="border:none">${LOGO}</a>
    <button class="icon-btn" id="closeMobile" aria-label="Close"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>
    <a href="work-apparel">Work Apparel</a>
    <a href="bulk-t-shirts">Bulk T-Shirts</a>
    <a href="hi-vis-safety-apparel">Hi-Vis &amp; Safety</a>
    <a href="products">Products</a>
    <a href="products">Start an Order</a>
    <a href="use-cases">Use Cases</a>
    <a href="embroidery">Embroidery</a>
    <a href="screen-printing">Screen Printing</a>
    <a href="custom-t-shirts">Custom T-Shirts</a>
    <a href="gallery">Our Work</a>
    <a href="how-it-works">How It Works</a>
    <a href="brands">Brands</a>
    <a href="service-areas">Service Areas</a>
    <a href="about">About</a>
    <a href="guides">Guides</a>
    <a href="faq">Help &amp; FAQ</a>
    <a href="contact">Contact</a>
    <a class="btn btn-primary btn-block" style="margin-top:14px" href="quote">Get a Free Quote</a>
  </nav>`;
}

function buildFooter() {
  const col = (title, links) => `<div><h4>${title}</h4>${links.map(([t,h]) => `<a href="${h}">${t}</a>`).join("")}</div>`;
  return `
  <footer class="site-footer">
    <div class="container-wide">
      <div class="footer-grid">
        <div class="footer-brand">
          <a class="brand brand-footer" href="/">${LOGO}</a>
          <p>Custom apparel, screen printing &amp; embroidery in Monmouth County, NJ - designed with you, made to order, and shipped with care. <strong>Quality. Precision. Every stitch.</strong> Proudly independent since 2024.</p>
        </div>
        ${col("Shop", [["All Products","products"],["Brands","brands"],["Custom T-Shirts","custom-t-shirts"],["Screen Printing","screen-printing"],["Embroidery","embroidery"],["Hoodies","products/hoodies"],["Hats & Caps","products/hats"],["Accessories & Gifts","products/promo"]])}
        ${col("Solutions", [["Work Apparel","work-apparel"],["Bulk T-Shirts","bulk-t-shirts"],["Businesses","use-cases/businesses"],["Schools & Clubs","use-cases/schools"],["Events","use-cases/events"],["Sports Teams","use-cases/sports"],["Get a Quote","quote"]])}
        ${col("Learn", [["Guides","guides"],["How It Works","how-it-works"],["Browse Products","products"],["Service Areas","service-areas"],["Help & FAQ","faq"]])}
        ${col("Company", [["About Us","about"],["Contact","contact"],["Our Guarantee","how-it-works/guarantee"],["Careers","about/careers"],["Guides","guides"]])}
      </div>
      <div class="footer-areas"><strong>Proudly serving NJ, NYC &amp; the tri-state area</strong><a href="custom-apparel-freehold-nj">Freehold</a> · <a href="custom-apparel-red-bank-nj">Red Bank</a> · <a href="custom-apparel-middletown-nj">Middletown</a> · <a href="custom-apparel-howell-nj">Howell</a> · <a href="custom-apparel-marlboro-nj">Marlboro</a> · <a href="custom-apparel-morganville-nj">Morganville</a> · <a href="custom-apparel-freehold-township-nj">Freehold Township</a> · <a href="custom-apparel-englishtown-nj">Englishtown</a> · <a href="custom-apparel-manalapan-nj">Manalapan</a> · <a href="custom-apparel-holmdel-nj">Holmdel</a> · <a href="custom-apparel-asbury-park-nj">Asbury Park</a> · <a href="custom-apparel-long-branch-nj">Long Branch</a> · <a href="custom-apparel-wall-nj">Wall</a> · <a href="custom-apparel-neptune-nj">Neptune</a> · <a href="custom-apparel-tinton-falls-nj">Tinton Falls</a> · <a href="custom-apparel-ocean-township-nj">Ocean Township</a> · <a href="custom-apparel-eatontown-nj">Eatontown</a> · <a href="custom-apparel-colts-neck-nj">Colts Neck</a> · <a href="custom-apparel-hazlet-nj">Hazlet</a> · <a href="custom-apparel-belmar-nj">Belmar</a> · <a href="custom-apparel-manasquan-nj">Manasquan</a> · <a href="custom-apparel-toms-river-nj">Toms River</a> · <a href="custom-apparel-brick-nj">Brick</a> · <a href="custom-apparel-lakewood-nj">Lakewood</a> · <a href="custom-apparel-edison-nj">Edison</a> · <a href="custom-apparel-new-brunswick-nj">New Brunswick</a> · <a href="custom-apparel-hoboken-nj">Hoboken</a> · <a href="custom-apparel-jersey-city-nj">Jersey City</a> · <a href="custom-apparel-newark-nj">Newark</a> · <a href="custom-apparel-cherry-hill-nj">Cherry Hill</a> · <a href="custom-apparel-new-jersey">New Jersey</a> · <a href="custom-apparel-new-york-city">New York City</a> · <a href="custom-apparel-westchester-ny">Westchester</a> · <a href="custom-apparel-long-island-ny">Long Island</a> · <a href="custom-apparel-connecticut">Connecticut</a> · <a href="service-areas">All service areas</a></div>
      <div class="footer-areas"><strong>Brands we embroider &amp; print</strong><a href="brands/port-authority">Port Authority</a> · <a href="brands/sport-tek">Sport-Tek</a> · <a href="brands/port-and-company">Port &amp; Company</a> · <a href="brands/carhartt">Carhartt</a> · <a href="brands/district">District</a> · <a href="brands/nike">Nike</a> · <a href="brands/bella-canvas">Bella+Canvas</a> · <a href="brands/the-north-face">The North Face</a> · <a href="brands/gildan">Gildan</a> · <a href="brands/richardson">Richardson</a> · <a href="brands/next-level">Next Level</a> · <a href="brands/comfort-colors">Comfort Colors</a> · <a href="brands">All brands</a></div>
      <div class="footer-bottom">
        <div>© ${new Date().getFullYear()} Meadow Prints &amp; Embroidery LLC. All rights reserved. · <a href="tel:+17327636078">(732) 763-6078</a></div>
        <nav class="footer-legal" aria-label="Legal"><a href="privacy">Privacy Policy</a><a href="terms">Terms of Service</a><a href="returns">Returns &amp; Refunds</a><a href="shipping">Shipping &amp; Delivery</a><a href="accessibility">Accessibility</a></nav>
      </div>
      <div class="footer-giant" aria-hidden="true">Every stitch.</div>
    </div>
  </footer>`;
}

/* ---- Cart (localStorage) ---- */
const Cart = {
  key: "meadow_cart",
  get() { try { return JSON.parse(localStorage.getItem(this.key)) || []; } catch { return []; } },
  save(items) { localStorage.setItem(this.key, JSON.stringify(items)); this.render(); },
  add(item) { const items = this.get(); items.push(item); this.save(items); toast(`Added “${item.name}” to your project bag`); },
  count() { return this.get().reduce((n, i) => n + (i.qty || 1), 0); },
  render() { const el = document.getElementById("cartCount"); if (el) el.textContent = this.count(); }
};

function toast(msg) {
  let t = document.getElementById("toast");
  if (!t) { t = document.createElement("div"); t.id = "toast";
    t.style.cssText = "position:fixed;bottom:24px;left:50%;transform:translateX(-50%) translateY(20px);background:#164a2b;color:#fff;padding:14px 22px;border-radius:999px;font-weight:700;font-family:var(--font-head);box-shadow:0 10px 30px rgba(0,0,0,.25);z-index:500;opacity:0;transition:all .3s;font-size:.95rem;";
    document.body.appendChild(t); }
  t.textContent = msg;
  requestAnimationFrame(() => { t.style.opacity = "1"; t.style.transform = "translateX(-50%) translateY(0)"; });
  clearTimeout(t._h); t._h = setTimeout(() => { t.style.opacity = "0"; t.style.transform = "translateX(-50%) translateY(20px)"; }, 2600);
}

/* ---- Init ---- */
document.addEventListener("DOMContentLoaded", () => {
  const h = document.getElementById("site-header");
  const f = document.getElementById("site-footer");
  // Pages normally ship with the header/footer already baked in (tools/bake_chrome.py); draw them only if missing.
  if (h && !h.querySelector(".site-header")) h.innerHTML = buildHeader();
  if (f && !f.querySelector(".site-footer")) f.innerHTML = buildFooter();
  // Phone action bar: quote + call always one tap away (not on the quote/contact pages themselves)
  if (!/^\/(quote|contact)(\.html)?\/?$/.test(location.pathname)) {
    document.body.insertAdjacentHTML("beforeend",
      `<div class="m-cta" id="mCta"><a class="btn btn-accent" href="quote">Get a free quote</a>` +
      `<a class="m-call" href="tel:+17327636078" aria-label="Call (732) 763-6078"><span data-icon="phone"></span></a></div>`);
    document.body.classList.add("has-m-cta");
    const bar = document.getElementById("mCta");
    const ends = [...document.querySelectorAll(".cta-band, .site-footer")];
    const seen = new Set();
    const io = new IntersectionObserver(es => {
      es.forEach(e => e.isIntersecting ? seen.add(e.target) : seen.delete(e.target));
      bar.classList.toggle("hide", seen.size > 0);
    });
    ends.forEach(el => io.observe(el));
  }
  iconify();

  // section addresses: /use-cases/sports, /how-it-works/guarantee, /about/careers
  const SECTION_IDS = { businesses: "business" };
  const sectionFor = (pathname) => {
    const mt = pathname.match(/^\/(use-cases|how-it-works|about)\/([a-z-]+)\/?$/);
    return mt ? { page: mt[1], el: document.getElementById(SECTION_IDS[mt[2]] || mt[2]) } : null;
  };
  const here = sectionFor(location.pathname);
  if (here && here.el) setTimeout(() => here.el.scrollIntoView({ behavior: "instant", block: "start" }), 60);
  document.addEventListener("click", (e) => {
    const a = e.target.closest("a[href]");
    if (!a) return;
    if (a.getAttribute("href") === "#") { e.preventDefault(); return; }   // placeholder links do nothing
    const to = a.origin === location.origin ? sectionFor(a.pathname) : null;
    if (to && to.el && location.pathname.split("/")[1] === to.page) {     // already on that page: just scroll
      e.preventDefault();
      history.pushState(null, "", a.pathname);
      to.el.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  });

  // skip-link target: first block after the header
  const firstBlock = document.getElementById("site-header")?.nextElementSibling;
  if (firstBlock) { if (!firstBlock.id) firstBlock.id = "content"; else document.querySelector(".skip-link")?.setAttribute("href", "#" + firstBlock.id); firstBlock.setAttribute("tabindex", "-1"); }
  // prefill a form from ?decoration=&quantity=&notes= (used by the method quiz)
  const qp = new URLSearchParams(location.search);
  const pf = document.querySelector("form[data-form]");
  if (pf && (qp.get("decoration") || qp.get("notes"))) {
    const pick = (name, val) => { const el = pf.querySelector(`[name="${name}"]`); if (el && val && [...el.options].some(o => o.text === val)) el.value = val; };
    pick("decoration", qp.get("decoration")); pick("quantity", qp.get("quantity"));
    // quiz answers travel in a hidden field; the message box stays free for the customer's own notes
    if (qp.get("notes")) {
      let hid = pf.querySelector('[name="quiz_answers"]');
      if (!hid) { hid = document.createElement("input"); hid.type = "hidden"; hid.name = "quiz_answers"; pf.appendChild(hid); }
      hid.value = qp.get("notes");
    }
    pick("product", qp.get("product"));
    const box = document.getElementById("quiz-pick-summary");
    if (box && qp.get("method")) {
      const esc = (s) => String(s || "").replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
      const img = (qp.get("img") || "").match(/^images\/blanks\/[A-Za-z0-9_-]+\.jpg$/) ? qp.get("img") : "";
      const chips = (qp.get("notes") || "").split("\n").filter(l => l.includes(": ") && !/^(Method quiz result|Product):/.test(l)).map(l => `<li>${esc(l.split(": ").slice(1).join(": "))}</li>`).join("");
      box.innerHTML = `<div class="qps-head">${img ? `<img src="${img}" alt="" width="72" height="108">` : ""}
        <div class="qps-main"><span class="eyebrow">Your quiz pick</span>
        <strong>${esc(qp.get("pick") || qp.get("product"))}</strong>
        <span>${esc(qp.get("method"))} &middot; ${esc(qp.get("qtylabel") || qp.get("quantity"))} pieces</span></div>
        <a href="method-quiz">Change</a></div>
        ${chips ? `<ul class="qps-chips" aria-label="Your quiz answers">${chips}</ul>` : ""}
        <p class="qps-note">We've filled in your project details and will include your quiz answers. Just add your name and email.</p>`;
      box.hidden = false;
      pf.id = pf.id || "quote-form";
      setTimeout(() => { pf.querySelector('[name="first_name"]')?.focus({ preventScroll: true }); box.scrollIntoView({ block: "start", behavior: "smooth" }); }, 300);
    }
  }
  // date fields: show a "Select a date" hint on iPhone, where Safari leaves empty date boxes blank
  document.querySelectorAll('.field input[type="date"]').forEach(inp => {
    const f = inp.closest(".field"); f.classList.add("has-date");
    const hint = document.createElement("span"); hint.className = "date-hint"; hint.textContent = "Select a date"; hint.setAttribute("aria-hidden", "true");
    f.appendChild(hint);
    const sync = () => f.classList.toggle("is-empty", !inp.value);
    inp.addEventListener("input", sync); inp.addEventListener("change", sync); sync();
  });
  // mobile nav
  const mob = document.getElementById("mobileNav");
  const ov = document.getElementById("overlay");
  const open = () => { mob.classList.add("open"); ov.classList.add("show"); };
  const close = () => { mob.classList.remove("open"); ov.classList.remove("show"); };
  document.getElementById("hamburger")?.addEventListener("click", open);
  document.querySelectorAll(".nav-item").forEach(item => {
    const btn = item.querySelector(".nav-caret");
    const set = (on) => { item.classList.toggle("open", on); btn.setAttribute("aria-expanded", on ? "true" : "false"); };
    btn.addEventListener("click", () => set(!item.classList.contains("open")));
    item.addEventListener("keydown", e => { if (e.key === "Escape") { set(false); btn.focus(); } });
    item.addEventListener("focusout", e => { if (!item.contains(e.relatedTarget)) set(false); });
    item.addEventListener("mouseleave", () => set(false));
  });
  document.getElementById("closeMobile")?.addEventListener("click", close);
  ov?.addEventListener("click", close);

  // cart
  Cart.render();
  document.getElementById("cartBtn")?.addEventListener("click", (e) => {
    e.preventDefault();
    const n = Cart.count();
    toast(n ? `You have ${n} item(s) in your project bag - checkout coming soon!` : "Your project bag is empty. Start a design!");
  });
  document.querySelectorAll("[data-add-cart]").forEach(btn => {
    btn.addEventListener("click", () => Cart.add({ name: btn.dataset.name || "Custom item", price: btn.dataset.price || "-", qty: 1 }));
  });

  // accordions
  document.querySelectorAll(".acc-head").forEach(head => {
    head.addEventListener("click", () => {
      const item = head.closest(".acc-item");
      const body = item.querySelector(".acc-body");
      const isOpen = item.classList.toggle("open");
      body.style.maxHeight = isOpen ? body.scrollHeight + "px" : "0";
    });
  });

  // portfolio lightbox (works on any .gallery)
  (function initLightbox(){
    const items = [...document.querySelectorAll(".gallery .gitem")];
    if (!items.length) return;
    const box = document.createElement("div");
    box.className = "lightbox";
    box.innerHTML = `<button class="lb-close" aria-label="Close">✕</button>
      <button class="lb-nav prev" aria-label="Previous">‹</button>
      <button class="lb-nav next" aria-label="Next">›</button>
      <img alt=""><div class="lb-cap"></div>`;
    document.body.appendChild(box);
    const img = box.querySelector("img"), cap = box.querySelector(".lb-cap");
    let idx = 0;
    const data = items.map(it => ({ src: it.querySelector("img").src, cap: it.querySelector("figcaption")?.textContent || "" }));
    const show = i => { idx = (i + data.length) % data.length; img.src = data[idx].src; cap.textContent = data[idx].cap; };
    items.forEach((it, i) => it.addEventListener("click", () => { show(i); box.classList.add("open"); }));
    box.querySelector(".lb-close").addEventListener("click", () => box.classList.remove("open"));
    box.querySelector(".next").addEventListener("click", e => { e.stopPropagation(); show(idx + 1); });
    box.querySelector(".prev").addEventListener("click", e => { e.stopPropagation(); show(idx - 1); });
    box.addEventListener("click", e => { if (e.target === box) box.classList.remove("open"); });
    document.addEventListener("keydown", e => {
      if (!box.classList.contains("open")) return;
      if (e.key === "Escape") box.classList.remove("open");
      if (e.key === "ArrowRight") show(idx + 1);
      if (e.key === "ArrowLeft") show(idx - 1);
    });
  })();

  // reveal on scroll
  const io = new IntersectionObserver((entries) => {
    entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
  }, { threshold: .12 });
  document.querySelectorAll(".reveal").forEach(el => io.observe(el));

  // product filter chips
  const chips = document.querySelectorAll("[data-filter]");
  chips.forEach(chip => chip.addEventListener("click", () => {
    chips.forEach(c => c.classList.remove("active"));
    chip.classList.add("active");
    const f = chip.dataset.filter;
    document.querySelectorAll("[data-cat]").forEach(card => {
      card.style.display = (f === "all" || card.dataset.cat === f) ? "" : "none";
    });
  }));

  // forms: send to Formspree, show the success box only when it really went through
  document.querySelectorAll("form[data-form]").forEach(form => {
    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      const ok = form.querySelector(".form-success");
      const err = form.querySelector(".form-error");
      const btn = form.querySelector('button[type="submit"]');
      const label = btn.textContent;
      const build = () => {
        const data = new FormData(form);
        data.append("form", form.dataset.form);
        data.append("page", location.pathname + location.search);
        data.append("_subject", `${form.dataset.form} - ${data.get("product") || data.get("topic") || "Meadow Prints website"}`);
        return data;
      };
      const send = (data) => fetch(FORM_ENDPOINT, { method: "POST", body: data, headers: { Accept: "application/json" } });
      if (err) err.style.display = "none";
      btn.disabled = true; btn.textContent = "Sending...";
      try {
        const res = await send(build());
        if (!res.ok) throw new Error((await res.json().catch(() => ({}))).error || "Request failed");
        form.querySelectorAll("input,textarea,select,button").forEach(el => el.setAttribute("disabled", "true"));
        btn.textContent = "Sent";
        if (ok) {
          ok.style.display = "block";
          ok.scrollIntoView({ behavior: "smooth", block: "center" });
        }
        toast("Thanks! We’ll be in touch within one business day.");
      } catch (ex) {
        btn.disabled = false; btn.textContent = label;
        if (err) { err.textContent = "Sorry, that didn't send. Please check your connection and try again."; err.style.display = "block"; }
      }
    });
  });
});


// ---------- Homepage services scroll scene ----------
// The scene pins; the patch strip slides left as you scroll, outline letters drift behind it,
// a stitched thread tracks progress and the readout shows scroll speed as stitches per minute.
// Without JS (or with reduced motion) the strip is a normal sideways-scrolling row.
(function () {
  const sec = document.querySelector(".svc");
  if (!sec) return;
  if (innerWidth < 768 || matchMedia("(prefers-reduced-motion: reduce)").matches) {
    const lead = sec.querySelector(".svc-lead"), strip = sec.querySelector(".svc-strip");
    if (lead && strip) strip.before(lead);
    sec.classList.add("svc-swipe");
    return;
  }
  const strip = sec.querySelector(".svc-strip"), giant = sec.querySelector(".svc-giant"),
        cards = [...sec.querySelectorAll(".svc-card")], thread = sec.querySelector(".svc-thread"),
        out = document.getElementById("svc-spm");
  sec.classList.add("svc-live");
  const K = 1.15;                                   // px of scroll per px of travel
  let vw, vh, travel, giantTravel, lastW = 0, lastH = 0;
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  function layout(force) {
    const w = innerWidth, h = innerHeight;
    if (!force && w === lastW && Math.abs(h - lastH) < 120) return;   // ignore mobile URL-bar jitter
    lastW = vw = w; lastH = vh = h;
    travel = Math.max(0, strip.scrollWidth - vw);
    giantTravel = Math.max(0, giant.scrollWidth - vw) * 0.55;
    sec.style.height = Math.round(vh + travel * K + vh * 0.2) + "px";
  }
  let lastY = scrollY, lastT = performance.now(), speed = 0, shown = -1, active = false, raf = 0;
  function frame(t) {
    raf = 0;
    const y = scrollY - sec.offsetTop, p = clamp(y / (travel * K || 1));
    strip.style.transform = `translate3d(${(-p * travel).toFixed(1)}px,0,0)`;
    giant.style.transform = `translate3d(${(-p * giantTravel).toFixed(1)}px,-50%,0) skewX(-6deg)`;
    thread.style.setProperty("--p", p.toFixed(4));
    for (const c of cards) {
      const left = c.getBoundingClientRect().left;
      c.style.setProperty("--s", (clamp((1.02 - left / vw) / 0.32, -0.4, 1.6) * 100).toFixed(1) + "%");
    }
    const dt = Math.max(1, t - lastT), v = Math.abs(scrollY - lastY) / dt * 1000;   // px per second
    lastY = scrollY; lastT = t;
    speed += (v - speed) * 0.12;
    const spm = Math.min(1200, Math.round(speed / 32 * 12));   // capped like a real embroidery machine
    if (spm !== shown) { shown = spm; out.textContent = String(spm).padStart(4, "0"); }
    if (active || speed > 1) raf = requestAnimationFrame(frame);
  }
  const kick = () => { if (!raf) raf = requestAnimationFrame(frame); };
  new IntersectionObserver(([e]) => { active = e.isIntersecting; if (active) kick(); }, { rootMargin: "200px 0px" }).observe(sec);
  addEventListener("scroll", kick, { passive: true });
  addEventListener("resize", () => { layout(); kick(); });
  addEventListener("load", () => { layout(true); kick(); });
  document.fonts && document.fonts.ready.then(() => { layout(true); kick(); });
  layout(true); kick();
})();

// ---------- Homepage "Our work" hallway ----------
// Real job photos hang on both walls of a 3D hallway; scrolling (or dragging) walks the camera down it.
window.HALL_PICKS = ["IMG_0342","IMG_0839","IMG_9054","IMG_9102","IMG_9895","IMG_0374","IMG_0280","IMG_9779",
                     "IMG_0093","IMG_9689","IMG_8892","IMG_0617","IMG_9817","IMG_9174","IMG_8888","IMG_0771"];
document.addEventListener("DOMContentLoaded", () => {
  const sec = document.querySelector(".hall");
  if (!sec || !window.MEADOW_GALLERY || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const stage = sec.querySelector(".hall-stage"), world = sec.querySelector(".hall-world"),
        capEl = document.getElementById("hall-cap"), nEl = document.getElementById("hall-n");
  const items = HALL_PICKS.map(f => MEADOW_GALLERY.find(g => g.f === f) || { f, cap: "" });
  document.getElementById("hall-total").textContent = String(items.length).padStart(2, "0");
  sec.classList.add("hall-live");

  const P = 900;           // how far walls and floor extend behind the camera
  let G, W, H, FW, FH, L, T, K = 0.8, frames = [], vh, lastW = 0;
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

  function build() {
    const phone = innerWidth < 768;
    W = phone ? 560 : 1040; H = phone ? 600 : 660; FW = phone ? 210 : 300; FH = phone ? 280 : 390; G = phone ? 480 : 620;
    stage.style.setProperty("--hall-persp", (phone ? 520 : 760) + "px");
    const first = 700;
    const depthOf = i => first + i * G / 2;
    L = depthOf(items.length - 1) + 1100;
    T = L - (phone ? 900 : 1150);
    const wall = side => {
      const frs = items.map((g, i) => {
        if ((i % 2 === 0) !== (side === "l")) return "";
        const pos = depthOf(i) + P - FW / 2;
        return `<figure class="hall-frame" data-i="${i}" style="${side === "l" ? "left" : "right"}:${pos}px;width:${FW}px;height:${FH}px">` +
               `<img data-src="images/products/${g.f}.jpg?v=8" alt="${esc(g.cap)}" decoding="async">` +
               `<figcaption><b>${String(i + 1).padStart(2, "0")}</b>${esc(g.cap)}</figcaption></figure>`;
      }).join("");
      const geo = side === "l" ? `left:${-W / 2}px` : `left:${W / 2 - (L + P)}px`;
      const rot = side === "l" ? "rotateY(90deg)" : "rotateY(-90deg)";
      return `<div class="hall-wall ${side}" style="${geo};top:${-H / 2}px;width:${L + P}px;height:${H}px;transform:translateZ(${P}px) ${rot}">${frs}</div>`;
    };
    world.innerHTML =
      `<div class="hall-floor" style="left:${-W / 2}px;top:${H / 2}px;width:${W}px;height:${L + P}px;transform:translateZ(${P}px) rotateX(-90deg)"></div>` +
      `<div class="hall-ceil" style="left:${-W / 2}px;top:${-H / 2 - (L + P)}px;width:${W}px;height:${L + P}px;transform:translateZ(${P}px) rotateX(90deg)"></div>` +
      wall("l") + wall("r") +
      `<div class="hall-end" style="left:${-W / 2}px;top:${-H / 2}px;width:${W}px;height:${H}px;transform:translateZ(${-L}px)"><strong>Yours<br>next.</strong><span>Get a free quote &rarr;</span></div>`;
    frames = [...world.querySelectorAll(".hall-frame")].map(el => ({ el, i: +el.dataset.i, d: depthOf(+el.dataset.i), img: el.querySelector("img"), loaded: false }));
    frames.sort((a, b) => a.i - b.i);
  }
  function layout(force) {
    if (sec.classList.contains("show-grid")) { sec.style.height = ""; return; }
    if (!force && innerWidth === lastW) return;
    lastW = innerWidth; vh = innerHeight;
    build();
    sec.style.height = Math.round(vh + T * K) + "px";
  }

  let raf = 0, active = false, shown = -1;
  function frame() {
    raf = 0;
    if (sec.classList.contains("show-grid")) return;
    const y = scrollY - sec.offsetTop, p = clamp(y / (T * K)), cam = p * T;
    const yaw = Math.sin(p * Math.PI * 2) * 5;
    world.style.transform = `rotateY(${yaw.toFixed(2)}deg) translate3d(0,0,${cam.toFixed(1)}px)`;
    let best = 0, bestD = 1e9;
    for (const f of frames) {
      const ahead = f.d - cam;                       // distance in front of the camera
      if (!f.loaded && ahead < 3600) { f.img.src = f.img.dataset.src; f.loaded = true; }
      f.el.style.opacity = clamp((ahead + 300) / 400).toFixed(2);
      const score = Math.abs(ahead - 650);
      if (score < bestD) { bestD = score; best = f.i; }
    }
    if (best !== shown) {
      shown = best;
      nEl.textContent = String(best + 1).padStart(2, "0");
      capEl.textContent = items[best].cap || " ";
    }
    if (active) raf = requestAnimationFrame(frame);
  }
  const kick = () => { if (!raf) raf = requestAnimationFrame(frame); };
  new IntersectionObserver(([e]) => { active = e.isIntersecting; if (active) kick(); }, { rootMargin: "200px 0px" }).observe(sec);
  addEventListener("scroll", kick, { passive: true });
  addEventListener("resize", () => { layout(); kick(); });

  // mouse drag walks the hall (touch keeps native scrolling)
  let drag = null;
  stage.addEventListener("pointerdown", e => {
    if (e.pointerType !== "mouse" || e.button !== 0 || e.target.closest("button,a")) return;
    drag = { x: e.clientX, y: e.clientY }; stage.classList.add("dragging"); stage.setPointerCapture(e.pointerId);
  });
  stage.addEventListener("pointermove", e => {
    if (!drag) return;
    const d = (drag.y - e.clientY) + (drag.x - e.clientX);
    drag = { x: e.clientX, y: e.clientY };
    scrollBy(0, d * 1.8);
  });
  const end = () => { drag = null; stage.classList.remove("dragging"); };
  stage.addEventListener("pointerup", end); stage.addEventListener("pointercancel", end);

  // Hallway / Grid toggle
  // The photo grid is the default view; "Walk the hallway" opens the 3D walk-through.
  const grid = document.getElementById("hall-grid");
  const actions = grid.querySelector(".hall-actions");
  const walk = document.createElement("button");
  walk.type = "button"; walk.className = "btn btn-accent hall-walk";
  walk.innerHTML = '<span data-icon="run"></span> Walk the hallway';
  if (actions) actions.prepend(walk); else grid.appendChild(walk);
  if (typeof iconify === "function") iconify(walk);
  function setView(v, jump = true) {
    sec.classList.toggle("show-grid", v === "grid");
    sec.querySelectorAll(".hall-toggle button").forEach(b => b.classList.toggle("on", b.dataset.view === v));
    layout(true);
    if (jump) scrollTo({ top: sec.offsetTop - (v === "grid" ? 90 : 0), behavior: "auto" });
    kick();
  }
  sec.querySelectorAll(".hall-toggle button").forEach(b => b.addEventListener("click", () => setView(b.dataset.view)));
  walk.addEventListener("click", () => setView("hall"));

  setView("grid", false);
});


// ---------- Background videos: always play on load, never show a play button ----------
// iPhones in Low Power Mode (and some data-saver settings) refuse to autoplay video. Animated images
// still play there, so when play() is refused we swap in an animated WebP of the same clip
// (data-anim on the <video>), which starts immediately and ends on the same final frame.
(function () {
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const vids = [...document.querySelectorAll("video[autoplay], video[data-autoplay]")];
  vids.forEach(v => {
    let swapped = false;
    const swap = () => {
      if (swapped || !v.dataset.anim || !v.paused) return;
      swapped = true;
      const img = new Image();
      img.className = "vid-anim"; img.alt = ""; img.setAttribute("aria-hidden", "true"); img.decoding = "async";
      img.onload = () => v.classList.add("vid-blocked");
      img.src = v.dataset.anim;
      v.after(img);
    };
    v.muted = true; v.defaultMuted = true; v.setAttribute("muted", "");
    const p = v.play();
    if (p && p.catch) p.catch(err => { if (err && err.name === "NotAllowedError") swap(); });
  });
})();

/* ---- First-visit preloader: logo holds center, then flies into the header as the screen fades ---- */
(function () {
  const root = document.documentElement;
  if (!root.classList.contains("mp-preload")) return;
  const t0 = performance.now();
  const finish = () => root.classList.remove("mp-preload", "mp-out");
  const done = () => {
    setTimeout(() => {
      const target = document.querySelector(".site-header .brand-logo");
      const r = target && target.getBoundingClientRect();
      if (!r || !r.width || r.bottom < 0) { root.classList.add("mp-out"); setTimeout(finish, 700); return; }
      // a copy of the logo sits exactly where the loader draws it
      const fly = document.createElement("img");
      fly.src = target.currentSrc || target.src; fly.alt = ""; fly.className = "mp-fly";
      const w = 132, h = w * (target.naturalHeight || 142) / (target.naturalWidth || 200);
      fly.style.left = (innerWidth / 2 - w / 2) + "px";
      fly.style.top = (innerHeight / 2 - 4 - h / 2) + "px";
      document.body.appendChild(fly);
      target.classList.add("mp-hold");
      root.classList.add("mp-out");
      requestAnimationFrame(() => requestAnimationFrame(() => {
        const s = r.width / w;
        fly.style.transform = `translate(${r.left - parseFloat(fly.style.left)}px, ${r.top - parseFloat(fly.style.top)}px) scale(${s})`;
      }));
      const land = () => { target.classList.remove("mp-hold"); fly.remove(); finish(); };
      fly.addEventListener("transitionend", land, { once: true });
      setTimeout(() => { if (fly.isConnected) land(); }, 1200);
    }, Math.max(0, 800 - (performance.now() - t0)));
  };
  if (document.readyState === "complete") done(); else window.addEventListener("load", done, { once: true });
})();
