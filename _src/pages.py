# Page content. Executed inside build.py's namespace.
S = SITE
YEAR = TODAY[:4]

def hero_sub(p, crumbs, eyebrow, h1, lead, primary=('Book free consultation', '#book'), secondary=('Design your floor', '#designer')):
    return ('<section class="dark tex subhero"><div class="wrap">%s<div class="eyebrow">%s</div><h1>%s</h1><p class="lead">%s</p>'
            '<div class="row" style="gap:12px;margin-top:6px"><a class="btn btn-brass" href="%s">%s</a>%s</div></div></section>') % (
        crumbs, eyebrow, h1, lead, p.link(primary[1]), primary[0],
        ('<a class="btn btn-ghost" href="%s">%s</a>' % (p.link(secondary[1]), secondary[0])) if secondary else '')

def section(inner, cls='sec', wrap='wrap'):
    return '<section class="%s"><div class="%s">%s</div></section>' % (cls, wrap, inner)

def head_block(eyebrow, h, text, lead=None):
    return '<div class="head">%s<%s>%s</%s>%s</div>' % (('<div class="eyebrow">%s</div>' % eyebrow) if eyebrow else '', h, text, h, ('<p class="lead">%s</p>' % lead) if lead else '')

# ---------------------------------------------------------------- home
def build_home():
    p = Page('', 'Garage Floor Coatings Phoenix AZ | Arizona Epoxy Flooring',
             'Premium epoxy and polyaspartic garage floor coatings for Phoenix Valley homes. %d finishes, free 20-minute design consultation, written quote and up to a 5-year warranty.' % N_FINISHES,
             designer=True)
    p.ld.append({'@context': 'https://schema.org', '@type': 'WebSite', 'name': S['name'], 'url': S['url'] + '/'})
    ticks = ''.join('<li>%s %s</li>' % (icon('check'), t) for t in ('Free in-home consultation', 'Written quote on the spot', 'Up to 5-year warranty'))
    hero = ('<section class="dark tex hero"><div class="wrap"><div class="hero-copy"><div class="eyebrow">Garage floor coatings · Phoenix Valley</div>'
            '<h1>Showroom‑grade garage floors, built for Arizona heat.</h1>'
            '<p class="lead">Premium epoxy and polyaspartic floor coatings for Phoenix-area homes. Choose from %d finishes, see yours in the floor designer, and get an exact written price at a free 20-minute consultation.</p>'
            '<div class="row" style="gap:12px"><a class="btn btn-brass" href="#book">Book free consultation</a><a class="btn btn-ghost" href="#designer">Design your floor</a></div>'
            '<ul class="ticks">%s</ul></div>'
            '<div class="showcase">%s<div class="showcase-bar"><b id="hero-name">Signature Flake · Domino</b><span class="dots" id="hero-dots" aria-hidden="true"></span></div></div>'
            '</div></section>') % (N_FINISHES, ticks, room('hero-room', 'A garage shown with a rotating selection of our floor finishes', car_hidden=False, tag=False))

    trust_items = [('swatch', '%d finishes in four systems' % N_FINISHES), ('grind', 'Diamond-ground prep, never acid-etched'), ('sun', 'UV-stable clear topcoat'), ('shield', 'Up to 5-year written warranty')]
    if S['license']:
        trust_items[1] = ('shield', 'Licensed Arizona contractor · ROC #%s' % E(S['license']))
        trust_items[3] = ('doc', 'Up to 5-year written warranty' + (' · Insured' if S['insured'] else ''))
    trust = '<section class="band"><div class="wrap trust">%s</div></section>' % ''.join('<div>%s<span>%s</span></div>' % (icon(i), t) for i, t in trust_items)

    cards = [('flake', 'Most requested', 'Signature Flake', 'Full vinyl-flake broadcast under a clear polyaspartic topcoat. Hides dust, grips when wet, wipes clean.', [('flake', 'domino'), ('flake', 'outback'), ('flake', 'nightfall')], 'garage-floor-coatings/'),
             ('metallic', 'Statement floors', 'Designer Metallic', 'Hand-worked metallic pigments create a one-of-a-kind, glass-like floor for showpiece garages, studios and living spaces.', [('metallic', 'sapphire-blue'), ('metallic', 'bronze'), ('metallic', 'silver-pearl')], 'metallic-epoxy-floors/'),
             ('custom', 'Made to order', 'Custom Blend', 'Start from any flake blend and add accent colors to match your cars, your team or your home. Mixed for your floor only.', [('custom', 'true-blue'), ('custom', 'cherry-bomb-red'), ('custom', 'granite')], '#designer'),
             ('solid', 'Clean and classic', 'Solid Color', 'A seamless single-color floor for workshops, storage rooms and utility spaces.', [('solid', 'medium-gray'), ('solid', 'tan'), ('solid', 'royal-blue')], '#designer')]
    systems = ''
    for sid, tag, title, text, picks, target in cards:
        systems += ('<a class="card" href="%s">%s<div class="tag">%s</div><h3>%s</h3><p>%s</p><div class="from"><span>From <b>$%d</b> per sq ft</span><span class="textlink" style="min-height:0">Explore %s</span></div></a>'
                    % (p.link(target), swatch_strip(picks), tag, title, text, PRICES[sid][0], icon('arrow')))
    systems = ('<section id="services" class="sec" style="padding-bottom:0"><div class="wrap">%s<div class="grid g4">%s</div></div></section>'
               % (head_block('Our floor systems', 'h2', 'Four systems. One standard of finish.', 'Every floor starts with diamond grinding and ends under a clear, UV-stable topcoat. The system you choose decides the look.'), systems))

    why = [('Surface preparation', 'Store-bought kits rely on acid etching. We grind the slab so the coating bonds into the concrete, which is what prevents hot-tire peeling.'),
           ('UV stability', 'Plain epoxy can yellow where sun reaches it. A polyaspartic topcoat keeps color true at the garage door line.'),
           ('Moisture testing', 'We test before we coat. If moisture is a risk, you hear about it and get the right primer quoted up front.'),
           ('Your sign-off', 'The job is not finished until you have walked the floor and you are satisfied with it.')]
    why_html = ('<section class="sec"><div class="wrap split"><div class="stack"><div class="eyebrow">Why it costs more to do it right</div><h2>What separates a floor that lasts from one that peels</h2>'
                '<p class="lead">Arizona is hard on garage floors. These four things decide whether yours still looks good in five years.</p>'
                '<a class="textlink" href="%s">Read: epoxy vs. polyaspartic in Arizona %s</a></div><div>%s</div></div></section>') % (
        p.link('guides/epoxy-vs-polyaspartic-arizona/'), icon('arrow'), ''.join('<div class="item"><h3>%s</h3><p>%s</p></div>' % (t, d) for t, d in why))

    extra = ''
    if S['gallery']:
        extra += section(head_block('Recent work', 'h2', 'Floors we have finished') + '<div class="grid g3">%s</div>' % ''.join(
            '<figure style="margin:0"><img src="%s" alt="%s" loading="lazy" style="width:100%%;aspect-ratio:4/3;object-fit:cover;border-radius:10px;display:block"><figcaption class="small" style="margin-top:8px">%s</figcaption></figure>' % (E(p.r + g['src']), E(g['alt']), E(g.get('caption', ''))) for g in S['gallery']), 'band sec')
    if S['reviews']:
        extra += section(head_block('Reviews', 'h2', 'What homeowners say') + '<div class="grid g3">%s</div>' % ''.join(
            '<div class="card"><p style="color:var(--ink);font-size:17px">“%s”</p><div class="from"><span>%s · %s</span></div></div>' % (E(r['text']), E(r['name']), E(r['place'])) for r in S['reviews']))

    guide = ('<section id="ask" class="sec"><div class="wrap split"><div class="stack"><div class="eyebrow">Instant answers</div><h2>Questions? Ask the Floor Guide.</h2>'
             '<p class="lead">Type a question or tap one below. The Floor Guide is an automated helper that answers common questions about pricing, finishes, timing and care right away. For anything about your specific floor, it points you to a consultation.</p>'
             '<div class="row" id="guide-chips" style="gap:8px"></div></div>'
             '<div class="guide"><div class="guide-head">%s<div><div style="font-weight:600;font-size:16px">Floor Guide</div><div class="small">Automated instant answers</div></div></div>'
             '<div class="log" id="guide-log" role="log" aria-live="polite" aria-label="Floor Guide conversation" tabindex="0"></div>'
             '<form class="guide-in" id="guide-form"><label class="sr" for="guide-input">Type your question</label><input id="guide-input" type="text" placeholder="Type your question" autocomplete="off" maxlength="300">'
             '<button class="btn btn-ink btn-sm" type="submit">Ask</button></form></div></div></section>') % mark(bg='#0E1620')

    areas = ('<section id="areas" class="band sec-tight"><div class="wrap"><div class="head" style="margin-bottom:24px"><div class="eyebrow">Service areas</div><h2>Serving the whole Phoenix Valley</h2>'
             '<p class="lead">Based in Phoenix and working across Maricopa County. Choose your city for local details.</p></div>%s</div></section>') % area_chips(p)

    faqs = [('How much does a garage floor coating cost?', 'Solid color floors start at $4 per square foot, Signature Flake at $6, Custom Blend at $7 and Designer Metallic at $9. A typical two-car garage in Signature Flake runs $2,400 to $3,200. The exact price depends on the size and condition of your concrete, and you get it in writing at your free consultation.'),
            ('How long does installation take?', 'Most garage floors take one to two days. The first visit covers grinding, repairs, the base coat and the flake. The clear topcoat follows once the base has set. Metallic floors and slabs that need more repair can take longer.'),
            ('When can I walk and park on the floor?', 'Plan on walking on the floor the next day and parking on it after two to three days. Cure time varies with the system and the weather, so we give you exact times at the walkthrough.'),
            ('Will the coating peel under hot tires?', 'Hot-tire peeling is almost always a preparation problem. We diamond-grind the slab so the coating bonds into the concrete instead of sitting on top of it. Our residential garage flake warranty covers hot-tire pickup for 5 years.'),
            ('Is the floor slippery when wet?', 'Flake floors have natural texture that helps with grip. For smoother finishes, or areas that get wet often, we can add a traction additive to the topcoat.'),
            ('Can you coat a floor that has cracks, stains or old paint?', 'Yes. Cracks and pits are filled and leveled, and old paint or a failed coating is removed when we grind the slab. We look at the concrete during your consultation and include any repairs in your written quote.'),
            ('Do I need to empty the garage?', 'Yes, the floor needs to be clear before we arrive. If you need help with large items, tell us when you book and we will plan around it.'),
            ('What does the warranty cover?', 'Residential garage flake floors carry a 5-year written warranty against peeling, delamination and hot-tire pickup. Solid color floors carry 3 years, and metallic and outdoor floors carry 2. The warranty can be transferred once to the next homeowner, and you receive the full terms in writing with your quote.'),
            ('Can I get a color that is not shown?', 'Yes. The floor designer shows our core range of %d finishes. Custom flake blends and metallic color combinations are available on request.' % N_FINISHES)]
    closing = ('<section class="dark tex sec-tight"><div class="wrap cta"><div class="stack" style="gap:10px"><h2 style="font-size:clamp(28px,3.4vw,40px)">See it on your own floor.</h2>'
               '<p class="lead">Twenty minutes, real samples, and a written price before we leave. Free, with no obligation.</p></div>'
               '<div class="row" style="gap:12px"><a class="btn btn-brass" href="#book">Book free consultation</a><a class="btn btn-ghost" href="#designer">Design your floor</a></div></div></section>')
    body = (hero + trust + systems + designer(p) + included() + process() + why_html + extra + booking(p) + guide + areas + faq(p, faqs) + closing)
    p.render(body)

