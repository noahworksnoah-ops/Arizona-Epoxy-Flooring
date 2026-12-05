#!/usr/bin/env python3
"""Arizona Epoxy Flooring — static site generator.

Change a setting and rebuild every page in one step, for example:

    python3 _src/build.py phone=6025550123 email=hello@example.com

Settings are remembered in site.json next to this file. See README.md.
Every page, the sitemap and the structured data are rebuilt from these settings.
"""
import json, os, random, shutil, sys, html, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
_default_out = os.path.join(HERE, '..') if os.path.basename(HERE) == '_src' else os.path.join(HERE, '..', 'out')
_sets = [x for x in sys.argv[1:] if '=' in x and x.split('=', 1)[0].replace('_', '').isalnum()]
_paths = [x for x in sys.argv[1:] if x not in _sets]
OUT = os.path.abspath(_paths[0] if _paths else _default_out)
STATIC = os.environ.get('AEF_STATIC', os.path.join(HERE, '..', 'static'))
TODAY = datetime.date.today().isoformat()

# --------------------------------------------------------------------------
# Business settings. Empty values are left OFF the site rather than faked.
# --------------------------------------------------------------------------
SITE = {
    'name': 'Arizona Epoxy Flooring',
    'legal_name': '',              # e.g. "NoahWorks LLC dba Arizona Epoxy Flooring"
    'url': 'https://www.arizonaepoxyflooringco.com',   # the address the site will live at (no trailing slash)
    'phone': '',                   # digits with country code, e.g. "+16025550123"
    'phone_display': '',           # e.g. "(602) 555-0123"
    'email': '',
    'hours': 'Monday to Saturday, 8 AM to 6 PM',
    'license': '',                 # Arizona ROC number. Leave empty until issued.
    'insured': False,              # set True only once a liability policy is active
    'form_key': '',                # Web3Forms access key: sends booking requests to your inbox
    'google_booking_url': '',      # Google Calendar appointment schedule link (replaces the request form)
    'ga4': '',                     # Google Analytics measurement ID, e.g. "G-XXXXXXX"
    'google_ads': '',              # Google Ads tag ID, e.g. "AW-XXXXXXX"
    'meta_pixel': '',
    'google_profile': '',          # Google Business Profile link
    'facebook': '', 'instagram': '',
    'reviews': [],                 # [{"name": "Dana R.", "place": "Gilbert", "text": "..."}]
    'gallery': [],                 # [{"src": "assets/img/jobs/1.jpg", "alt": "...", "caption": "..."}]
}
_override = os.path.join(HERE, 'site.json')
_saved = json.load(open(_override)) if os.path.exists(_override) else {}

def _coerce(key, val):
    val = val.strip()
    if key == 'insured':
        return val.lower() in ('1', 'yes', 'true', 'on', 'y')
    if key in ('reviews', 'gallery'):
        return json.loads(val)
    if key == 'url':
        val = val.rstrip('/')
        return val if val.startswith('http') else 'https://' + val
    if key == 'phone':
        d = ''.join(ch for ch in val if ch.isdigit())
        if len(d) == 10: d = '1' + d
        return '+' + d if d else ''
    return val

for _s in _sets:
    _k, _v = _s.split('=', 1)
    if _k not in SITE and _k != 'form_url':
        sys.exit('Unknown setting "%s". Settings: %s' % (_k, ', '.join(sorted(SITE))))
    _saved[_k] = _coerce(_k, _v)
    if _k == 'phone' and not any(x.startswith('phone_display=') for x in _sets):
        _d = _saved['phone'][-10:]
        _saved['phone_display'] = '(%s) %s-%s' % (_d[:3], _d[3:6], _d[6:]) if len(_d) == 10 else ''
if _sets:
    json.dump(_saved, open(_override, 'w'), indent=1)
SITE.update(_saved)
for k in ('form_key', 'form_url'):
    if os.environ.get('AEF_' + k.upper()):
        SITE[k] = os.environ['AEF_' + k.upper()]

PRICES = {'solid': (4, 5), 'flake': (6, 8), 'custom': (7, 9), 'metallic': (9, 12)}
SIZES = [('1-car', 250), ('2-car', 400), ('3-car', 600)]

# --------------------------------------------------------------------------
# Finish catalog (matches the supplier range, November 2026)
# --------------------------------------------------------------------------
def slug(s):
    return ''.join(ch if ch.isalnum() else '-' for ch in s.lower()).strip('-').replace('--', '-')

