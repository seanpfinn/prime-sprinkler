import json, re, sys, html, os
sys.path.insert(0, os.path.dirname(__file__))
import yard

B = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(B, '..', 'site')
SITE = os.environ.get('SITE_URL', 'https://prime-sprinkler.vercel.app/')
IMG = 'https://primesprinkler.com/assets/photos/generated/'

vb, db, dc, dr = open(os.path.join(B, 'logo-paths.txt')).read().split('\n')[:4]
LOGO_SYMBOL = (f'<symbol id="brand-logo" viewBox="{vb}">'
               f'<path fill="var(--logo-ink,#141414)" d="{db}"/>'
               f'<path fill="var(--logo-cream,#f6f1e4)" fill-rule="evenodd" d="{dc}"/>'
               f'<path fill="var(--logo-red,#a8141c)" fill-rule="evenodd" d="{dr}"/></symbol>')

FAQ = [
    ("How long does sprinkler installation take?", "Most residential installations are completed in one to two days, depending on property size, zone count and ground conditions."),
    ("Do you offer free estimates on new installations?", "Yes. New installation estimates are free. Call or email to schedule a site visit."),
    ("Do properties with in-ground irrigation in NYC need backflow protection?", "Certain properties do. NYC DEP lists properties with in-ground irrigation sprinklers among the property types that may be required to install and maintain backflow prevention devices."),
    ("Why does one sprinkler zone have low pressure?", "Low pressure on a single zone usually points to a stuck valve, a pipe break, a clogged head or a controller issue. A service visit can isolate the cause."),
    ("Can you upgrade older controllers to smart irrigation controls?", "Yes. Prime Sprinkler is a Rachio Pro installer and offers a four-year warranty on Rachio smart controllers, which adjust watering to the weather and can be managed from your phone."),
    ("How quickly can you respond to a repair request?", "Call during business hours and we'll schedule based on current route availability. Urgent leaks and active water loss are prioritized."),
    ("How often should a sprinkler system be winterized?", "Every year before the first hard freeze. Winterization prevents pipes, valves and backflow devices from cracking due to trapped water."),
    ("When should I schedule a spring start-up?", "Most Staten Island properties are ready for start-up in March or April, once the risk of a hard freeze has passed."),
    ("Can you handle both start-up and winterization on the same account?", "Yes. Many customers schedule both so the system is covered at both ends of the season."),
]

def faq_html():
    out = []
    for q, a in FAQ:
        out.append(f'<details><summary>{html.escape(q)}<span class="pm" aria-hidden="true"></span></summary><p>{html.escape(a)}</p></details>')
    return '\n      '.join(out)

def img(m):
    name, w, h, alt, sizes, loading = m.group(1).split('|')
    srcset = ', '.join(f'{IMG}{name}-{s}.webp {s}w' for s in (640, 960, 1280))
    extra = ' fetchpriority="high"' if loading == 'eager' else ' decoding="async"'
    return (f'<img src="{IMG}{name}-960.webp" srcset="{srcset}" sizes="{sizes}" width="{w}" height="{h}" '
            f'alt="{html.escape(alt)}" loading="{loading}"{extra}>')