# ---------------------------------------------------------------- service pages
def build_garage():
    p = Page('garage-floor-coatings/', 'Epoxy Garage Floor Coatings | Signature Flake | Arizona Epoxy Flooring',
             'Full-flake epoxy and polyaspartic garage floor coatings for Phoenix Valley homes. Diamond-ground prep, 26 flake finishes, 5-year written warranty. From $6 per sq ft.', designer=True)
    p.ld.append({'@context': 'https://schema.org', '@type': 'Service', 'name': 'Garage floor coating', 'serviceType': 'Epoxy and polyaspartic garage floor coating',
                 'provider': {'@id': S['url'] + '/#business'}, 'areaServed': {'@type': 'AdministrativeArea', 'name': 'Phoenix metropolitan area'},
                 'offers': {'@type': 'Offer', 'priceCurrency': 'USD', 'priceSpecification': {'@type': 'UnitPriceSpecification', 'price': PRICES['flake'][0], 'priceCurrency': 'USD', 'unitText': 'square foot'}}})
    hero = hero_sub(p, p.crumbs([('Garage floor coatings', 'garage-floor-coatings/')]), 'Signature Flake system',
                    'Epoxy Flake Garage Floor Coatings',
                    'A full-flake floor is the most practical garage upgrade you can make: it seals the concrete, stops dust, hides tire marks and wipes clean. Ours are ground, repaired, built in layers and sealed under a UV-stable topcoat.')
    layers = [('1', 'Diamond-ground concrete', 'We grind the entire slab to open the surface. This is the step store kits skip, and the reason they peel.'),
              ('2', 'Repairs and moisture test', 'Cracks, pits and spalls are filled and leveled. We test for moisture and prime for it only if the reading calls for it.'),
              ('3', 'Tinted epoxy base', 'A thick epoxy base coat bonds into the ground concrete and sets the background color.'),
              ('4', 'Full flake broadcast', 'Vinyl flake is broadcast until the base is completely covered, then scraped smooth and vacuumed.'),
              ('5', 'Clear polyaspartic topcoat', 'A UV-stable clear coat locks the flake in, adds gloss and resists chemicals, abrasion and hot tires.')]
    build = section(head_block('How the floor is built', 'h2', 'Five layers, each doing a job', 'A coating is only as good as what is underneath it. This is what goes into every Signature Flake floor.') +
                    '<div class="grid g3" style="gap:24px">%s</div>' % ''.join(
                        '<div class="card"><div class="tag">Layer %s</div><h3>%s</h3><p>%s</p></div>' % x for x in layers), 'band sec')
    pricing = section(head_block('Pricing', 'h2', 'What a garage floor costs', 'Signature Flake starts at $%d per square foot. Here is how the systems compare on a typical two-car garage.' % PRICES['flake'][0]) + price_table() +
                      '<p style="margin-top:20px"><a class="textlink" href="%s">Read the full Phoenix cost guide %s</a></p>' % (p.link('guides/garage-floor-coating-cost-phoenix/'), icon('arrow')))
    faqs = [('What is a full-flake garage floor?', 'It is a coating system where vinyl flake is broadcast over a wet epoxy base until the base is completely covered, then sealed with a clear topcoat. The result is a textured, multi-tone floor that hides dirt and wear far better than a solid color.'),
            ('How is this different from a kit from the hardware store?', 'Store kits are thin, water-based coatings applied over acid-etched concrete. Our floors are mechanically ground, built up in thicker professional coats and sealed with a UV-stable topcoat. That preparation and thickness are why they last years longer.'),
            ('How long does a garage floor coating last?', 'A properly prepared and coated garage floor is built for many years of daily parking. Residential Signature Flake floors carry a 5-year written warranty against peeling, delamination and hot-tire pickup.'),
            ('Can you coat a brand-new slab?', 'Yes, once the concrete has cured, which generally takes about a month after the pour. New slabs still need grinding, because builders often leave a curing compound on the surface that keeps coatings from bonding.'),
            ('Do you coat stem walls and steps?', 'We can. Tell us at your consultation which vertical surfaces you want included and we will price them in your written quote.')]
    body = (hero + build + designer(p, 'flake', '', 'Choose your flake', 'There are 16 flake blends and 10 accent colors to mix in. Pick one and see it in the garage, with a price range for your size.') +
            pricing + process() + faq(p, faqs, 'Garage floor coating questions') + booking(p) +
            '<section class="band sec-tight"><div class="wrap cta"><div class="stack" style="gap:10px"><h2 style="font-size:clamp(26px,3.2vw,36px)">Want something bolder?</h2>'
            '<p class="lead">Designer Metallic floors are poured by hand, and no two are alike.</p></div><a class="btn btn-ink" href="%s">See metallic floors</a></div></section>' % p.link('metallic-epoxy-floors/'))
    p.render(body, 'garage-floor-coatings/')