FLAKE = [
    ('Domino', ['#6B6E72', '#111214', '#F2F2F2', '#9A9DA1'], 'files/Domino-TN_d45bab71-952a-4c79-9064-b9eadd6bfc68.jpg'),
    ('Gravel', ['#7E8185', '#3A3D41', '#D5D7DA', '#A1A4A8'], 'files/Gravel-TN_c8401d5f-1ef3-477e-80f4-ef10e7f4cd77.jpg'),
    ('Raven', ['#26282B', '#0B0C0D', '#6F7377', '#45484C'], 'files/Raven-TN_9de681a2-e7c2-41b4-b748-1be4750748a6.jpg'),
    ('Nightfall', ['#3F454D', '#0F1114', '#9AA3AD', '#5D6B7A'], 'files/Nightfall-TN_fc733b05-39bb-4261-b229-0f7f539bb072.jpg'),
    ('Wombat', ['#8E8A84', '#2E2C2A', '#E9E5DE', '#B3A693'], 'files/wombat.jpg'),
    ('Shoreline', ['#B9AE9C', '#7C7468', '#F1EEE7', '#D3C6AE'], 'files/Shoreline-TN_10466829-377d-4132-942e-e0ff60628741.jpg'),
    ('Coyote', ['#A39480', '#5F5446', '#E3DACB', '#8A8D90'], 'files/FB-513_COYOTE_1.4.jpg'),
    ('Creekbed', ['#8B7B69', '#4B4138', '#D9CFC0', '#6F7377'], 'files/Creekbed-TN_9cc996c8-65d6-4ce2-be02-8b56382758d5.jpg'),
    ('Outback', ['#A98C6A', '#5A4330', '#E6D9C3', '#C6A982'], 'files/Outback-TN_d34b0d4d-a950-4c7d-a97a-8357398e2cbe.jpg'),
    ('Cabin Fever', ['#7A5F47', '#2A211B', '#D8C4A6', '#A5825E'], 'files/cabinfever_35b80acd-be3a-4e7d-9f11-2f681451ea35.webp'),
    ('Tidal Wave', ['#5E7389', '#1F3550', '#E8ECEF', '#8FA6BC'], 'files/TidalWave-TN_610d8d37-7368-4b9d-a071-1d947845f40f.jpg'),
    ('Orbit', ['#4A5F85', '#14181F', '#EDEFF2', '#2F4FA0'], 'files/Orbit-TN_8dd64917-625e-4236-b5bc-fd24a6551189.jpg'),
    ('Comet', ['#55697F', '#171B21', '#DDE2E7', '#7D93AD'], 'files/FB-711_COMET_1.4.jpg'),
    ('Carbon Marble', ['#3A3C40', '#151617', '#8C9096', '#5C6066'], 'files/Carbon.png'),
    ('Schist Marble', ['#9EA1A5', '#5F6367', '#F0F1F2', '#C3C6C9'], 'files/Screenshot2025-05-14080428.png'),
    ('Basalt Marble', ['#4F4239', '#1E1915', '#A08B78', '#6E5C4E'], 'files/Basalt.jpg'),
]
METAL = [
    ('Bright White', '#E6E9EC'), ('Ultra Sparkle White', '#F1F3F5'), ('Silver Pearl', '#D5D9DD'), ('Flash Silver', '#C2C7CC'),
    ('Iron Silver', '#9EA4AA'), ('Magnetic Silver', '#868C93'), ('Silver Gray', '#9A9FA5'), ('Satin Gray', '#7A7F85'),
    ('Luster Grey', '#6D7278'), ('Black Pearl', '#24272B'),
    ('Flash Ice Blue', '#9CC9E3'), ('Sky Blue', '#3F7FC4'), ('Rainbow Blue', '#3F7FD0'), ('Cobalt Blue', '#1F4FA8'),
    ('Sapphire Blue', '#1B3F86'), ('Blue Green', '#2A8C9A'), ('Peacock Green', '#1F8A80'), ('Flash Jade', '#3FA58C'),
    ('Fresh Green', '#4FB06A'), ('Synstar Green', '#2E9A55'), ('Luster Green', '#5E9C6B'), ('Blackish Green', '#1F3B30'),
    ('Violet Blue', '#5055B8'), ('Magic Violet', '#7A4FB0'), ('Synstar Purple', '#6A2F9A'), ('Iridescent Violet', '#9A7AD0'),
    ('Luster Violet', '#8A66B0'), ('Red Violet', '#8E2F5E'), ('Pink', '#E3A1B8'), ('Rose Gold', '#C99383'),
    ('Flash Red Rose', '#C2415A'), ('Synstar Red', '#B3262E'), ('Flash Scarlet', '#C8322B'), ('Synstar Orange', '#D9742A'),
    ('Saffron', '#E09A2E'), ('Lemon Yellow', '#E6D34A'), ('Flash Light Gold', '#E3C878'), ('Bright Gold', '#D9B13B'),
    ('Synstar Gold', '#D4A72C'), ('Aztec Gold', '#B8862F'), ('Bronze', '#8C6234'), ('Bronze Brown', '#6E4A2A'),
    ('Chestnut Brown', '#7A452C'), ('Red Brown', '#7E3B2A'), ('Coffee', '#5A3E2B'),
]
METAL_FILES = {'Flash Jade': 'Flash-Jade-Metallic_Epoxy-Pigment.png', 'Synstar Green': 'Synstar-GreenBlackish-Green-Metallic_Epoxy-Pigment.png',
               'Blackish Green': 'Blackish-Green-Metallic_Epoxy-Pigment.png', 'Luster Grey': 'Luster_Gray.png',
               'Aztec Gold': 'Aztec_Gold_ff4ce028-ee71-4e13-8f8c-14a4794a2feb.png', 'Coffee': 'Coffee2.png', 'Synstar Orange': 'Synstar_orange.png',
               'Flash Red Rose': 'Flash_Red_Rose_8e303f7b-8e8a-4eca-8810-ad87963f2347.png', 'Pink': 'metallic-epoxy-pigment-pink.jpg'}
ACCENT = [('White', '#EDEDEA', 'products/white.jpg'), ('Black', '#1B1D20', 'products/black.jpg'), ('Granite', '#7C8086', 'files/granite.jpg'),
          ('Powder Blue', '#9DBFE0', 'files/PowderBlue_d665fcb2-9a08-4963-bbba-bb200c69c5e6.jpg'), ('True Blue', '#1F56B0', 'products/blue.jpg'),
          ('Amethyst Purple', '#6B3FA0', 'products/purple.jpg'), ('Cherry Bomb Red', '#B3202A', 'products/red.jpg'), ('Orange', '#E0762A', 'products/orange.jpg'),
          ('Primary Yellow', '#E8C61E', 'products/canary_20yellow.jpg'), ('Lime Green', '#8CC63F', 'products/green.jpg')]
SOLID = [('White', '#F2F2EF'), ('Light Gray', '#C4C8CC'), ('Medium Gray', '#8D9298'), ('Black', '#1B1D20'), ('Tan', '#B39A78'), ('Royal Blue', '#1F4FA8')]

SYSTEMS = [
    {'id': 'flake', 'label': 'Signature Flake', 'kind': 'flake', 'accent': True, 'lo': PRICES['flake'][0], 'hi': PRICES['flake'][1],
     'blurb': 'Multi-tone vinyl flake broadcast over a tinted epoxy base and sealed under a clear, UV-stable topcoat. Textured, forgiving and easy to clean.',
     'colors': [{'n': n, 'id': slug(n), 'c': c, 'p': p} for n, c, p in FLAKE]},
    {'id': 'metallic', 'label': 'Designer Metallic', 'kind': 'metal', 'accent': False, 'lo': PRICES['metallic'][0], 'hi': PRICES['metallic'][1],
     'blurb': 'Metallic pigments moved by hand through clear resin, so every floor has its own flow and depth. High gloss, and colors can be combined.',
     'colors': [{'n': n, 'id': slug(n), 'h': h, 'p': 'files/' + METAL_FILES.get(n, n.replace(' ', '_') + '.png')} for n, h in METAL]},
    {'id': 'custom', 'label': 'Custom Blend', 'kind': 'flake1', 'accent': False, 'lo': PRICES['custom'][0], 'hi': PRICES['custom'][1],
     'blurb': 'A single-color flake floor in a bold accent color, or the starting point for a blend mixed only for you. We build sample boards around it.',
     'colors': [{'n': n, 'id': slug(n), 'h': h, 'p': p} for n, h, p in ACCENT]},
    {'id': 'solid', 'label': 'Solid Color', 'kind': 'solid', 'accent': False, 'lo': PRICES['solid'][0], 'hi': PRICES['solid'][1],
     'blurb': 'One seamless color under a clear topcoat. Clean, uniform and simple to maintain.',
     'colors': [{'n': n, 'id': slug(n), 'h': h} for n, h in SOLID]},
]
N_FINISHES = sum(len(s['colors']) for s in SYSTEMS)

