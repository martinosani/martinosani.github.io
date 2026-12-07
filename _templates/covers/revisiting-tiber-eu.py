"""Generate a dark 'shield over dotted Europe' cover (1200x630) as HTML+SVG."""
import math, random, sys

W, H = 1200, 630
random.seed(7)

# --- Approximate land polygons (lon, lat) - coarse, for a dot-matrix map ----
LAND = {
"mainland": [(-9.5,37),(-8.9,42),(-9,43.2),(-1.5,43.4),(-1.2,46),(-2.5,47.3),(-4.6,48.4),(-1.5,48.7),(-1.3,49.7),(1.5,50.2),(2,51),(4,51.5),(4.8,53),(7,53.5),(8.5,53.8),(8.7,54.9),(9.9,54.8),(11,54),(14,54),(18,54.8),(19.6,54.4),(21.2,55.2),(21,56.8),(21.6,57.5),(23,57),(24.4,57.5),(23.5,59.2),(28,59.5),(30.3,60),(40,61),
             (40,47),(38,47),(35.5,45.4),(33.6,44.4),(32.5,45.4),(31,46.6),(29.7,45.2),(28.6,43.5),(28,42),(29,41.2),(26.6,40.6),(26,40.9),(24,40.7),(23.6,40),(22.6,40.5),(23,39.2),(24,38),(23,37.5),(23,36.5),(21.7,36.8),(21,38.3),(20.2,39.5),(19.4,40.4),(19.5,41.8),(18.5,42.4),(17,43.2),(15.2,44.2),(13.7,45.6),(12.3,45.4),(12.3,44.3),(13.6,43.6),(14.9,42),(16.1,41.9),(18.5,40.1),(17,40.5),(16.5,39),(15.7,37.9),(15.7,40),(14.3,40.7),(12.5,41.6),(11,42.4),(10.3,43.6),(9,44.4),(7.5,43.8),(5.5,43.2),(4.4,43.4),(3,43),(3.2,41.9),(0.8,41),(0,39.8),(0.2,38.8),(-0.7,37.6),(-2.1,36.7),(-4.4,36.7),(-5.6,36),(-6.3,36.8),(-7.4,37.2),(-8.9,37)],
"britain": [(-5.7,50.1),(-3.5,50.4),(1.4,51.2),(1.7,52.7),(0.2,53.3),(-0.4,54.4),(-1.6,55.6),(-2.2,56.3),(-1.8,57.6),(-3.3,58.6),(-5,58.6),(-5.8,57.4),(-5.6,56.2),(-5,55.3),(-4.8,54.8),(-3.4,54.9),(-3.2,54.1),(-3,53.4),(-4.6,53.3),(-4.1,52.4),(-5.3,51.8),(-3.1,51.5),(-4.5,51),(-5.7,50.1)],
"ireland": [(-6.1,52.2),(-6,53.9),(-5.6,54.6),(-7.2,55.3),(-8.5,54.7),(-10,54.1),(-9.6,53.2),(-10.4,51.9),(-9.5,51.5),(-8,51.7),(-6.1,52.2)],
"scandinavia": [(5.5,58.6),(7,58),(8.5,58.2),(10.5,59.2),(11.2,58.9),(12,57.7),(12.6,56.2),(14.3,55.5),(15.9,56.1),(16.6,57.5),(16.6,58.6),(18.5,59.3),(17.3,60.6),(17.4,62.3),(19.5,63.5),(21.3,64.5),(22.5,65.8),(25.4,65),(24.6,64),(21.5,63),(21.4,61),(22.8,60),(25,60.2),(28,60.5),(30.3,61.3),(31.5,62.9),(30,64.8),(30,67.2),(29,69.8),(25.8,71.1),(20,70),(16.2,68.5),(14,67.4),(12.4,65.3),(10.4,63.6),(5.2,62.1),(4.9,60.4),(5.5,58.6)],
"karelia": [(30.3,61.3),(40,61),(40,66),(37.5,66.2),(34.5,66.6),(41,67),(41,68),(35.5,69.2),(31,69.7),(29,69.8),(30,67.2),(30,64.8),(31.5,62.9)],
"denmark": [(8.1,55.5),(8.6,57.1),(10.6,57.7),(10.4,56.5),(10.9,56.2),(10.1,55.4),(9.6,54.9),(8.6,54.9)],
"zealand": [(11,55.3),(11.2,55.9),(12.6,56),(12.4,55.2)],
"sicily": [(12.4,38.1),(15.6,38.3),(15.1,36.7),(12.4,37.7)],
"sardinia": [(8.2,41),(9.6,41.2),(9.7,39.1),(8.4,38.9)],
"corsica": [(8.6,43),(9.5,42.9),(9.4,41.4),(8.7,41.7)],
"crete": [(23.5,35.6),(26.3,35.4),(26,35),(23.6,35.2)],
"iceland": [(-24,65.5),(-22,66.4),(-16,66.5),(-13.6,65.2),(-15,64.3),(-18.7,63.4),(-22.5,63.8)],
"turkey": [(26.2,40.1),(29,41),(31.4,41.2),(35,42),(40,41),(40,36.6),(36.2,36.6),(35.5,36.6),(32.8,36),(30.6,36.6),(29,36.6),(27.3,37.1),(26.4,38.4),(26.8,39.4)],
"thrace": [(26.1,40.6),(26.6,40.6),(29,41.2),(28,42),(26.5,41.9)],
"east": [(40,38),(40,72),(65,72),(65,38)],
"africa": [(-12,27),(-9.8,30),(-9.5,32.5),(-6.8,34.2),(-6,35.8),(-5.3,35.9),(-2,35.1),(1,36.5),(3,36.8),(8.6,36.9),(9.9,37.3),(11.1,37),(10.2,36.3),(11,35.6),(10.1,34.3),(11.4,33.2),(15,32.4),(19.9,30.9),(20.1,32.3),(23,32.6),(25,31.8),(29,30.9),(32.3,31.3),(34.5,31.6),(35.9,34.5),(36,36.6),(40,36.6),(40,25),(-12,25)],
}