def build_metallic():
    p = Page('metallic-epoxy-floors/', 'Metallic Epoxy Floors in Phoenix, AZ | Arizona Epoxy Flooring',
             'Hand-poured metallic epoxy floors for garages, studios and living spaces across the Phoenix Valley. 45 metallic colors, free design consultation. From $9 per sq ft.', designer=True)
    p.ld.append({'@context': 'https://schema.org', '@type': 'Service', 'name': 'Metallic epoxy flooring', 'serviceType': 'Metallic epoxy floor coating',
                 'provider': {'@id': S['url'] + '/#business'}, 'areaServed': {'@type': 'AdministrativeArea', 'name': 'Phoenix metropolitan area'},
                 'offers': {'@type': 'Offer', 'priceCurrency': 'USD', 'priceSpecification': {'@type': 'UnitPriceSpecification', 'price': PRICES['metallic'][0], 'priceCurrency': 'USD', 'unitText': 'square foot'}}})
    hero = hero_sub(p, p.crumbs([('Metallic epoxy floors', 'metallic-epoxy-floors/')]), 'Designer Metallic system',
                    'Metallic Epoxy Floors in Phoenix, AZ',
                    'Metallic pigments are worked by hand through clear resin, so the floor moves like poured stone or deep water. No two are alike. It is the floor people stop and look at.')
    feats = [('spark', 'One of a kind', 'The pattern forms as the pigment is moved through the resin. Your floor cannot be repeated, even by us.'),
             ('swatch', '45 colors, and they combine', 'Choose a single color for a calm, pearl-like floor or blend two or three for more movement.'),
             ('home', 'Where it works best', 'Showpiece garages, home gyms, studios, game rooms and interior living spaces with a concrete slab.'),
             ('sun', 'Sealed and protected', 'A clear topcoat adds depth and protects the color. We recommend a UV-stable topcoat anywhere sunlight reaches.')]
    about = section(head_block('What it is', 'h2', 'A floor with depth', 'Where a flake floor is practical, a metallic floor is a statement. Here is what makes it different.') +
                    '<div class="grid g2" style="gap:30px 40px">%s</div>' % ''.join('<div class="feature"><div class="icon">%s</div><div><h3>%s</h3><p>%s</p></div></div>' % (icon(i), t, d) for i, t, d in feats), 'band sec')
    know = [('It is smooth and glossy', 'That gloss is the point, but it also means the floor shows scratches and dust more than a flake floor does. In a working garage, expect to see wear sooner.'),
            ('It can be slick when wet', 'We can add a fine traction additive to the topcoat. It softens the gloss slightly, so we talk through the trade-off first.'),
            ('It takes longer', 'Metallic floors are poured and worked in stages and usually take two to three days plus cure time.'),
            ('The warranty is shorter', 'Metallic floors carry a 2-year written warranty against peeling and delamination, compared with 5 years for garage flake floors.')]
    honest = ('<section class="sec"><div class="wrap split"><div class="stack"><div class="eyebrow">Before you choose it</div><h2>What to know about living with a metallic floor</h2>'
              '<p class="lead">We would rather you pick the right floor than the most expensive one. Metallic is beautiful, and it asks a little more of you.</p></div><div>%s</div></div></section>'
              % ''.join('<div class="item"><h3>%s</h3><p>%s</p></div>' % x for x in know))
    pricing = section(head_block('Pricing', 'h2', 'What a metallic floor costs', 'Designer Metallic starts at $%d per square foot. Blends of several colors and floors that need extra repair cost more.' % PRICES['metallic'][0]) + price_table(['metallic', 'flake']), 'band sec')
    faqs = [('What is a metallic epoxy floor?', 'It is a floor made by mixing metallic pigment into clear epoxy and moving it by hand as it is poured. The pigment settles into swirls and veins, which gives the floor a three-dimensional look, then a clear topcoat seals it.'),
            ('Can I choose exactly how the pattern looks?', 'You choose the colors and the general character, such as calm and pearly or bold and veined. The exact pattern forms as the floor is poured, so it cannot be copied from a photo.'),
            ('Is a metallic floor good for a garage I park in every day?', 'It can be, but it will show tire marks, scratches and dust more than a flake floor. For a daily-use garage most people are happier with Signature Flake. For a showpiece garage, metallic is hard to beat.'),
            ('Can metallic epoxy go inside the house?', 'Yes, on a concrete slab. It is popular in game rooms, home gyms, studios and open living spaces. We check the slab for moisture first.'),
            ('How do I care for it?', 'Dust-mop often and damp-mop with a pH-neutral cleaner. Use felt pads under furniture and avoid dragging anything sharp across it.')]
    body = (hero + about + designer(p, 'metallic', 'sapphire-blue', 'Choose your metallic', 'All 45 metallic colors are here. Pick one to see it poured across the garage, with a price range for your size.') +
            honest + pricing + faq(p, faqs, 'Metallic floor questions') + booking(p))
    p.render(body, 'metallic-epoxy-floors/')