CATALOG_JS = r'''/* Finish catalog and swatch painting. Generated by build.py. */
(function () {
  var BASE = 'https://cdn.shopify.com/s/files/1/0782/3150/3151/';
  var SYSTEMS = __DATA__;
  function shade(hex, f) {
    var n = parseInt(hex.slice(1), 16), r = n >> 16, g = (n >> 8) & 255, b = n & 255;
    function ch(v) { v = f < 0 ? v * (1 + f) : v + (255 - v) * f; return Math.max(0, Math.min(255, Math.round(v))); }
    return 'rgb(' + ch(r) + ',' + ch(g) + ',' + ch(b) + ')';
  }
  function hash(s) { var h = 2166136261; for (var i = 0; i < s.length; i++) { h = Math.imul(h ^ s.charCodeAt(i), 16777619) >>> 0; } return h; }
  function rng(seed) { var s = seed >>> 0; return function () { s = (Math.imul(s, 1664525) + 1013904223) >>> 0; return s / 4294967296; }; }
  var cache = {};
  /* A drawn, seamless flake tile used until (or instead of) the product photo. */
  function tile(cols, key) {
    if (cache[key]) { return cache[key]; }
    var r = rng(hash(key)), S = 120, out = '<svg xmlns="http://www.w3.org/2000/svg" width="' + S + '" height="' + S + '" viewBox="0 0 ' + S + ' ' + S + '"><rect width="' + S + '" height="' + S + '" fill="' + cols[0] + '"/>';
    for (var i = 0; i < 170; i++) {
      var x = r() * S, y = r() * S, rad = 2.6 + r() * 5.2, n = 4 + Math.floor(r() * 2), rot = r() * 6.283, col = cols[1 + Math.floor(r() * (cols.length - 1))], pts = [];
      for (var j = 0; j < n; j++) { var a = rot + j * 6.283 / n + (r() - 0.5) * 0.7, d = rad * (0.7 + r() * 0.5); pts.push([x + Math.cos(a) * d, y + Math.sin(a) * d]); }
      var sx = [0], sy = [0];
      if (x < 10) { sx.push(S); } if (x > S - 10) { sx.push(-S); }
      if (y < 10) { sy.push(S); } if (y > S - 10) { sy.push(-S); }
      for (var p = 0; p < sx.length; p++) { for (var q = 0; q < sy.length; q++) {
        out += '<polygon points="' + pts.map(function (t) { return Math.round(t[0] + sx[p]) + ',' + Math.round(t[1] + sy[q]); }).join(' ') + '" fill="' + col + '"/>';
      } }
    }
    out += '</svg>';
    cache[key] = 'url("data:image/svg+xml,' + encodeURIComponent(out) + '")';
    return cache[key];
  }
  function cols(sys, c) { return c.c || [shade(c.h, -0.12), shade(c.h, -0.42), shade(c.h, 0.38), c.h, c.h]; }
  function metal(h) {
    return 'radial-gradient(ellipse 55% 40% at 28% 30%,' + shade(h, 0.5) + ' 0%,transparent 62%),radial-gradient(ellipse 50% 55% at 78% 72%,' + shade(h, -0.5) + ' 0%,transparent 66%),linear-gradient(125deg,' + h + ' 0%,' + shade(h, 0.4) + ' 28%,' + h + ' 46%,' + shade(h, -0.45) + ' 68%,' + shade(h, 0.3) + ' 86%,' + h + ' 100%)';
  }
  function photo(c, w) { return c.p ? 'url("' + BASE + c.p + '?width=' + w + '")' : ''; }
  function isFlake(sys) { return sys.kind === 'flake' || sys.kind === 'flake1'; }
  var api = {
    SYSTEMS: SYSTEMS,
    sys: function (id) { for (var i = 0; i < SYSTEMS.length; i++) { if (SYSTEMS[i].id === id) { return SYSTEMS[i]; } } return null; },
    color: function (sys, id) { for (var i = 0; i < sys.colors.length; i++) { if (sys.colors[i].id === id) { return sys.colors[i]; } } return null; },
    /* paint a small swatch */
    paintSwatch: function (node, sys, c, w) {
      var ph = photo(c, w);
      if (isFlake(sys)) { node.style.background = (ph ? ph + ' center/cover no-repeat,' : '') + tile(cols(sys, c), sys.id + c.id) + ' 0 0/64px 64px repeat'; }
      else if (sys.kind === 'metal') { node.style.background = (ph ? ph + ' center/150% no-repeat,' : '') + metal(c.h); }
      else { node.style.background = c.h; }
    },
    /* how a finish is laid on the garage floor */
    floor: function (sys, c) {
      if (isFlake(sys)) { return (c.p ? photo(c, 400) + ' 0 0/7% auto repeat,' : '') + tile(cols(sys, c), sys.id + c.id) + ' 0 0/4.6% auto repeat'; }
      if (sys.kind === 'metal') { return (c.p ? photo(c, 1000) + ' center/190% auto no-repeat,' : '') + metal(c.h); }
      return c.h;
    },
    accentFloor: function (c) { var s = api.sys('custom'); return (c.p ? photo(c, 400) + ' 3% 2%/7% auto repeat,' : '') + tile(cols(s, c), 'acc' + c.id) + ' 0 0/4.6% auto repeat'; }
  };
  window.AEFCatalog = api;
  function paintStatic() {
    var nodes = document.querySelectorAll('[data-swatch]');
    for (var i = 0; i < nodes.length; i++) { var p = nodes[i].getAttribute('data-swatch').split('.'), s = api.sys(p[0]), c = s && api.color(s, p[1]); if (c) { api.paintSwatch(nodes[i], s, c, 360); } }
  }
  if (document.readyState === 'loading') { document.addEventListener('DOMContentLoaded', paintStatic); } else { paintStatic(); }
})();
'''

# --------------------------------------------------------------------------
# Small helpers
# --------------------------------------------------------------------------
E = html.escape
def write(path, text):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(text)

ICONS = {
    'check': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
    'phone': '<path d="M6 3h4l2 5-2.5 1.5a11 11 0 005 5L16 12l5 2v4a2 2 0 01-2 2A16 16 0 014 5a2 2 0 012-2z"/>',
    'calendar': '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    'swatch': '<rect x="3" y="3" width="7.5" height="7.5" rx="1.5"/><rect x="13.5" y="3" width="7.5" height="7.5" rx="1.5"/><rect x="3" y="13.5" width="7.5" height="7.5" rx="1.5"/><rect x="13.5" y="13.5" width="7.5" height="7.5" rx="1.5"/>',
    'grind': '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="2.5"/><path d="M12 3.5v3M12 17.5v3M3.5 12h3M17.5 12h3"/>',
    'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2.5M12 19v2.5M2.5 12H5M19 12h2.5M5.3 5.3l1.8 1.8M16.9 16.9l1.8 1.8M5.3 18.7l1.8-1.8M16.9 7.1l1.8-1.8"/>',
    'drop': '<path d="M12 3s6 6.5 6 11a6 6 0 01-12 0c0-4.5 6-11 6-11z"/>',
    'shield': '<path d="M12 3l7 3v5.5c0 4.5-3 8-7 9.500-4-1.5-7-5-7-9.5V6l7-3z"/><path d="M9 12l2.2 2.2L15.200 10"/>',
    'doc': '<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4M9 12h7M9 16h7"/>',
    'wrench': '<path d="M14.5 5.5a4 4 0 00-5.2 5.200L4 16l4 4 5.300-5.300a4 4 0 005.200-5.200l-2.600 2.600-2.400-.6-.6-2.400 2.600-2.600z"/>',
    'layers': '<path d="M12 3l9 5-9 5-9-5 9-5z"/><path d="M3 12.500l9 5 9-5M3 17l9 5 9-5"/>',
    'spark': '<path d="M12 3l2.200 5.800L20 11l-5.800 2.200L12 19l-2.200-5.800L4 11l5.800-2.200z"/>',
    'home': '<path d="M4 11l8-7 8 7v9h-5v-6H9v6H4z"/>',
    'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
    'pin': '<path d="M12 21s7-6.200 7-11.500A7 7 0 005 9.500C5 14.800 12 21 12 21z"/><circle cx="12" cy="9.500" r="2.500"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    'chat': '<path d="M4 5h16v11H9l-5 4z"/>',
}
def icon(name):
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + ICONS[name] + '</svg>'