def inside(pt, poly):
    x, y = pt; n = len(poly); c = False
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]; xj, yj = poly[j]
        if ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / (yj - yi + 1e-12) + xi):
            c = not c
        j = i
    return c

HOLES = [
    # Caspian Sea
    [(47,45.5),(49,46.6),(51.5,47),(53.2,45.3),(51,44.5),(51.3,43.2),(52.8,41.3),(53.9,38.5),(49,38.1),(49.4,40.2),(47.5,42.5)],
    # eastern tip of the Black Sea
    [(39.9,41),(41.6,41.6),(41.5,42.6),(40,43.6)],
    # Sea of Azov
    [(35,45.4),(35,46.3),(37.5,47.1),(39.3,47.2),(38.2,46.2),(36.6,45.3)],
]

def is_land(lon, lat):
    if any(inside((lon, lat), h) for h in HOLES):
        return False
    return any(inside((lon, lat), p) for p in LAND.values())

# Projection: simple equirectangular scaled by cos(50 deg), centred on Europe
SCALE = 21.0              # px per degree latitude
KX = math.cos(math.radians(50))
LON0, LAT0 = 13.0, 52.0   # map centre
CX, CY = W / 2, H / 2 + 20

def inv(x, y):
    lon = LON0 + (x - CX) / (SCALE * KX)
    lat = LAT0 - (y - CY) / SCALE
    return lon, lat

dots = []
STEP = 7.0
for gy in range(int(H / STEP) + 2):
    for gx in range(int(W / STEP) + 2):
        x = gx * STEP + (STEP / 2 if gy % 2 else 0)
        y = gy * STEP
        lon, lat = inv(x, y)
        if is_land(lon, lat):
            # fade towards the edges of the canvas
            d = math.hypot((x - CX) / (W * 0.62), (y - CY) / (H * 0.75))
            a = max(0.0, min(1.0, 1.15 - d)) * random.uniform(0.55, 1.0)
            if a > 0.05:
                dots.append((x, y, a))

dot_svg = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.55" fill-opacity="{a:.2f}"/>' for x, y, a in dots)

# --- Background particles ----------------------------------------------------
parts = []
for _ in range(140):
    x, y = random.uniform(0, W), random.uniform(0, H)
    parts.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(0.5,1.4):.1f}" fill-opacity="{random.uniform(0.08,0.35):.2f}"/>')
parts_svg = "".join(parts)

# --- Shield geometry ---------------------------------------------------------
SX, SY = W / 2, 70            # top centre
SW, SH = 470, 500             # width, height
def shield_path(inset=0):
    l, r = SX - SW / 2 + inset, SX + SW / 2 - inset
    t = SY + inset
    b = SY + SH - inset * 1.25
    mid = SY + SH * 0.52
    notch = 20 - inset * 0.5
    return (f"M{l},{t+notch} Q{l},{t} {l+notch},{t} "
            f"L{SX-60},{t} Q{SX},{t+18} {SX+60},{t} "
            f"L{r-notch},{t} Q{r},{t} {r},{t+notch} "
            f"L{r},{mid} C{r},{mid+120} {SX+120},{b-60} {SX},{b} "
            f"C{SX-120},{b-60} {l},{mid+120} {l},{mid} Z")

# Circuit network inside the shield
nodes_top = [(SX, 128), (SX - 70, 150), (SX + 70, 150), (SX - 120, 118), (SX + 120, 118)]
edges_top = [(0, 1), (0, 2), (1, 3), (2, 4)]
nodes_bot = [(SX, 330), (SX - 95, 365), (SX + 95, 365), (SX - 150, 405), (SX - 40, 420), (SX + 40, 420),
             (SX + 150, 405), (SX, 470), (SX - 95, 455), (SX + 95, 455)]
edges_bot = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6), (4, 7), (5, 7), (3, 8), (6, 9), (8, 7), (9, 7), (0, 4), (0, 5)]

def net(nodes, edges):
    s = "".join(f'<line x1="{nodes[a][0]}" y1="{nodes[a][1]}" x2="{nodes[b][0]}" y2="{nodes[b][1]}"/>' for a, b in edges)
    s += "".join(f'<circle class="node" cx="{x}" cy="{y}" r="{8 if i == 0 else 6}"/>' for i, (x, y) in enumerate(nodes))
    return s