# ---------------------------------------------------------------- cities
def build_city(c):
    name = c['name']
    p = Page(c['slug'] + '/', 'Garage Floor Coatings in %s, AZ | Arizona Epoxy Flooring' % name,
             'Epoxy and polyaspartic garage floor coatings in %s, AZ. %d finishes, diamond-ground prep, a free 20-minute consultation and a written quote. From $%d per sq ft.' % (name, N_FINISHES, PRICES['solid'][0]))
    p.ld.append({'@context': 'https://schema.org', '@type': 'Service', 'name': 'Garage floor coating in %s, AZ' % name, 'serviceType': 'Garage floor coating',
                 'provider': {'@id': S['url'] + '/#business'}, 'areaServed': {'@type': 'City', 'name': name + ', Arizona'}})
    hero = hero_sub(p, p.crumbs([('Service areas', 'service-areas/'), (name, c['slug'] + '/')]), 'Serving %s, Arizona' % name,
                    'Garage Floor Coatings in %s, AZ' % name, c['intro'][0])
    intro = ('<section class="sec"><div class="wrap split"><div class="stack"><h2>%s garage floors, done properly</h2><p class="lead">%s</p>'
             '<div><div class="ctl-label" style="margin:10px 0 10px">Neighborhoods we serve in %s</div><ul class="areas">%s</ul></div></div>'
             '<div>%s</div></div></section>') % (name, c['intro'][1], name, ''.join('<li><span>%s</span></li>' % a for a in c['areas']),
                                              ''.join('<div class="item"><h3>%s</h3><p>%s</p></div>' % x for x in c['notes']))
    picks = ''
    for sid, cid in c['picks']:
        sysd = [s for s in SYSTEMS if s['id'] == sid][0]
        col = [x for x in sysd['colors'] if x['id'] == cid][0]
        picks += ('<a class="card" href="%s?design=%s.%s#designer"><div class="chips"><i data-swatch="%s.%s" style="height:120px"></i></div><div class="tag">%s</div><h3>%s</h3>'
                  '<div class="from"><span>From <b>$%d</b> / sq ft</span><span class="textlink" style="min-height:0">See it %s</span></div></a>') % (
            p.r or './', sid, cid, sid, cid, sysd['label'], col['n'], sysd['lo'], icon('arrow'))
    popular = section(head_block('Finishes', 'h2', 'Three finishes to start with', 'Tap one to open it in the floor designer, or browse all %d finishes there.' % N_FINISHES) + '<div class="grid g3">%s</div>' % picks, 'band sec')
    pricing = section(head_block('Pricing', 'h2', 'What it costs in %s' % name, 'Pricing is the same across the Valley and depends on the system, the size of the floor and the condition of the concrete.') + price_table())
    faqs = [('Do you serve all of %s?' % name, 'Yes. We work throughout %s, including %s, and across the rest of the Phoenix Valley.' % (name, ', '.join(c['areas'][:-1]) + ' and ' + c['areas'][-1])),
            ('How much does a garage floor coating cost in %s?' % name, 'Solid color floors start at $4 per square foot, Signature Flake at $6 and Designer Metallic at $9. A typical two-car garage in Signature Flake runs $2,400 to $3,200. You get an exact written price at your free consultation.'),
            ('How soon can you start?', 'Scheduling depends on the season. Book a free 20-minute consultation and we will give you the next available install dates along with your written quote.'),
            ('How long until I can park in the garage again?', 'Most floors take one to two days to install. Plan on walking on the floor the next day and parking on it after two to three days.')]
    body = hero + intro + popular + included() + pricing + faq(p, faqs, '%s garage floor questions' % name) + booking(p, 'Book a free consultation in %s' % name)
    p.render(body, 'service-areas/')

def build_areas():
    p = Page('service-areas/', 'Service Areas in the Phoenix Valley | Arizona Epoxy Flooring',
             'Arizona Epoxy Flooring coats garage floors across the Phoenix Valley: Phoenix, Scottsdale, Mesa, Gilbert, Chandler, Glendale, Peoria and nearby cities.')
    hero = hero_sub(p, p.crumbs([('Service areas', 'service-areas/')]), 'Where we work', 'Garage Floor Coatings Across the Phoenix Valley',
                    'We are based in Phoenix and work throughout Maricopa County. Pick your city for local details, or book a consultation and we will come to you.')
    cards = ''.join('<a class="card" href="%s"><div class="icon">%s</div><h2 style="font-size:22px">%s</h2><p>%s</p><div class="from"><span class="textlink" style="min-height:0">Garage floors in %s %s</span></div></a>'
                    % (p.link(c['slug'] + '/'), icon('pin'), c['name'], ', '.join(c['areas'][:4]) + ' and more.', c['name'], icon('arrow')) for c in CITIES)
    others = section(head_block('', 'h2', 'Also serving', 'If your city is not listed, ask. If we can reach you, we will.') + '<ul class="areas">%s</ul>' % ''.join('<li><span>%s</span></li>' % n for n in OTHER_AREAS), 'band sec-tight')
    p.render(hero + section('<div class="grid g3">%s</div>' % cards) + others + booking(p), 'service-areas/')