def mark(bg='#162230', fg='#C9A45C', size=None):
    dim = (' width="%d" height="%d"' % (size, size)) if size else ''
    return ('<svg xmlns="http://www.w3.org/2000/svg"%s viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="14" fill="%s"/>'
            '<path d="M17 41 32 14 47 41" fill="none" stroke="%s" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>'
            '<path d="M24.5 31.500h15" stroke="%s" stroke-width="4" stroke-linecap="round"/>'
            '<path d="M11 41h42" stroke="%s" stroke-width="2.500" stroke-linecap="round" opacity=".9"/>'
            '<path d="M19.500 46 32 55 44.500 46" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" opacity=".32"/></svg>') % (dim, bg, fg, fg, fg, fg)

CITIES = [
    {'name': 'Phoenix', 'slug': 'garage-floor-coatings-phoenix-az',
     'areas': ['Arcadia', 'Biltmore', 'North Central', 'Desert Ridge', 'Ahwatukee', 'Moon Valley', 'Paradise Valley Village'],
     'intro': ['Phoenix garages take more punishment than most. Summer slab temperatures climb well past the air temperature, tires come in hot off the freeway, and west-facing doors let afternoon sun reach several feet into the garage. A coating that is not ground into the concrete and sealed with a UV-stable topcoat will show it within a couple of summers.',
               'We coat garage floors across Phoenix, from older block homes in Arcadia and North Central to newer builds in Desert Ridge and Ahwatukee. Every floor is diamond-ground, repaired, moisture-tested and finished with a clear topcoat that holds its color in the sun.'],
     'notes': [('Older slabs', 'Many central Phoenix homes have decades-old concrete with oil stains, pitting or an old painted coating. Grinding removes all of it and gives the new coating clean concrete to bond to.'),
               ('Sun at the door line', 'The first few feet inside the garage door get direct sun. That strip is where plain epoxy yellows, which is why every floor gets a UV-stable topcoat.'),
               ('Heat and scheduling', 'Coatings cure faster in heat. In summer we start early so the material goes down in the right temperature window.')],
     'picks': [('flake', 'domino'), ('flake', 'outback'), ('metallic', 'iron-silver')]},
    {'name': 'Scottsdale', 'slug': 'garage-floor-coatings-scottsdale-az',
     'areas': ['Old Town', 'McCormick Ranch', 'Gainey Ranch', 'DC Ranch', 'Grayhawk', 'Troon', 'Scottsdale Ranch'],
     'intro': ['In Scottsdale the garage is often part of the house: a place for a collector car, a golf cart, a home gym or a workshop. The floor should look the part. Our Signature Flake and Designer Metallic systems turn bare, dusty concrete into a finished room that matches the rest of the home.',
               'We work throughout Scottsdale, from McCormick Ranch and Gainey Ranch up to DC Ranch, Grayhawk and Troon. You pick the finish with physical samples on your own floor, and you get a written price before we leave.'],
     'notes': [('Multi-bay and collector garages', 'Three- and four-bay garages and detached car barns are common here. Larger floors are priced per square foot, and we can keep one bay usable while another cures if you need it.'),
               ('HOA communities', 'Garage interiors rarely need HOA approval, but work hours and contractor parking are often regulated. Tell us your community and we plan around its rules.'),
               ('Golf cart and gym floors', 'Flake finishes hide tire marks and dust well, which makes them a practical choice for cart bays and garage gyms.')],
     'picks': [('metallic', 'silver-pearl'), ('flake', 'nightfall'), ('metallic', 'bronze')]},
    {'name': 'Mesa', 'slug': 'garage-floor-coatings-mesa-az',
     'areas': ['Las Sendas', 'Eastmark', 'Red Mountain Ranch', 'Dobson Ranch', 'Alta Mesa', 'Augusta Ranch'],
     'intro': ['Mesa has every kind of garage, from 1970s ranch homes near Dobson Ranch to new construction in Eastmark. Older slabs often arrive with cracks, oil stains and worn paint. New slabs arrive smooth but sealed with curing compounds that keep coatings from bonding. Both need the same first step: mechanical grinding.',
               'We coat garage floors across Mesa, including Las Sendas, Red Mountain Ranch, Alta Mesa and Eastmark. Each floor is ground, repaired, moisture-tested and coated with the finish you choose from our full range.'],
     'notes': [('New-build slabs', 'Builders often leave a curing compound on new concrete. It has to be ground off before any coating will hold, even on a floor that looks perfectly clean.'),
               ('Workshops and RV bays', 'Deep garages, RV bays and home workshops are common in east Mesa. Flake floors stand up well to rolling toolboxes, jacks and foot traffic.'),
               ('Crack repair', 'Hairline shrinkage cracks are normal in Valley slabs. We fill and level them before coating so they do not show through.')],
     'picks': [('flake', 'gravel'), ('flake', 'coyote'), ('flake', 'tidal-wave')]},
    {'name': 'Gilbert', 'slug': 'garage-floor-coatings-gilbert-az',
     'areas': ['Agritopia', 'Power Ranch', 'Val Vista Lakes', 'Seville', 'Morrison Ranch', 'The Islands'],
     'intro': ['Gilbert garages work hard. They hold bikes, strollers, sports gear, a second fridge and usually two cars. A coated floor makes all of that easier to live with: dust stops tracking into the house, spills wipe up, and the whole space is easier to keep organized.',
               'We serve all of Gilbert, including Agritopia, Power Ranch, Val Vista Lakes, Seville and Morrison Ranch. Most family garages choose a Signature Flake floor because it hides dirt, grips when wet and cleans with a mop.'],
     'notes': [('Family garages', 'Flake floors are the practical pick for busy households. The texture adds grip, and the multi-tone pattern hides the dust and tire marks a solid color would show.'),
               ('Newer concrete', 'Much of Gilbert was built in the last 25 years, so slabs are usually in good shape. Grinding still matters, because it is what gives the coating something to hold.'),
               ('Planning around your week', 'Most garages take one to two days plus cure time. We schedule so your cars are back inside as soon as the floor is ready.')],
     'picks': [('flake', 'shoreline'), ('flake', 'domino'), ('flake', 'creekbed')]},
    {'name': 'Chandler', 'slug': 'garage-floor-coatings-chandler-az',
     'areas': ['Ocotillo', 'Fulton Ranch', 'Sun Lakes', 'Downtown Chandler', 'Cooper Commons', 'Chandler Heights'],
     'intro': ['Chandler homeowners tend to treat the garage as finished space, and a coated floor is usually the upgrade that makes the biggest difference. It seals the concrete, stops dusting, brightens the room and makes the garage a place you do not mind walking through barefoot.',
               'We coat garage floors throughout Chandler, from Ocotillo and Fulton Ranch to Sun Lakes and the neighborhoods around downtown. Choose your finish in our floor designer, then see real samples at a free 20-minute consultation.'],
     'notes': [('Lake communities', 'In neighborhoods with irrigation and lakes nearby, slab moisture is worth checking. We test every floor before coating and quote a moisture primer only when the reading calls for it.'),
               ('Brighter garages', 'Lighter flake blends reflect more light, which makes a real difference in garages with one small window or none.'),
               ('Golf carts in Sun Lakes', 'Cart garages get tight turns and frequent traffic in the same spot. A full flake floor with a clear topcoat handles that wear well.')],
     'picks': [('flake', 'wombat'), ('flake', 'shoreline'), ('metallic', 'flash-silver')]},
    {'name': 'Glendale', 'slug': 'garage-floor-coatings-glendale-az',
     'areas': ['Arrowhead Ranch', 'Arrowhead Lakes', 'Historic Downtown Glendale', 'Thunderbird Paseo', 'Stetson Hills'],
     'intro': ['From Arrowhead Ranch to the older neighborhoods near downtown, Glendale garages see the same West Valley conditions: intense sun, hot concrete and fine dust that works its way into everything. An uncoated slab sheds concrete dust for its whole life. A coated one does not.',
               'We serve Glendale and the surrounding West Valley with flake, metallic and solid-color floor systems. Every job starts with diamond grinding and a moisture test and ends with a walkthrough where you sign off on the floor.'],
     'notes': [('Dust control', 'Bare concrete slowly breaks down at the surface and creates dust. Coating seals the slab, which keeps the garage and the house cleaner.'),
               ('Worn or painted floors', 'If an earlier owner painted the floor or used a store kit, it is probably peeling under the tires. We grind it off completely before applying anything new.'),
               ('Garage workshops', 'For hobby and mechanical work, a flake floor with a full topcoat resists the oil, brake cleaner and dropped tools that ruin paint.')],
     'picks': [('flake', 'gravel'), ('flake', 'outback'), ('solid', 'medium-gray')]},
    {'name': 'Peoria', 'slug': 'garage-floor-coatings-peoria-az',
     'areas': ['Vistancia', 'Westwing Mountain', 'Fletcher Heights', 'Trilogy at Vistancia', 'Camino a Lago', 'Old Town Peoria'],
     'intro': ['Peoria has grown fast, and many of its garages are attached to newer homes in communities such as Vistancia, Westwing and Fletcher Heights. New concrete is the best time to coat a floor: there are no stains to fight, and the coating protects the slab from day one.',
               'We coat garage floors across Peoria and the northwest Valley. Whether the home is brand new or twenty years old, the process is the same: grind, repair, test for moisture, coat, and walk the finished floor with you.'],
     'notes': [('Coating a new home', 'Coating before you move in, or soon after, means an empty garage and a clean slab. Builder curing compounds still have to be ground off first.'),
               ('Active-adult communities', 'In communities such as Trilogy, garages often double as golf cart storage and hobby space. Flake finishes add grip and hide wear.'),
               ('Lake Pleasant toys', 'Boats, trailers and side-by-sides bring water, sand and fuel into the garage. A sealed, coated floor rinses clean.')],
     'picks': [('flake', 'coyote'), ('flake', 'nightfall'), ('metallic', 'sapphire-blue')]},
]
OTHER_AREAS = ['Paradise Valley', 'Tempe', 'Surprise', 'Goodyear', 'Queen Creek', 'Cave Creek', 'Fountain Hills', 'Avondale', 'Litchfield Park', 'Sun City', 'Anthem', 'Buckeye']