def jsonld():
    biz = {
        "@type": ["LocalBusiness", "HomeAndConstructionBusiness"],
        "@id": SITE + "#business",
        "name": "Prime Sprinkler",
        "legalName": "Prime Sprinkler LLC",
        "description": "Family-owned lawn sprinkler and irrigation company on Staten Island since 1975: installation, repair, spring start-ups, winterization, driveway boring and Rachio smart controller installation.",
        "url": SITE,
        "logo": SITE + "logo.svg",
        "image": SITE + "og/og-image.jpg",
        "telephone": "+1-718-605-9685",
        "email": "Primesprinklerllc@gmail.com",
        "foundingDate": "1975",
        "address": {"@type": "PostalAddress", "streetAddress": "355 Livermore Ave", "addressLocality": "Staten Island", "addressRegion": "NY", "postalCode": "10314", "addressCountry": "US"},
        "geo": {"@type": "GeoCoordinates", "latitude": 40.61513, "longitude": -74.13892},
        "hasMap": "https://www.google.com/maps/?cid=14060111285577721149",
        "areaServed": {"@type": "AdministrativeArea", "name": "Staten Island, New York"},
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "07:00", "closes": "16:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Sunday", "opens": "07:00", "closes": "13:00"}],
        "sameAs": ["https://www.google.com/maps/?cid=14060111285577721149", "https://www.instagram.com/primesprinklersi/"],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Sprinkler services", "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n, "url": u}} for n, u in [
                ("Sprinkler installation", "https://primesprinkler.com/sprinkler-installation/"),
                ("Sprinkler repair and upgrades", "https://primesprinkler.com/sprinkler-repair/"),
                ("Spring start-ups", "https://primesprinkler.com/spring-startups-winterization/"),
                ("Winterization", "https://primesprinkler.com/spring-startups-winterization/"),
                ("Driveway boring and sleeves", "https://primesprinkler.com/sprinkler-installation/"),
                ("Rachio smart controller installation", "https://primesprinkler.com/sprinkler-repair/")]]},
    }
    graph = [
        {"@type": "WebSite", "@id": SITE + "#website", "url": SITE, "name": "Prime Sprinkler", "inLanguage": "en-US", "publisher": {"@id": SITE + "#business"}},
        {"@type": "WebPage", "@id": SITE + "#webpage", "url": SITE, "name": "Prime Sprinkler | Sprinkler Installation, Repair & Winterization in Staten Island, NY",
         "isPartOf": {"@id": SITE + "#website"}, "about": {"@id": SITE + "#business"},
         "primaryImageOfPage": {"@id": SITE + "#ogimage"}, "video": {"@id": SITE + "#ogvideo"}, "inLanguage": "en-US"},
        {"@type": "ImageObject", "@id": SITE + "#ogimage", "url": SITE + "og/og-image.jpg", "contentUrl": SITE + "og/og-image.jpg", "width": 1200, "height": 630,
         "caption": "Prime Sprinkler: Staten Island sprinklers, done like our own yard."},
        {"@type": "VideoObject", "@id": SITE + "#ogvideo", "name": "Prime Sprinkler: Staten Island lawn irrigation since 1975",
         "description": "The Prime Sprinkler badge assembles over a photo of the crew and van with sprinklers running, the headline rises and the services ticker scrolls.",
         "thumbnailUrl": SITE + "og/og-image.jpg", "contentUrl": SITE + "og/og-video.mp4", "uploadDate": "2026-12-01", "duration": "PT8S", "width": 1200, "height": 630},
        biz,
        {"@type": "FAQPage", "@id": SITE + "#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(',', ':'))

t = open(os.path.join(B, 'template.html')).read()
t = t.replace('{{LOGO_SYMBOL}}', LOGO_SYMBOL)
t = t.replace('{{MONO}}', open(os.path.join(B, 'mono-inner.txt')).read())
t = re.sub(r'\{\{IMG:([^}]+)\}\}', img, t)
t = t.replace('{{IMG}}', IMG)
t = t.replace('{{FAQ}}', faq_html())
t = t.replace('{{JSONLD}}', jsonld())
t = t.replace('{{YARD_SVG}}', yard.build())
t = t.replace('{{YARD_JS}}', open(os.path.join(B, 'yard.js')).read())
t = t.replace('{{SITE_URL}}', SITE)
assert '{{' not in t, re.findall(r'\{\{[^}]+\}\}', t)[:5]
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'index.html'), 'w').write(t)
# logo.svg standalone
open(os.path.join(OUT, 'logo.svg'), 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"><path fill="#141414" d="{db}"/><path fill="#f6f1e4" fill-rule="evenodd" d="{dc}"/><path fill="#a8141c" fill-rule="evenodd" d="{dr}"/></svg>')
json.loads(jsonld())
print('built', len(t)//1024, 'KB')