# ---------------------------------------------------------------- guides and info pages
def article(p, trail, eyebrow, h1, lead, inner, date=True, schema=True, current='guides/'):
    if schema:
        p.ld.append({'@context': 'https://schema.org', '@type': 'Article', 'headline': h1, 'description': p.desc, 'datePublished': '2026-12-05', 'dateModified': TODAY,
                     'author': {'@type': 'Organization', 'name': S['name'], 'url': S['url'] + '/'}, 'publisher': {'@id': S['url'] + '/#business'},
                     'image': S['url'] + '/assets/img/og-image.png', 'mainEntityOfPage': p.url})
    hero = ('<section class="dark tex subhero"><div class="wrap">%s<div class="eyebrow">%s</div><h1 style="max-width:22ch">%s</h1><p class="lead">%s</p>%s</div></section>') % (
        p.crumbs(trail), eyebrow, h1, lead, '<p class="small">Updated December %s</p>' % YEAR if date else '')
    return hero + '<section class="sec"><div class="wrap narrow prose">%s</div></section>' % inner

def build_cost_guide():
    p = Page('guides/garage-floor-coating-cost-phoenix/', 'Garage Floor Coating Cost in Phoenix, AZ (%s Price Guide)' % YEAR,
             'What a professional garage floor coating costs in Phoenix in %s: price per square foot by system, typical totals for 1, 2 and 3-car garages, and what changes the price.' % YEAR, og_type='article')
    rows = ''
    names = [('solid', 'Solid Color'), ('flake', 'Signature Flake'), ('custom', 'Custom Blend'), ('metallic', 'Designer Metallic')]
    for k, n in names:
        lo, hi = PRICES[k]
        rows += '<tr><td><b>%s</b></td><td>$%d – $%d</td>%s</tr>' % (n, lo, hi, ''.join('<td>$%s – $%s</td>' % (format(lo * sq, ','), format(hi * sq, ',')) for _, sq in SIZES))
    table = ('<div class="tablewrap" tabindex="0" role="region" aria-label="Price table"><table><thead><tr><th scope="col">System</th><th scope="col">Per sq ft</th><th scope="col">1-car (250 sq ft)</th><th scope="col">2-car (400 sq ft)</th><th scope="col">3-car (600 sq ft)</th></tr></thead><tbody>%s</tbody></table></div>' % rows)
    inner = (
        '<p>A professionally installed garage floor coating in the Phoenix area usually costs between $4 and $12 per square foot. For a typical two-car garage, that works out to roughly $1,600 to $4,800 depending on the system. The numbers below are our own prices, so you can see exactly where a floor lands before anyone visits.</p>'
        '<h2>Our prices by system</h2>' + table +
        '<p class="small">Ranges are estimates for sound concrete. Your written quote is the price.</p>'
        '<h2>What changes the price</h2>'
        '<ul><li><b>The system.</b> A solid color floor uses the least material and labor. Full-flake floors add the flake and a thicker clear coat. Metallic floors are poured and worked by hand in stages.</li>'
        '<li><b>The condition of the concrete.</b> Cracks, pitting, spalling and old paint all add preparation time. Repairs are listed as separate lines on your quote.</li>'
        '<li><b>Moisture.</b> If a moisture test shows vapor coming through the slab, a moisture-blocking primer is needed. It costs more, and it is the difference between a floor that stays down and one that blisters.</li>'
        '<li><b>Size and layout.</b> Larger floors cost less per square foot. Steps, stem walls and tight spaces around water heaters add time.</li>'
        '<li><b>Extras.</b> Custom flake blends, multi-color metallics and traction additives are priced on top of the base system.</li></ul>'
        '<h2>Why quotes vary so much between companies</h2>'
        '<p>Two quotes for the same garage can be thousands of dollars apart, and the difference is usually in what you cannot see.</p>'
        '<ul><li><b>Preparation.</b> Diamond grinding takes equipment and time. Acid etching takes a jug and a hose. The second is cheaper and is the most common reason coatings peel.</li>'
        '<li><b>Thickness.</b> Professional systems are built in several coats. Thin one-coat jobs look similar on day one and wear through much sooner.</li>'
        '<li><b>The topcoat.</b> A UV-stable polyaspartic topcoat costs more than leaving epoxy as the final layer, and in Arizona sun it is what keeps the floor from yellowing.</li>'
        '<li><b>The warranty.</b> Ask what is covered, for how long, and whether it is in writing.</li></ul>'
        '<h2>Professional floor or DIY kit?</h2>'
        '<p>A hardware-store kit for a two-car garage costs a few hundred dollars. It is a thin, water-based coating meant to go over etched concrete, and in Arizona heat it commonly lifts under hot tires within a year or two. Removing a failed kit before recoating adds to the cost of doing it properly later.</p>'
        '<p>A professional floor costs several times more up front. It is ground, repaired, built in layers and warrantied, and it is meant to be done once.</p>'
        '<h2>Questions to ask before you hire anyone</h2>'
        '<ol><li>Do you grind the concrete or acid-etch it?</li><li>Do you test for moisture, and what happens if the reading is high?</li><li>What is the final coat, and is it UV-stable?</li><li>Are crack and pit repairs included in the price?</li><li>What does the warranty cover, and can I see it in writing?</li>' + ('<li>Are you a licensed Arizona contractor? Any job over $1,000 requires one.</li>' if S['license'] else '') + '</ol>'
        '<div class="note"><b>Get your own number.</b> Use the <a href="%s">floor designer</a> to see a price range for your garage size and finish, then <a href="%s">book a free 20-minute consultation</a> for an exact written quote.</div>'
    ) % (p.link('#designer'), p.link('#book'))
    body = article(p, [('Guides', 'guides/'), ('Garage floor coating cost', p.path)], 'Price guide', 'How much does a garage floor coating cost in Phoenix?',
                   'Real prices per square foot, typical totals by garage size, and the things that move a quote up or down.', inner) + booking(p)
    p.render(body, 'guides/')