NAV = [('Garage Floors', 'garage-floor-coatings/'), ('Metallic Floors', 'metallic-epoxy-floors/'), ('Floor Designer', '#designer'),
       ('Service Areas', 'service-areas/'), ('Guides', 'guides/'), ('Warranty', 'warranty/')]

PAGES = []   # (path, lastmod priority) for the sitemap

# --------------------------------------------------------------------------
# Page shell
# --------------------------------------------------------------------------
class Page:
    def __init__(self, path, title, desc, depth=None, designer=False, booking=True, og_type='website', robots='index, follow, max-image-preview:large'):
        self.path = path
        self.depth = path.count('/') if depth is None else depth
        self.r = '../' * self.depth
        self.a = self.r + 'assets/'
        self.title, self.desc, self.og_type, self.robots = title, desc, og_type, robots
        self.designer, self.booking = designer, booking
        self.ld = []
        self.url = SITE['url'] + '/' + path

    def link(self, target):
        if target.startswith('#'):
            return target if (self.path == '' or (target == '#book' and self.booking) or (target == '#designer' and self.designer)) else (self.r or './') + target
        return (self.r + target) if (self.r + target) else './'

    def crumbs(self, trail):
        items = [('Home', '')] + trail
        self.ld.append({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE['url'] + '/' + p} for i, (n, p) in enumerate(items)]})
        out = '<nav aria-label="Breadcrumb"><ol class="crumbs">'
        for n, p in items[:-1]:
            out += '<li><a href="%s">%s</a></li>' % (self.link(p), E(n))
        return out + '<li aria-current="page">%s</li></ol></nav>' % E(items[-1][0])

    def render(self, body, current=''):
        S = SITE
        if 'noindex' not in self.robots:
            self.ld.insert(0, business_ld())
        og_img = S['url'] + '/assets/img/og-image.png'
        head = ['<!doctype html>', '<html lang="en">', '<head>', '<meta charset="utf-8">', '<meta name="viewport" content="width=device-width, initial-scale=1">',
                '<title>%s</title>' % E(self.title), '<meta name="description" content="%s">' % E(self.desc), '<link rel="canonical" href="%s">' % self.url,
                '<meta name="robots" content="%s">' % self.robots,
                '<meta property="og:type" content="%s">' % self.og_type, '<meta property="og:site_name" content="%s">' % E(S['name']),
                '<meta property="og:title" content="%s">' % E(self.title), '<meta property="og:description" content="%s">' % E(self.desc),
                '<meta property="og:url" content="%s">' % self.url, '<meta property="og:image" content="%s">' % og_img,
                '<meta property="og:image:width" content="1200">', '<meta property="og:image:height" content="630">', '<meta property="og:locale" content="en_US">',
                '<meta name="twitter:card" content="summary_large_image">', '<meta name="twitter:title" content="%s">' % E(self.title),
                '<meta name="twitter:description" content="%s">' % E(self.desc), '<meta name="twitter:image" content="%s">' % og_img,
                '<meta name="theme-color" content="#0E1620">', '<meta name="format-detection" content="telephone=no">',
                '<link rel="icon" href="%simg/favicon.svg" type="image/svg+xml">' % self.a, '<link rel="icon" href="%simg/favicon-32.png" sizes="32x32" type="image/png">' % self.a,
                '<link rel="apple-touch-icon" href="%simg/apple-touch-icon.png">' % self.a, '<link rel="manifest" href="%ssite.webmanifest">' % self.r,
                '<link rel="preload" href="%sfonts/manrope.woff2" as="font" type="font/woff2" crossorigin>' % self.a,
                '<link rel="preload" href="%sfonts/inter.woff2" as="font" type="font/woff2" crossorigin>' % self.a,
                '<link rel="stylesheet" href="%ssite.css">' % self.a,
                '<link rel="preconnect" href="https://cdn.shopify.com" crossorigin>']
        for block in self.ld:
            head.append('<script type="application/ld+json">%s</script>' % json.dumps(block, ensure_ascii=False).replace('</', '<\\/'))
        ids = [x for x in (S['ga4'], S['google_ads']) if x]
        if ids:
            head.append('<script async src="https://www.googletagmanager.com/gtag/js?id=%s"></script>' % ids[0])
            head.append('<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag("js",new Date());%s</script>' % ''.join('gtag("config","%s");' % i for i in ids))
        if S['meta_pixel']:
            head.append("<script>!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init','%s');fbq('track','PageView');</script>" % S['meta_pixel'])
        head.append('</head>')

        nav = ''
        for label, target in NAV:
            cur = ' aria-current="page"' if target == current else ''
            cls = {'Guides': ' class="nv-m"', 'Service Areas': ' class="nv-w"'}.get(label, '') if S['phone'] else ''
            nav += '<a href="%s"%s%s>%s</a>' % (self.link(target), cls, cur, label)
        if S['phone']:
            nav += '<a class="tel" href="tel:%s">%s</a>' % (S['phone'], S['phone_display'])
        nav += '<a class="btn btn-brass" href="%s">Book consultation</a>' % self.link('#book')
        header = ('<body>\n<a class="skip" href="#main">Skip to content</a>\n<header class="top"><div class="wrap">'
                  '<a class="brand" href="%s" aria-label="Arizona Epoxy Flooring home">%s<span><small>ARIZONA</small><b>Epoxy Flooring</b></span></a>'
                  '<button class="navbtn" id="nav-toggle" aria-expanded="false" aria-controls="site-nav" aria-label="Open menu">%s</button>'
                  '<nav class="nav" id="site-nav" aria-label="Main">%s</nav></div></header>\n') % (self.link(''), mark(), icon('menu'), nav)

        contact = ''
        if S['phone']:
            contact += '<li><a href="tel:%s">%s</a></li><li><a href="sms:%s">Text us</a></li>' % (S['phone'], S['phone_display'], S['phone'])
        if S['email']:
            contact += '<li><a href="mailto:%s">%s</a></li>' % (S['email'], S['email'])
        contact += '<li><span style="display:inline-block;padding:7px 0">%s</span></li>' % E(S['hours'])
        socials = ''.join('<li><a href="%s" rel="noopener" target="_blank">%s</a></li>' % (S[k], n) for k, n in (('google_profile', 'Google reviews'), ('facebook', 'Facebook'), ('instagram', 'Instagram')) if S[k])
        legal = '© <span data-year>%s</span> %s' % (TODAY[:4], E(S['name']))
        if S['legal_name']:
            legal += ' · ' + E(S['legal_name'])
        lic = ('<span>Arizona ROC #%s%s</span>' % (E(S['license']), ' · Licensed and insured' if S['insured'] else ' · Licensed')) if S['license'] else ''
        footer = ('<footer><div class="wrap foot">'
                  '<div><a class="brand" href="%s" aria-label="Arizona Epoxy Flooring home">%s<span><small>ARIZONA</small><b>Epoxy Flooring</b></span></a>'
                  '<p style="margin-top:16px;max-width:34ch">Premium garage floor coatings for Phoenix Valley homes. Flake, metallic and solid-color systems, installed by appointment.</p></div>'
                  '<div><p class="fh">Floors</p><ul><li><a href="%s">Garage floor coatings</a></li><li><a href="%s">Metallic epoxy floors</a></li><li><a href="%s">Floor designer</a></li><li><a href="%s">Warranty</a></li><li><a href="%s">Floor care</a></li></ul></div>'
                  '<div><p class="fh">Service areas</p><ul>%s<li><a href="%s">All service areas</a></li></ul></div>'
                  '<div><p class="fh">Contact</p><ul>%s<li><a href="%s">Book a consultation</a></li>%s<li><a href="%s">Guides</a></li><li><a href="%s">Privacy</a></li></ul></div>'
                  '</div><div class="wrap legal"><span>%s</span>%s</div></footer>\n') % (
            self.link(''), mark(), self.link('garage-floor-coatings/'), self.link('metallic-epoxy-floors/'), self.link('#designer'), self.link('warranty/'), self.link('floor-care/'),
            ''.join('<li><a href="%s">%s</a></li>' % (self.link(c['slug'] + '/'), c['name']) for c in CITIES), self.link('service-areas/'),
            contact, self.link('#book'), socials, self.link('guides/'), self.link('privacy/'), legal, lic)
        mbar = '<div class="mbar" id="mbar" role="region" aria-label="Quick actions"><a class="btn btn-brass" href="%s">Book free consultation</a>%s</div>\n' % (
            self.link('#book'), ('<a class="btn btn-ghost" href="tel:%s">Call</a>' % S['phone']) if S['phone'] else '')
        cfg = {'formKey': S['form_key'], 'formUrl': S.get('form_url', ''), 'email': S['email'], 'phone': S['phone'], 'phoneDisplay': S['phone_display'],
               'license': S['license'], 'insured': S['insured'], 'root': self.r}
        scripts = '<script>window.AEF=%s;</script>\n<script src="%scatalog.js" defer></script>\n<script src="%ssite.js" defer></script>\n' % (json.dumps(cfg), self.a, self.a)
        doc = '\n'.join(head) + '\n' + header + '<main id="main">\n' + body + '\n</main>\n' + footer + mbar + scripts + '</body>\n</html>\n'
        write(self.path + ('index.html' if (self.path == '' or self.path.endswith('/')) else ''), doc)
        if 'noindex' not in self.robots:
            PAGES.append(self.path)

