"""Generates the cross-section yard SVG used in the 'Your yard, in section' set piece."""
import random

HEADS = {'z1': [330, 120], 'z2': [400, 230, 50]}
ZONES = {
    'z1': {'x0': 672, 'y': 364, 'end': 120},
    'z2': {'x0': 700, 'y': 384, 'end': 50},
}

def zone_d(z):
    c = ZONES[z]
    return f"M{c['x0']} 354 V{c['y']} H{c['end']}"

PATHS = {
    'main': 'M1200 432 H1112',
    'cu': 'M1094 432 H780 V336 H750 V238',
    'pvb': 'M734 226 V346 H664',
    'z1': zone_d('z1'),
    'z2': zone_d('z2'),
}

def risers():
    out = {}
    for z, xs in HEADS.items():
        y = ZONES[z]['y']
        for x in xs:
            out[f'r{x}'] = (f'M{x} {y} V300', z)
    return out

def spray(x):
    # fan of streams each side of the nozzle, drawn relative to nozzle
    s = []
    for side in (-1, 1):
        for reach, h, op in ((92, 46, .95), (70, 40, .8), (48, 30, .7)):
            s.append(f'<path d="M0 0 Q{side*reach*.45:.0f} {-h} {side*reach} {-6}" />')
    drops = ''.join(f'<circle cx="{random.uniform(-90,90):.0f}" cy="{random.uniform(-44,-6):.0f}" r="{random.uniform(1,2):.1f}"/>' for _ in range(10))
    return (f'<g class="spray" id="s{x}" transform="translate({x} 278) scale(0)" opacity="0">'
            f'<g fill="none" stroke="#5db2ee" stroke-width="2.2" stroke-linecap="round" stroke-dasharray="1 5">{"".join(s)}</g>'
            f'<g fill="#7cc4f4">{drops}</g></g>')

def puff(x):
    c = ''.join(f'<circle cx="{dx}" cy="{dy}" r="{r}"/>' for dx, dy, r in ((-8, -6, 7), (6, -10, 9), (14, -2, 6), (-2, -16, 6)))
    return f'<g class="puff" id="pf{x}" transform="translate({x} 280)" opacity="0" fill="#ffffff">{c}</g>'

def head(x):
    return (f'<g class="head" id="h{x}">'
            f'<g class="pop" id="pp{x}"><rect x="{x-2.5}" y="282" width="5" height="12" fill="#3a3a37"/><rect x="{x-4}" y="279" width="8" height="4" rx="1" fill="#111"/></g>'
            f'<rect x="{x-6}" y="290" width="12" height="12" rx="2" fill="#1f1f1d"/>'
            f'<circle class="ring" id="rg{x}" cx="{x}" cy="288" r="16" fill="none" stroke="#ffd36b" stroke-width="2.5" opacity="0"/></g>')