def build_vs_guide():
    p = Page('guides/epoxy-vs-polyaspartic-arizona/', 'Epoxy vs. Polyaspartic Garage Floors in Arizona | Arizona Epoxy Flooring',
             'Epoxy or polyaspartic for an Arizona garage? How each coating handles heat, sun and hot tires, and why the best floors use both.', og_type='article')
    table = ('<div class="tablewrap" tabindex="0" role="region" aria-label="Comparison table"><table><thead><tr><th scope="col"><span class="sr">Property</span></th><th scope="col">Epoxy</th><th scope="col">Polyaspartic</th></tr></thead><tbody>'
             '<tr><td><b>Best use</b></td><td>Base coat: builds thickness and bonds into ground concrete</td><td>Topcoat: clear, hard, wear-resistant finish</td></tr>'
             '<tr><td><b>Sunlight</b></td><td>Can yellow and chalk where UV reaches it</td><td>UV-stable; holds color and gloss</td></tr>'
             '<tr><td><b>Working time</b></td><td>Longer, which helps it soak into the slab</td><td>Short; sets quickly</td></tr>'
             '<tr><td><b>Cure speed</b></td><td>Slower</td><td>Faster return to use</td></tr>'
             '<tr><td><b>Cost</b></td><td>Lower</td><td>Higher</td></tr></tbody></table></div>')
    inner = (
        '<p>Homeowners are often told to pick a side: epoxy or polyaspartic. In practice they are two different tools. Each is good at one job, and the floors that last in Arizona use both.</p>'
        '<h2>What epoxy does well</h2>'
        '<p>Epoxy is a thick, two-part resin. It has a long working time, which lets it soak into freshly ground concrete and form a strong mechanical bond. It also builds thickness, so it levels small imperfections and gives flake something deep to sit in. That makes it an excellent base coat.</p>'
        '<p>Its weakness is sunlight. Standard epoxy is not UV-stable. Where sun reaches it, usually the first few feet inside the garage door, it can yellow and lose its gloss over time.</p>'
        '<h2>What polyaspartic does well</h2>'
        '<p>Polyaspartic is a newer coating in the polyurea family. It cures hard and clear, resists abrasion and chemicals, and is UV-stable, so it does not yellow. That makes it an excellent topcoat.</p>'
        '<p>Its trade-off is speed. It sets quickly, especially in heat, which leaves less time to work it into the concrete. Applied well it performs beautifully; rushed on a hot slab it can cure before it has bonded.</p>'
        '<h2>Side by side</h2>' + table +
        '<h2>Why Arizona makes the choice matter</h2>'
        '<ul><li><b>Sun.</b> West- and south-facing garage doors put direct sun on the floor for hours. A UV-stable final coat is not optional here.</li>'
        '<li><b>Heat.</b> Hot slabs shorten working time for every product. Installers have to schedule around it, often starting early in summer.</li>'
        '<li><b>Hot tires.</b> Tires arriving from a summer freeway are hot enough to soften weak coatings. A well-bonded base and a hard topcoat are what resist it.</li></ul>'
        '<h2>How we build our floors</h2>'
        '<p>We use each product where it is strongest: a tinted epoxy base that bonds into diamond-ground concrete, your finish on top of it, and a clear polyaspartic topcoat to protect the color. On a Signature Flake floor the flake sits between the two.</p>'
        '<h2>What matters more than the product</h2>'
        '<p>The most common reason a coating fails is not the chemistry. It is preparation. A coating over unground or damp concrete will lift no matter what it is made of. Whoever you hire, ask how the slab is prepared and whether it is tested for moisture.</p>'
        '<div class="note"><b>See the finishes.</b> Try all %d in the <a href="%s">floor designer</a>, or <a href="%s">book a free consultation</a> and we will bring samples to your garage.</div>'
    ) % (N_FINISHES, p.link('#designer'), p.link('#book'))
    body = article(p, [('Guides', 'guides/'), ('Epoxy vs. polyaspartic', p.path)], 'Guide', 'Epoxy vs. polyaspartic: what an Arizona garage floor needs',
                   'How each coating handles heat, sun and hot tires, and why the best floors use both.', inner) + booking(p)
    p.render(body, 'guides/')

def build_guides_index():
    p = Page('guides/', 'Garage Floor Guides | Cost, Coatings and Care | Arizona Epoxy Flooring',
             'Plain-language guides to garage floor coatings in Arizona: what they cost in Phoenix, epoxy vs. polyaspartic, floor care and warranty.')
    hero = hero_sub(p, p.crumbs([('Guides', 'guides/')]), 'Guides', 'Garage Floor Guides', 'Straight answers on cost, coatings and care, written for Arizona homeowners.', secondary=None)
    items = [('doc', 'How much does a garage floor coating cost in Phoenix?', 'Prices per square foot by system, typical totals by garage size, and what moves a quote.', 'guides/garage-floor-coating-cost-phoenix/'),
             ('sun', 'Epoxy vs. polyaspartic in Arizona', 'How each coating handles heat, sun and hot tires, and why the best floors use both.', 'guides/epoxy-vs-polyaspartic-arizona/'),
             ('spark', 'Floor care guide', 'How to clean and protect a coated floor so it keeps its gloss.', 'floor-care/'),
             ('shield', 'Warranty', 'What our written warranty covers, for how long, and how to make a claim.', 'warranty/')]
    cards = ''.join('<a class="card" href="%s"><div class="icon">%s</div><h2 style="font-size:22px">%s</h2><p>%s</p><div class="from"><span class="textlink" style="min-height:0">Read %s</span></div></a>' % (p.link(t), icon(i), h, d, icon('arrow')) for i, h, d, t in items)
    p.render(hero + section('<div class="grid g2">%s</div>' % cards) + booking(p), 'guides/')