# --------------------------------------------------------------------------
# Shared sections
# --------------------------------------------------------------------------
CAR = ('<svg class="car" %s viewBox="0 0 400 230" aria-hidden="true"><ellipse cx="200" cy="214" rx="190" ry="14" fill="rgba(0,0,0,.4)"/>'
       '<rect x="38" y="150" width="46" height="62" rx="8" fill="#15181C"/><rect x="316" y="150" width="46" height="62" rx="8" fill="#15181C"/>'
       '<path d="M100 22Q200 6 300 22L326 92 74 92Z" fill="#232A33"/><path d="M116 32Q200 20 284 32L302 84 98 84Z" fill="#8FB2C9"/>'
       '<path d="M116 32Q200 20 284 32L290 50 110 50Z" fill="#B9D2E2" opacity=".7"/><rect x="30" y="88" width="340" height="96" rx="22" fill="#2E3742"/>'
       '<rect x="30" y="150" width="340" height="40" rx="12" fill="#1F262E"/><rect x="46" y="104" width="74" height="22" rx="8" fill="#C4362F"/>'
       '<rect x="280" y="104" width="74" height="22" rx="8" fill="#C4362F"/><rect x="160" y="140" width="80" height="26" rx="3" fill="#E9E7E1"/>'
       '<rect x="150" y="100" width="100" height="6" rx="3" fill="#56616E"/></svg>')