# HUD rings
def arc(r, a0, a1):
    x0, y0 = CX + r * math.cos(math.radians(a0)), CY + r * math.sin(math.radians(a0))
    x1, y1 = CX + r * math.cos(math.radians(a1)), CY + r * math.sin(math.radians(a1))
    large = 1 if (a1 - a0) % 360 > 180 else 0
    return f'M{x0:.1f},{y0:.1f} A{r},{r} 0 {large} 1 {x1:.1f},{y1:.1f}'

rings = "".join([
    f'<path d="{arc(420,150,210)}" class="ring" stroke-width="2"/>',
    f'<path d="{arc(420,-30,30)}" class="ring" stroke-width="2"/>',
    f'<path d="{arc(452,140,220)}" class="ring dash" stroke-width="10"/>',
    f'<path d="{arc(452,-40,40)}" class="ring dash" stroke-width="10"/>',
    f'<path d="{arc(500,155,205)}" class="ring faint" stroke-width="1.5"/>',
    f'<path d="{arc(500,-25,25)}" class="ring faint" stroke-width="1.5"/>',
])

html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>
html,body{{margin:0;padding:0;background:#061428}}
svg{{display:block}}
.dots circle{{fill:#cfe3ff}}
.parts circle{{fill:#9cc7ff}}
.ring{{fill:none;stroke:#5fa8ff;stroke-opacity:.45}}
.ring.dash{{stroke-dasharray:3 9;stroke-opacity:.35}}
.ring.faint{{stroke-opacity:.18}}
.net line{{stroke:#8fd0ff;stroke-width:2;stroke-opacity:.75}}
.net .node{{fill:#bfe6ff;stroke:#ffffff;stroke-width:1.5;filter:url(#glow)}}
.title{{font-family:'Segoe UI Semibold','Segoe UI',sans-serif;font-weight:600;fill:#ffffff;letter-spacing:1px}}
.subtitle{{font-family:'Segoe UI',sans-serif;fill:#d9ecff;letter-spacing:3.5px}}
</style></head><body>
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <radialGradient id="bg" cx="50%" cy="55%" r="75%">
      <stop offset="0" stop-color="#1f4f86"/>
      <stop offset="0.45" stop-color="#0f2d55"/>
      <stop offset="1" stop-color="#050f20"/>
    </radialGradient>
    <linearGradient id="rim" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#f4f7fb"/>
      <stop offset="0.3" stop-color="#9aa7b8"/>
      <stop offset="0.55" stop-color="#e9eef5"/>
      <stop offset="0.8" stop-color="#7d8a9c"/>
      <stop offset="1" stop-color="#d7dee8"/>
    </linearGradient>
    <linearGradient id="face" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#2a6cb3"/>
      <stop offset="0.5" stop-color="#174a86"/>
      <stop offset="1" stop-color="#0c2d57"/>
    </linearGradient>
    <linearGradient id="sheen" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#ffffff" stop-opacity=".18"/>
      <stop offset="0.45" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <filter id="shadow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur in="SourceAlpha" stdDeviation="14"/><feOffset dy="10"/>
      <feComponentTransfer><feFuncA type="linear" slope=".6"/></feComponentTransfer>
      <feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <filter id="halo" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="30"/></filter>
    <clipPath id="faceclip"><path d="{shield_path(22)}"/></clipPath>
  </defs>

  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <g class="parts">{parts_svg}</g>
  <g class="dots">{dot_svg}</g>
  <g>{rings}</g>

  <path d="{shield_path(0)}" fill="#5fb0ff" opacity=".35" filter="url(#halo)"/>
  <g filter="url(#shadow)">
    <path d="{shield_path(0)}" fill="url(#rim)"/>
    <path d="{shield_path(10)}" fill="#1b2d45"/>
    <path d="{shield_path(22)}" fill="url(#face)"/>
  </g>
  <g clip-path="url(#faceclip)">
    <g class="net">{net(nodes_top, edges_top)}{net(nodes_bot, edges_bot)}</g>
    <line x1="{SX-200}" y1="300" x2="{SX+200}" y2="300" stroke="#9fd2ff" stroke-opacity=".55" stroke-width="2"/>
    <path d="{shield_path(22)}" fill="url(#sheen)"/>
  </g>
  <!-- rivets -->
  {''.join(f'<circle cx="{x}" cy="{y}" r="4.5" fill="#2a3b52" stroke="#c9d3df" stroke-width="1.5"/>' for x, y in [(SX-218,95),(SX+218,95),(SX-222,330),(SX+222,330),(SX-120,500),(SX+120,500)])}

  <text x="{SX}" y="242" text-anchor="middle" class="title" font-size="74" filter="url(#glow)">TIBER-EU</text>
  <text x="{SX}" y="282" text-anchor="middle" class="subtitle" font-size="21">CYBERSECURITY FRAMEWORK</text>
</svg>
</body></html>"""

open(sys.argv[1], "w", encoding="utf-8").write(html)
print("dots:", len(dots))