def build_warranty():
    p = Page('warranty/', 'Floor Coating Warranty | Arizona Epoxy Flooring',
             'Our written warranty: 5 years on residential garage flake floors against peeling, delamination and hot-tire pickup. Terms by system, what is covered and how to make a claim.')
    table = ('<div class="tablewrap" tabindex="0" role="region" aria-label="Warranty periods"><table><thead><tr><th scope="col">Floor system</th><th scope="col">Warranty period</th></tr></thead><tbody>'
             '<tr><td><b>Signature Flake and Custom Blend</b>, residential garage</td><td>5 years</td></tr><tr><td><b>Solid Color</b>, residential interior</td><td>3 years</td></tr>'
             '<tr><td><b>Designer Metallic</b></td><td>2 years</td></tr><tr><td><b>Outdoor patios and pool decks</b>, any system</td><td>2 years</td></tr></tbody></table></div>')
    inner = (
        '<p>Every floor we install comes with a written warranty. This page is a plain-language summary. The full terms are provided with your quote, and those written terms are what apply to your floor.</p>'
        '<h2>What is covered</h2><p>We warrant that the coating will not peel, delaminate or lift from the concrete under normal use. Garage floors are also covered against hot-tire pickup.</p>' + table +
        '<p>The warranty period starts on the day we complete the installation.</p>'
        '<h2>What we will do</h2><p>If a covered failure occurs, we repair or recoat the affected area at no charge for labor or materials. We match color and texture as closely as reasonably possible.</p>'
        '<h2>Transferable once</h2><p>If you sell your home, the warranty can be transferred once to the next owner for the remainder of its term.</p>'
        '<h2>What is not covered</h2>'
        '<ul><li>Moisture or vapor coming through the concrete, unless the moisture primer we recommended was installed</li><li>New cracks, and damage from slab movement or settling</li>'
        '<li>Impact damage, gouges and damage from dragging heavy or sharp objects</li><li>Chemical damage, such as battery acid or harsh solvents</li>'
        '<li>Normal wear, scratches, scuffs and loss of gloss</li><li>Color change on floors installed without a UV-stable topcoat</li><li>Damage from flooding, fire or plumbing leaks</li></ul>'
        '<h2>Keeping your warranty valid</h2><p>Follow the <a href="%s">floor care guide</a>, and tell us about any problem within 30 days of noticing it so we can inspect it early.</p>'
        '<h2>How to make a claim</h2><p>%s Include your name, the property address, your install date and a few photos. We will arrange an inspection.</p>'
    ) % (p.link('floor-care/'), ('Call or text <a href="tel:%s">%s</a>.' % (S['phone'], S['phone_display'])) if S['phone'] else ('Send us a note through the <a href="%s">request form</a>.' % p.link('#book')))
    body = article(p, [('Warranty', 'warranty/')], 'Warranty', 'Our written warranty', 'Up to 5 years against peeling, delamination and hot-tire pickup, in writing and transferable once.', inner, date=False, schema=False) + booking(p)
    p.render(body, 'warranty/')

def build_care():
    p = Page('floor-care/', 'How to Clean and Care for an Epoxy Garage Floor | Arizona Epoxy Flooring',
             'How to clean and protect a coated garage floor: the first week, routine cleaning, spills, what to avoid and how to keep the gloss.')
    inner = (
        '<p>A coated floor is one of the easiest surfaces in the house to look after. A few habits keep it looking the way it did on day one.</p>'
        '<h2>The first week</h2><ul><li><b>Day 1.</b> Stay off the floor.</li><li><b>Next day.</b> Light foot traffic is usually fine. We confirm the time for your system at the walkthrough.</li>'
        '<li><b>Days 2 to 3.</b> Vehicles can come back in once we have given you the go-ahead.</li><li><b>First week.</b> Avoid dragging heavy items, and do not wash the floor with anything stronger than water.</li></ul>'
        '<h2>Routine cleaning</h2><ul><li>Sweep or dust-mop as needed. Fine grit is what dulls a floor over time.</li><li>Mop every few weeks with warm water and a mild, pH-neutral cleaner.</li>'
        '<li>For a deeper clean, use a soft-bristle deck brush and rinse with a hose, then squeegee toward the door.</li></ul>'
        '<h2>Spills and stains</h2><ul><li>Wipe up oil, gasoline, brake fluid and other chemicals when you notice them. The coating resists them, but nothing likes sitting in solvent for days.</li>'
        '<li>For tire marks, use a little concentrated neutral cleaner and a soft brush.</li><li>Rust spots usually come from metal sitting in water. A cleaner made for rust removal on coated floors works; test a small spot first.</li></ul>'
        '<h2>What to avoid</h2><ul><li>Soap-based cleaners, which leave a slippery film and dull the gloss</li><li>Citrus cleaners, vinegar and other acids</li><li>Abrasive pads, steel wool and scouring powders</li>'
        '<li>Dragging sharp or heavy objects; lift them or use a dolly with soft wheels</li><li>Leaving battery acid or harsh solvents on the floor</li></ul>'
        '<h2>Protecting the finish</h2><ul><li>Put a mat or a piece of plywood under kickstands, jack stands and floor jacks.</li><li>Use felt or rubber pads under furniture, shelving and gym equipment.</li>'
        '<li>Place a walk-off mat at the door to the house.</li><li>If you weld or grind in the garage, protect the floor from sparks and hot metal.</li></ul>'
        '<div class="note"><b>Something does not look right?</b> Tell us within 30 days of noticing it. Early problems are the easiest to fix, and prompt notice keeps your <a href="%s">warranty</a> in good standing.</div>'
    ) % p.link('warranty/')
    body = article(p, [('Floor care', 'floor-care/')], 'Care guide', 'How to care for your coated floor', 'Simple habits that keep a coated garage floor clean, glossy and under warranty.', inner, date=False) + booking(p)
    p.render(body, 'floor-care/')

def build_privacy():
    p = Page('privacy/', 'Privacy Policy | Arizona Epoxy Flooring', 'How Arizona Epoxy Flooring collects, uses and protects the information you share when you request a consultation.', booking=False)
    who = E(S['legal_name'] or S['name'])
    reach = []
    if S['email']: reach.append('email <a href="mailto:%s">%s</a>' % (S['email'], S['email']))
    if S['phone']: reach.append('call or text <a href="tel:%s">%s</a>' % (S['phone'], S['phone_display']))
    reach = ' or '.join(reach) if reach else 'send us a note through the <a href="%s">consultation request form</a>' % p.link('#book')
    inner = (
        '<p>This policy explains what information %s ("we") collects through this website and how we use it. We keep it short because we collect very little.</p>'
        '<h2>What we collect</h2><ul><li><b>What you send us.</b> When you request a consultation we collect your name, phone number, property address or ZIP code, your preferred time, the floor design you chose and anything you add in the notes. Email is optional.</li>'
        '<li><b>How you found us.</b> If you arrive from an ad or a link with campaign information, we record that source with your request so we know which marketing works.</li>'
        '<li><b>Basic usage data.</b> Like most websites, ours may record pages visited, device type and approximate location through analytics and advertising tools. This data is not tied to your name.</li></ul>'
        '<h2>How we use it</h2><ul><li>To contact you about your consultation, quote and installation</li><li>To prepare for your visit, for example by bringing samples of the finish you chose</li>'
        '<li>To understand how the website is used and improve it</li></ul><p>We do not sell your personal information.</p>'
        '<h2>Calls and text messages</h2><p>When you send a request, you agree that we may call or text the number you provide about your consultation and project. Message and data rates may apply. You can ask us to stop texting at any time by replying STOP.</p>'
        '<h2>Who we share it with</h2><p>We share information only with service providers that help us run the business, such as the services that host this website, deliver form submissions to us, schedule appointments and process analytics. They may use it only to provide those services.</p>'
        '<h2>Cookies and storage</h2><p>This site stores your floor design in your browser so it carries from page to page. Analytics and advertising tools, where used, may set cookies. You can block cookies in your browser settings and the site will still work.</p>'
        '<h2>How long we keep it</h2><p>We keep customer and project records for as long as needed to serve you, honor warranties and meet legal and tax requirements.</p>'
        '<h2>Your choices</h2><p>You can ask to see, correct or delete the information we hold about you. To do so, %s.</p>'
        '<h2>Changes</h2><p>If we change this policy, we will post the new version here with a new date.</p>'
        '<p class="small">Last updated December %s.</p>'
    ) % (who, reach, YEAR)
    p.render(article(p, [('Privacy', 'privacy/')], 'Privacy', 'Privacy policy', 'What we collect when you request a consultation, and what we do with it.', inner, date=False, schema=False), '')