def room(rid, label, car_hidden=True, tag=True):
    return ('<div class="room" id="%s" role="img" aria-label="%s"><div class="wall-back"></div><div class="r-win"></div><div class="r-upper"></div><div class="r-bench"></div>'
            '<div class="r-cab"></div><div class="r-tall"></div><div class="r-base"></div>'
            '<div class="floorwrap"><div class="floor"><div class="fl fl-a"></div><div class="fl fl-b" style="opacity:0"></div><div class="fl fl-acc"></div><div class="fl fl-gloss"></div><div class="fl fl-sheen"></div></div></div>'
            '<div class="wall-l"></div><div class="wall-r"></div><div class="r-ceil"></div><div class="r-light"></div>%s%s</div>') % (
        rid, E(label), CAR % ('hidden' if car_hidden else ''), '<div class="room-tag" aria-live="polite"></div>' if tag else '')

def designer(p, system='flake', color='', heading='Design your floor', intro=None, h='h2'):
    intro = intro or 'Pick a floor type and a color and watch the garage change. Mix in an accent flake, switch the walls, park a car on it. Your design and price range carry into your booking, so we bring the right samples.'
    return ('<section id="designer" class="sec" data-designer data-system="%s" data-color="%s"><div class="wrap">'
            '<div class="head"><div class="eyebrow">Floor designer</div><%s>%s</%s><p class="lead">%s</p></div>'
            '<div class="viz"><div class="viz-room">%s</div>'
            '<div class="viz-side"><div class="stack" style="gap:10px"><div class="ctl-label">1. Floor type</div><div class="tabs" id="dz-tabs"></div></div>'
            '<div class="stack" style="gap:10px"><div class="ctl-label">2. Color <span id="dz-count"></span></div><div class="swatches" id="dz-swatches"></div></div></div>'
            '<div class="viz-ctl"><div class="ctl" id="dz-accent-row"><span class="ctl-label">Accent flake</span><span id="dz-accent" class="ctl"></span></div>'
            '<div class="ctl"><span class="ctl-label">Walls</span><span id="dz-walls" class="ctl"></span><span class="ctl-label" style="margin-left:8px">Scene</span>'
            '<button type="button" class="mini" id="dz-car" aria-pressed="false">Park a car</button><button type="button" class="mini" id="dz-random">Surprise me</button></div></div>'
            '<div class="viz-quote quote" aria-live="polite"><div class="q-info"><div class="eyebrow" style="font-size:12px;letter-spacing:.14em" id="dz-sys"></div><div class="name" id="dz-name"></div>'
            '<p class="small" id="dz-blurb" style="margin-top:10px"></p>'
            '<p class="small" style="margin-top:10px">This preview is an illustration. Swatch photos show the actual material, though screens vary. We bring physical samples to your consultation.</p></div>'
            '<div class="q-price"><div class="ctl"><span class="ctl-label">3. Garage size</span><span id="dz-sizes" class="ctl"></span></div>'
            '<div><div class="price" id="dz-price"></div><div class="small" id="dz-sqft"></div></div>'
            '<p class="small">Estimate only. Your exact written price follows a free on-site measure.</p>'
            '<a class="btn btn-brass" href="%s">Book with this design</a>'
            '<button type="button" class="mini" id="dz-share">Copy a link to this design</button><div class="toast" id="dz-toast" role="status"></div></div></div>'
            '</div></div></section>') % (system, color, h, E(heading), h, E(intro), room('dz-room', 'Garage preview showing the selected floor'), p.link('#book'))

def booking(p, heading='Book your free design consultation', h='h2'):
    S = SITE
    left = ('<div class="stack bk-left" style="gap:18px"><div class="eyebrow">Free consultation</div><%s style="font-size:clamp(30px,4.200vw,48px);line-height:1.06">%s</%s>'
            '<p class="lead">About 20 minutes at your home. We measure, test the concrete for moisture, lay samples on your floor and leave you with a written quote. No obligation.</p>'
            '<div class="pick" id="bk-design-wrap"><div class="ctl-label" style="color:var(--soft)">Your design</div><div style="font-size:18px;font-weight:600" id="bk-design">Not chosen yet</div>'
            '<div class="small" id="bk-est"></div><a class="textlink" href="%s">%s Open the floor designer</a></div>'
            '<ul class="ticks" style="flex-direction:column;gap:10px"><li>%s Consultations %s</li><li>%s We confirm your time by text</li><li>%s Written quote before we leave</li></ul>%s</div>') % (
        h, E(heading), h, p.link('#designer'), icon('swatch'), icon('check'), E(S['hours']),
        icon('check'), icon('check'),
        ('<p style="color:var(--soft)">Prefer to talk? Call <a href="tel:%s" style="color:var(--brass);font-weight:600">%s</a> or <a href="sms:%s" style="color:var(--brass);font-weight:600">send us a text</a>.</p>' % (S['phone'], S['phone_display'], S['phone'])) if S['phone'] else '')
    if S['google_booking_url']:
        right = '<div class="bookbox"><iframe class="gcal" title="Book a consultation" loading="lazy" src="%s"></iframe></div>' % E(S['google_booking_url'] + ('&' if '?' in S['google_booking_url'] else '?') + 'gv=true')
    else:
        right = ('<div class="bookbox"><form id="book-form" novalidate>'
                 '<fieldset class="fs"><legend>1. Preferred day</legend><div class="slots" id="bk-days"></div></fieldset>'
                 '<fieldset class="fs"><legend>2. Preferred time</legend><div class="slots wide" id="bk-times"></div></fieldset>'
                 '<fieldset class="fs"><legend>3. Your details</legend><div class="fields">'
                 '<div class="field"><label for="bk-name">Name</label><input id="bk-name" name="name" type="text" autocomplete="name" required></div>'
                 '<div class="field"><label for="bk-phone">Mobile phone</label><input id="bk-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required></div>'
                 '<div class="field full"><label for="bk-address">Property address or ZIP code</label><input id="bk-address" name="address" type="text" autocomplete="street-address" required></div>'
                 '<div class="field full"><label for="bk-email">Email <span>(optional)</span></label><input id="bk-email" name="email" type="email" autocomplete="email"></div>'
                 '<div class="field full"><label for="bk-notes">Anything we should know? <span>(optional)</span></label><textarea id="bk-notes" name="notes" rows="2"></textarea></div>'
                 '<div class="hp" aria-hidden="true"><label for="bk-company">Company</label><input id="bk-company" name="company" type="text" tabindex="-1" autocomplete="off"></div>'
                 '</div></fieldset>'
                 '<div class="formnote" id="bk-note" role="alert" hidden></div>'
                 '<button class="btn btn-brass" type="submit" id="bk-submit">Request my consultation</button>'
                 '<p class="small">Free, with no obligation. By sending this request you agree that we may call or text you about your consultation. Message and data rates may apply. See our <a href="%s">privacy policy</a>.</p>'
                 '</form>'
                 '<div class="done" id="bk-done" role="status" tabindex="-1" hidden>'
                 '<svg aria-hidden="true" width="52" height="52" viewBox="0 0 48 48" fill="none"><circle cx="24" cy="24" r="22" stroke="#7A5A1E" stroke-width="2"/><path d="M15 24.500 21.500 31 33.500 18" stroke="#7A5A1E" stroke-width="2.500" stroke-linecap="round" stroke-linejoin="round"/></svg>'
                 '<h3>Request received. Thank you, <span id="bk-done-name"></span>.</h3>'
                 '<dl><dt>Preferred time</dt><dd id="bk-done-when"></dd><dt>Your design</dt><dd id="bk-done-design"></dd></dl>'
                 '<p style="color:var(--muted)">We will text you shortly to confirm the exact time. Your consultation is not locked in until you hear from us.</p>'
                 '<button type="button" class="btn btn-line btn-sm" id="bk-again" style="align-self:flex-start">Send another request</button></div></div>') % p.link('privacy/')
    return '<section id="book" class="dark tex sec"><div class="wrap split bk">%s%s</div></section>' % (left, right)