def build():
    random.seed(7)
    pebbles = ''.join(
        f'<ellipse cx="{random.uniform(0,1200):.0f}" cy="{random.uniform(320,552):.0f}" rx="{random.uniform(2,6):.1f}" ry="{random.uniform(1.5,4):.1f}" fill="rgba(0,0,0,{random.uniform(.08,.2):.2f})"/>'
        for _ in range(140))
    roots = ''.join(
        f'<path d="M{x} 304 q{random.uniform(-6,6):.0f} 10 {random.uniform(-4,4):.0f} {random.uniform(14,26):.0f}" stroke="rgba(40,26,14,.35)" stroke-width="1.2" fill="none"/>'
        for x in [random.uniform(0, 430) for _ in range(40)])
    rs = risers()
    pipes_base = (
        f'<path d="{PATHS["main"]}" stroke="#2f4256" stroke-width="9" fill="none"/>'
        f'<path d="{PATHS["cu"]}" stroke="#b86c32" stroke-width="7" fill="none" stroke-linejoin="round"/>'
        f'<path d="{PATHS["pvb"]}" stroke="#b86c32" stroke-width="7" fill="none" stroke-linejoin="round"/>'
        f'<path d="{PATHS["z1"]}" stroke="#e8e6dc" stroke-width="6" fill="none" stroke-linejoin="round"/>'
        f'<path d="{PATHS["z2"]}" stroke="#e8e6dc" stroke-width="6" fill="none" stroke-linejoin="round"/>'
        + ''.join(f'<path d="{d}" stroke="#e8e6dc" stroke-width="5" fill="none"/>' for d, z in rs.values())
    )
    flows = (
        f'<path class="flow" id="w-main" d="{PATHS["main"]}" stroke-width="5"/>'
        f'<path class="flow" id="w-cu" d="{PATHS["cu"]}" stroke-width="3.6"/>'
        f'<path class="flow" id="w-pvb" d="{PATHS["pvb"]}" stroke-width="3.6"/>'
        f'<path class="flow" id="w-z1" d="{PATHS["z1"]}" stroke-width="3"/>'
        f'<path class="flow" id="w-z2" d="{PATHS["z2"]}" stroke-width="3"/>'
        + ''.join(f'<path class="flow" id="w-{k}" d="{d}" stroke-width="2.6"/>' for k, (d, z) in rs.items())
    )
    heads = ''.join(head(x) for xs in HEADS.values() for x in xs)
    sprays = ''.join(spray(x) for xs in HEADS.values() for x in xs)
    puffs = ''.join(puff(x) for xs in HEADS.values() for x in xs)

    def marker(n, x, y):
        return (f'<g class="mk"><circle cx="{x}" cy="{y}" r="13" fill="#b5121b" stroke="#fff8df" stroke-width="2.5"/>'
                f'<text x="{x}" y="{y+4.5}" text-anchor="middle" fill="#fff" font-size="13" font-weight="500">{n}</text></g>')

    siding = ''.join(f'<line x1="762" x2="1150" y1="{y}" y2="{y}" stroke="rgba(120,100,70,.18)" stroke-width="1"/>' for y in range(140, 300, 9))
    grass_tiles = ''.join(f'<svg x="{x}" y="276" width="270" height="25" viewBox="40 185 1030 77" class="gb" preserveAspectRatio="none"><use href="#brand-logo" x="5" y="5" width="1107" height="340"/></svg>' for x in (-10, 255))
    side_grass = '<svg x="640" y="276" width="270" height="25" viewBox="40 185 1030 77" class="gb" preserveAspectRatio="none"><use href="#brand-logo" x="5" y="5" width="1107" height="340"/></svg>'

    svg = f'''<svg id="yardsvg" viewBox="0 24 1200 456" aria-hidden="true" focusable="false">
<defs>
  <linearGradient id="ysky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfe0f2"/><stop offset="1" stop-color="#f1eedf"/></linearGradient>
  <linearGradient id="ysky-w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fb0bf"/><stop offset="1" stop-color="#e6e9ea"/></linearGradient>
  <linearGradient id="ysoil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6e5034"/><stop offset=".25" stop-color="#5f4430"/><stop offset="1" stop-color="#3b2a1d"/></linearGradient>
  <pattern id="yfrost" width="14" height="10" patternUnits="userSpaceOnUse"><rect width="14" height="10" fill="rgba(200,228,248,.42)"/><path d="M2 5h5M4.5 2.5v5" stroke="rgba(255,255,255,.8)" stroke-width="1.2"/></pattern>
  <clipPath id="ylawn"><rect x="0" y="260" width="430" height="44"/></clipPath>
  <clipPath id="yside"><rect x="650" y="260" width="110" height="44"/></clipPath>
  <clipPath id="ysky-c"><rect x="0" y="0" width="1200" height="300"/></clipPath>
</defs>
<rect width="1200" height="300" fill="url(#ysky)"/>
<rect id="sky-w" width="1200" height="300" fill="url(#ysky-w)" opacity="0"/>
<!-- house -->
<polygon points="738,134 955,46 1172,134" fill="#3a3d39"/>
<polygon points="738,134 955,46 1172,134" fill="none" stroke="#2a2c29" stroke-width="3"/>
<rect id="roof-snow" x="740" y="120" width="430" height="0" fill="#fff"/>
<rect x="760" y="132" width="390" height="170" fill="#efe5cf"/>
{siding}
<rect x="880" y="156" width="72" height="70" fill="#4d6f84" stroke="#fffaf0" stroke-width="5"/><line x1="916" x2="916" y1="156" y2="226" stroke="#fffaf0" stroke-width="3"/>
<rect x="990" y="156" width="72" height="70" fill="#4d6f84" stroke="#fffaf0" stroke-width="5"/><line x1="1026" x2="1026" y1="156" y2="226" stroke="#fffaf0" stroke-width="3"/>
<rect x="1084" y="204" width="48" height="96" fill="#9a1a1f"/><circle cx="1124" cy="254" r="3" fill="#e8c56a"/>
<rect x="1074" y="296" width="68" height="6" fill="#bdb6a6"/>
<!-- rachio -->
<path d="M808 258 V300" stroke="#2a2a27" stroke-width="2" stroke-dasharray="3 3"/>
<rect x="790" y="212" width="36" height="46" rx="7" fill="#20201e"/>
<rect id="rachio-scr" x="796" y="219" width="24" height="16" rx="3" fill="#0d1610"/>
<text id="rachio-txt" x="808" y="230" text-anchor="middle" fill="#7cf09a" font-size="6.5" font-weight="500">OFF</text>
<circle id="rachio-ring" cx="808" cy="247" r="5" fill="none" stroke="#555" stroke-width="2"/>
<!-- ground -->
<rect x="0" y="300" width="1200" height="260" fill="url(#ysoil)"/>
{pebbles}
{roots}
<!-- basement -->
<rect x="763" y="303" width="384" height="148" fill="#d8cfbd" stroke="#8b8273" stroke-width="7"/>

<!-- driveway -->
<rect x="430" y="298" width="220" height="12" fill="#c9c3b6"/>
<rect x="430" y="310" width="220" height="18" fill="#9d9586"/>
<text x="540" y="307.5" text-anchor="middle" fill="#6d675c" font-size="8" letter-spacing="1.5">DRIVEWAY</text>
<!-- sleeve -->
<rect x="424" y="352" width="236" height="44" rx="22" fill="#f3f2ec" fill-opacity=".92" stroke="#a7a69c" stroke-width="2"/>
<text x="436" y="347" fill="#f3e9d2" font-size="9" letter-spacing="1">SCH 40 SLEEVE</text>
<!-- valve box -->
<rect x="652" y="322" width="98" height="48" rx="6" fill="rgba(0,0,0,.2)" stroke="rgba(30,24,16,.6)" stroke-width="1.5" stroke-dasharray="4 3"/>
<!-- pipes -->
{pipes_base}
<g fill="none" stroke="#3d9be0" stroke-linecap="butt" stroke-linejoin="round">{flows}</g>
<g id="air" fill="#ffffff"></g>
<!-- meter + shutoff -->
<rect x="1094" y="420" width="18" height="24" rx="3" fill="#39424a"/>
<circle cx="1050" cy="432" r="8" fill="#2a2a27"/>
<line id="shut-h" x1="1050" y1="432" x2="1050" y2="414" stroke="#b5121b" stroke-width="5" stroke-linecap="round"/>
<text x="1050" y="470" text-anchor="middle" fill="#f3e9d2" font-size="9" letter-spacing="1">SHUTOFF</text>
<text x="1194" y="470" text-anchor="end" fill="#f3e9d2" font-size="9" letter-spacing="1">CITY WATER</text>
<!-- pvb -->
<rect x="726" y="206" width="32" height="26" rx="5" fill="#c9a24a" stroke="#8d6e2a" stroke-width="1.5"/>
<rect x="734" y="194" width="16" height="13" rx="3" fill="#2c6db5"/>
<rect id="pvb-cover" x="720" y="188" width="44" height="52" rx="10" fill="#7c8590" stroke="#5b636c" stroke-width="2" opacity="0"/>
<!-- manifold valves -->
<rect x="665" y="336" width="14" height="18" rx="3" fill="#2e5a3c"/><rect x="668" y="330" width="8" height="7" rx="2" fill="#1d3a26"/>
<rect x="693" y="336" width="14" height="18" rx="3" fill="#2e5a3c"/><rect x="696" y="330" width="8" height="7" rx="2" fill="#1d3a26"/>
<circle class="ring" id="rg-v" cx="686" cy="344" r="26" fill="none" stroke="#ffd36b" stroke-width="2.5" opacity="0"/>
<path d="M808 300 V318 H704 V330" stroke="#1a1a18" stroke-width="1.5" fill="none" stroke-dasharray="3 2"/>
<!-- lawn -->
<rect id="lawn-a" x="0" y="296" width="430" height="8" fill="#4f8a3a"/>
<rect id="lawn-b" x="650" y="296" width="110" height="8" fill="#4f8a3a"/>
<g id="g-lawn" clip-path="url(#ylawn)" style="color:#5a9a42">{grass_tiles}</g>
<g id="g-side" clip-path="url(#yside)" style="color:#5a9a42">{side_grass}</g>

<rect x="652" y="294" width="98" height="7" rx="2" fill="#2a2a27"/>
<rect id="snow-ground" x="0" y="294" width="1200" height="0" fill="#fbfdff"/>
{heads}
{sprays}
{puffs}
<!-- frost -->
<rect id="frost" x="0" y="302" width="760" height="0" fill="url(#yfrost)"/>
<line id="frost-line" x1="0" x2="760" y1="302" y2="302" stroke="#cfe9fb" stroke-width="1.5" stroke-dasharray="6 5" opacity="0"/>
<text id="frost-l" x="16" y="316" fill="#e6f4fd" font-size="9.5" letter-spacing="1.5" opacity="0">FROST LINE</text>
<g id="snow" clip-path="url(#ysky-c)" fill="#fff"></g>
<text x="16" y="448" fill="#f3e9d2" font-size="9" letter-spacing="1" opacity=".8">ZONE 1</text>
<text x="16" y="400" fill="#f3e9d2" font-size="9" letter-spacing="1" opacity=".8">ZONE 2</text>
<!-- markers -->
{marker(1, 930, 412)}
{marker(2, 700, 204)}
{marker(3, 704, 414)}
{marker(4, 542, 428)}
{marker(5, 190, 424)}
{marker(6, 848, 214)}
</svg>'''
    # zone labels sit beside the lines they name
    svg = svg.replace('<text x="16" y="448"', '<text x="140" y="358"').replace('<text x="16" y="400"', '<text x="250" y="402"')
    return svg

if __name__ == '__main__':
    print(build())