def build_404():
    p = Page('404.html', 'Page not found | Arizona Epoxy Flooring', 'That page does not exist.', depth=0, booking=False, robots='noindex, follow')
    p.r, p.a = '/', '/assets/'
    p.link = lambda t: ('/' + t) if not t.startswith('#') else '/' + t
    body = ('<section class="dark tex subhero" style="min-height:62vh;display:flex;align-items:center"><div class="wrap"><div class="eyebrow">Error 404</div><h1>That page is not here.</h1>'
            '<p class="lead">The link may be old or mistyped. These will get you back on solid ground.</p>'
            '<div class="row" style="gap:12px;margin-top:6px"><a class="btn btn-brass" href="/">Go to the home page</a><a class="btn btn-ghost" href="/#designer">Design your floor</a><a class="btn btn-ghost" href="/#book">Book a consultation</a></div></div></section>')
    p.render(body)

# ---------------------------------------------------------------- assets and extras
def make_texture():
    rnd = random.Random(7)
    Sz = 420
    cols = [('#1A2738', .55), ('#22324A', .4), ('#131D2A', .7), ('#C9A45C', .13)]
    out = '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">' % (Sz, Sz, Sz, Sz)
    import math
    for i in range(230):
        x, y, rad = rnd.random() * Sz, rnd.random() * Sz, 3 + rnd.random() * 8
        n, rot = rnd.choice([4, 4, 5]), rnd.random() * 6.283
        col, op = rnd.choices(cols, weights=[5, 3, 4, 1])[0]
        pts = []
        for j in range(n):
            a = rot + j * 6.283 / n + (rnd.random() - .5) * .7
            d = rad * (.7 + rnd.random() * .5)
            pts.append((x + math.cos(a) * d, y + math.sin(a) * d))
        for sx in [0] + ([Sz] if x < 14 else []) + ([-Sz] if x > Sz - 14 else []):
            for sy in [0] + ([Sz] if y < 14 else []) + ([-Sz] if y > Sz - 14 else []):
                out += '<polygon points="%s" fill="%s" opacity="%s"/>' % (' '.join('%.0f,%.0f' % (px + sx, py + sy) for px, py in pts), col, op)
    return out + '</svg>'

def build_all():
    os.makedirs(OUT, exist_ok=True)
    if os.path.isdir(STATIC):
        shutil.copytree(STATIC, OUT, dirs_exist_ok=True)
    write('assets/catalog.js', CATALOG_JS.replace('__DATA__', json.dumps(SYSTEMS, separators=(',', ':'))))
    write('assets/img/flake-dark.svg', make_texture())
    write('assets/img/favicon.svg', mark(bg='#0E1620'))
    write('assets/img/logo-mark.svg', mark(bg='#0E1620'))
    build_home(); build_garage(); build_metallic(); build_areas()
    for c in CITIES:
        build_city(c)
    build_guides_index(); build_cost_guide(); build_vs_guide(); build_warranty(); build_care(); build_privacy(); build_404()
    urls = ''.join('<url><loc>%s/%s</loc><lastmod>%s</lastmod></url>' % (S['url'], pth, TODAY) for pth in PAGES)
    write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">%s</urlset>\n' % urls)
    write('robots.txt', 'User-agent: *\nAllow: /\nDisallow: /app.html\nDisallow: /_src/\n\nSitemap: %s/sitemap.xml\n' % S['url'])
    write('site.webmanifest', json.dumps({'name': S['name'], 'short_name': 'AZ Epoxy', 'start_url': '/', 'display': 'browser', 'background_color': '#0E1620', 'theme_color': '#0E1620',
                                          'icons': [{'src': '/assets/img/logo-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': '/assets/img/logo-512.png', 'sizes': '512x512', 'type': 'image/png'}]}, indent=1))
    write('.vercelignore', '_src\n')
    write('vercel.json', json.dumps({'$schema': 'https://openapi.vercel.sh/vercel.json', 'trailingSlash': True,
                                     'headers': [{'source': '/(.*)', 'headers': [{'key': 'X-Content-Type-Options', 'value': 'nosniff'}]}]}, indent=1) + '\n')
    # keep the generator with the site so it can be rebuilt later
    os.makedirs(os.path.join(OUT, '_src'), exist_ok=True)
    for f in ('build.py', 'pages.py', 'site.json', 'README.md'):
        src_f, dst_f = os.path.join(HERE, f), os.path.join(OUT, '_src', f)
        if os.path.exists(src_f) and os.path.abspath(src_f) != os.path.abspath(dst_f):
            shutil.copy(src_f, dst_f)
    missing = []
    if not (S['form_key'] or S['google_booking_url'] or S['email']): missing.append('LAUNCH BLOCKER: no way for booking requests to reach you (set form_key, google_booking_url or email)')
    if not S['phone']: missing.append('phone number not set (call buttons hidden)')
    if not S['license']: missing.append('ROC license not set (site makes no licensing claim)')
    if not S['ga4']: missing.append('analytics not set')
    print('Built %d pages into %s' % (len(PAGES) + 1, OUT))
    print('  site address: %s' % S['url'])
    for m_ in missing:
        print('  - ' + m_)

build_all()