def faq(p, items, heading='Common questions', h='h2'):
    p.ld.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]})
    rows = ''.join('<details%s><summary>%s</summary><p>%s</p></details>' % (' open' if i == 0 else '', E(q), E(a)) for i, (q, a) in enumerate(items))
    return '<section class="sec"><div class="wrap narrow"><div class="head"><%s>%s</%s></div><div class="faq">%s</div></div></section>' % (h, E(heading), h, rows)

INCLUDED = [('grind', 'Diamond grinding', 'The whole slab is ground mechanically, with dust-collecting vacuums. Never acid-etched.'),
            ('wrench', 'Crack and pit repair', 'Cracks, pits and spalls are filled and leveled before any coating goes down.'),
            ('drop', 'Moisture test', 'We test the concrete first. If the reading shows a risk, you hear about it before we coat.'),
            ('layers', 'Full system build', 'Base coat, your chosen finish and a clear topcoat, applied in separate layers.'),
            ('sun', 'UV-stable topcoat', 'A clear polyaspartic topcoat that will not yellow where sunlight reaches the floor.'),
            ('shield', 'Walkthrough and warranty', 'We walk the finished floor with you, then put the warranty in writing.')]

def included(heading='Every floor includes', lead='The finish is the part you see. These six steps are the reason it stays down.'):
    cells = ''.join('<div class="feature"><div class="icon">%s</div><div><h3>%s</h3><p>%s</p></div></div>' % (icon(i), t, d) for i, t, d in INCLUDED)
    return '<section class="band sec"><div class="wrap"><div class="head"><div class="eyebrow">What is included</div><h2>%s</h2><p class="lead">%s</p></div><div class="grid g3" style="gap:32px 36px">%s</div></div></section>' % (heading, lead, cells)

PROCESS = [('Design consultation', 'We measure, test the concrete for moisture, lay sample boards on your floor and give you a written price.'),
           ('Grind and repair', 'Diamond grinding with dust-collecting vacuums opens the slab. Cracks and pits are filled and leveled.'),
           ('Coat and finish', 'Base coat, your chosen finish, then a clear UV-stable topcoat for depth and protection.'),
           ('Walkthrough', 'We walk the finished floor with you and make sure you are satisfied before we call it done. Walk on it the next day; park on it after two to three days.')]

def process():
    return ('<section id="process" class="dark sec"><div class="wrap"><div class="head"><div class="eyebrow">How it works</div><h2>From bare concrete to finished floor</h2></div><div class="steps">%s</div></div></section>'
            % ''.join('<div class="step"><h3>%s</h3><p>%s</p></div>' % (t, d) for t, d in PROCESS))

def price_table(rows=None):
    names = {'flake': 'Signature Flake', 'custom': 'Custom Blend', 'metallic': 'Designer Metallic', 'solid': 'Solid Color'}
    out = '<div class="tablewrap" tabindex="0" role="region" aria-label="Price table"><table><thead><tr><th scope="col">Floor system</th><th scope="col">Starts at</th><th scope="col">Typical 2-car garage (400 sq ft)</th></tr></thead><tbody>'
    for k in rows or ['solid', 'flake', 'custom', 'metallic']:
        lo, hi = PRICES[k]
        out += '<tr><td><b>%s</b></td><td>$%d per sq ft</td><td>$%s – $%s</td></tr>' % (names[k], lo, format(lo * 400, ','), format(hi * 400, ','))
    return out + '</tbody></table></div><p class="small" style="margin-top:12px">Ranges are estimates. Repairs, moisture primer and unusual layouts are quoted separately. Your written quote is the price.</p>'

def area_chips(p, dark=False):
    out = '<ul class="areas">'
    for c in CITIES:
        out += '<li><a href="%s">%s</a></li>' % (p.link(c['slug'] + '/'), c['name'])
    for n in OTHER_AREAS:
        out += '<li><span>%s</span></li>' % n
    return out + '</ul>'

def swatch_strip(picks):
    return '<div class="chips">%s</div>' % ''.join('<i data-swatch="%s.%s"></i>' % (s, c) for s, c in picks)

def cta(p, heading, text):
    return ('<section class="band sec-tight"><div class="wrap cta"><div class="stack" style="gap:10px"><h2 style="font-size:clamp(26px,3.200vw,36px)">%s</h2><p class="lead">%s</p></div>'
            '<div class="row" style="gap:12px"><a class="btn btn-ink" href="%s">Book free consultation</a><a class="btn btn-line" href="%s">Design your floor</a></div></div></section>') % (heading, text, p.link('#book'), p.link('#designer'))

def business_ld():
    S = SITE
    d = {'@context': 'https://schema.org', '@type': 'HomeAndConstructionBusiness', '@id': S['url'] + '/#business', 'name': S['name'], 'url': S['url'] + '/',
         'image': S['url'] + '/assets/img/og-image.png', 'logo': S['url'] + '/assets/img/logo-512.png',
         'description': 'Premium epoxy and polyaspartic garage floor coatings for Phoenix Valley homes: flake, metallic and solid-color systems.',
         'priceRange': '$$$', 'address': {'@type': 'PostalAddress', 'addressLocality': 'Phoenix', 'addressRegion': 'AZ', 'addressCountry': 'US'},
         'areaServed': [{'@type': 'City', 'name': c['name'] + ', Arizona'} for c in CITIES] + [{'@type': 'City', 'name': n + ', Arizona'} for n in OTHER_AREAS],
         'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'], 'opens': '08:00', 'closes': '18:00'}],
         'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Floor coating systems', 'itemListElement': [
             {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': s['label'] + ' floor coating'},
              'priceSpecification': {'@type': 'UnitPriceSpecification', 'price': s['lo'], 'priceCurrency': 'USD', 'unitText': 'square foot'}} for s in SYSTEMS]}}
    if S['phone']: d['telephone'] = S['phone']
    if S['email']: d['email'] = S['email']
    same = [S[k] for k in ('google_profile', 'facebook', 'instagram') if S[k]]
    if same: d['sameAs'] = same
    return d

exec(open(os.path.join(HERE, 'pages.py'), encoding='utf-8').read())
