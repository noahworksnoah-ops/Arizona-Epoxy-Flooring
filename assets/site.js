/* Arizona Epoxy Flooring — site behavior */
(function () {
  'use strict';
  var C = window.AEF || {};
  var Cat = window.AEFCatalog || null;
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) { e.className = cls; } if (text !== undefined) { e.textContent = text; } return e; }
  function money(n) { return '$' + Math.round(n).toLocaleString('en-US'); }
  function ss(k, v) { try { if (v === undefined) { return sessionStorage.getItem(k); } sessionStorage.setItem(k, v); } catch (e) { /* storage blocked */ } return null; }
  function track(name, params) {
    try {
      if (window.gtag) { window.gtag('event', name, params || {}); }
      if (window.fbq && name === 'generate_lead') { window.fbq('track', 'Lead'); }
    } catch (e) { /* tracking must never break the page */ }
  }
  var reduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- local preview: make folder links work when opened from disk ---------- */
  if (location.protocol === 'file:') {
    $$('a[href]').forEach(function (a) {
      var h = a.getAttribute('href');
      if (/^(https?:|mailto:|tel:|sms:|#)/.test(h)) { return; }
      var hash = '', i = h.indexOf('#');
      if (i > -1) { hash = h.slice(i); h = h.slice(0, i); }
      var q = '', j = h.indexOf('?');
      if (j > -1) { q = h.slice(j); h = h.slice(0, j); }
      if (h === '' ) { return; }
      if (/\/$/.test(h) || h === '.' || h === '..') { h = h.replace(/\/?$/, '/') + 'index.html'; }
      a.setAttribute('href', h + q + hash);
    });
  }

  /* ---------- header and navigation ---------- */
  var nav = $('#site-nav'), navBtn = $('#nav-toggle');
  function setNav(open) {
    if (!nav || !navBtn) { return; }
    nav.classList.toggle('open', open);
    navBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    navBtn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    document.body.style.overflow = open ? 'hidden' : '';
  }
  if (navBtn) {
    navBtn.addEventListener('click', function () { setNav(!nav.classList.contains('open')); });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) { setNav(false); } });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { setNav(false); } });
    window.addEventListener('resize', function () { if (window.innerWidth > 1100) { setNav(false); } });
  }
  $$('[data-year]').forEach(function (n) { n.textContent = new Date().getFullYear(); });

  /* ---------- campaign source capture ---------- */
  (function () {
    if (ss('aef_src')) { return; }
    var out = {}, any = false;
    location.search.replace(/^\?/, '').split('&').forEach(function (kv) {
      var p = kv.split('='), k = decodeURIComponent(p[0] || '');
      if (/^(utm_source|utm_medium|utm_campaign|utm_term|utm_content|gclid|fbclid)$/.test(k)) { out[k] = decodeURIComponent((p[1] || '').replace(/\+/g, ' ')).slice(0, 120); any = true; }
    });
    if (!any && document.referrer && document.referrer.indexOf(location.host) === -1) { out.referrer = document.referrer.slice(0, 160); any = true; }
    if (any) { ss('aef_src', JSON.stringify(out)); }
  })();
  $$('a[href^="tel:"]').forEach(function (a) { a.addEventListener('click', function () { track('click_call'); }); });
  $$('a[href^="sms:"]').forEach(function (a) { a.addEventListener('click', function () { track('click_text'); }); });

  /* ---------- mobile action bar ---------- */
  (function () {
    var bar = $('#mbar'), book = $('#book');
    if (!bar) { return; }
    var past = false, atBook = false;
    function upd() { bar.classList.toggle('show', past && !atBook && !(nav && nav.classList.contains('open'))); }
    window.addEventListener('scroll', function () { var p = window.scrollY > 520; if (p !== past) { past = p; upd(); } }, { passive: true });
    if (book && 'IntersectionObserver' in window) {
      new IntersectionObserver(function (es) { atBook = es[0].isIntersecting; upd(); }, { threshold: 0.15 }).observe(book);
    }
  })();

  /* ---------- garage scene ---------- */
  function Room(node) {
    this.node = node;
    this.a = $('.fl-a', node); this.b = $('.fl-b', node); this.acc = $('.fl-acc', node);
    this.sheen = $('.fl-sheen', node); this.tag = $('.room-tag', node); this.car = $('.car', node);
    this.top = 'a';
    var self = this;
    function fit() { node.style.setProperty('--p', Math.round(node.clientHeight * 1.75) + 'px'); }
    fit();
    if (window.ResizeObserver) { new ResizeObserver(fit).observe(node); } else { window.addEventListener('resize', fit); }
    this.fit = fit; void self;
  }
  Room.prototype.show = function (sys, color, accent, label) {
    var next = this.top === 'a' ? this.b : this.a, cur = this.top === 'a' ? this.a : this.b;
    next.style.background = Cat.floor(sys, color);
    next.style.opacity = '1'; cur.style.opacity = '0';
    this.top = this.top === 'a' ? 'b' : 'a';
    if (accent) { this.acc.style.background = Cat.accentFloor(accent); this.acc.style.opacity = '0.34'; }
    else { this.acc.style.opacity = '0'; }
    if (!reduced && this.sheen) { this.sheen.classList.remove('go'); void this.sheen.offsetWidth; this.sheen.classList.add('go'); }
    if (this.tag) { this.tag.textContent = label; }
  };
  Room.prototype.walls = function (w) { this.node.classList.remove('gray', 'dark-walls'); if (w === 'gray') { this.node.classList.add('gray'); } if (w === 'dark') { this.node.classList.add('dark-walls'); } };
  Room.prototype.setCar = function (on) { if (!this.car) { return; } if (on) { this.car.removeAttribute('hidden'); } else { this.car.setAttribute('hidden', ''); } };

  /* ---------- shared design state ---------- */
  var SIZES = [{ id: '1', label: '1-car', sqft: 250 }, { id: '2', label: '2-car', sqft: 400 }, { id: '3', label: '3-car', sqft: 600 }];
  var D = { sys: null, color: null, accent: null, size: SIZES[1], chosen: false };
  function designLabel() {
    if (!D.sys) { return ''; }
    var t = D.sys.label + ' · ' + D.color.n;
    if (D.sys.accent && D.accent) { t += ' with ' + D.accent.n + ' accent flake'; }
    return t;
  }
  function estimate() { return D.sys ? money(D.size.sqft * D.sys.lo) + ' – ' + money(D.size.sqft * D.sys.hi) : ''; }
  function saveDesign() { if (D.sys) { ss('aef_design', JSON.stringify({ s: D.sys.id, c: D.color.id, a: D.accent ? D.accent.id : '', z: D.size.id })); } }
  function loadDesign(s, c, a, z) {
    if (!Cat) { return false; }
    var sys = Cat.sys(s); if (!sys) { return false; }
    var color = Cat.color(sys, c) || sys.colors[0];
    D.sys = sys; D.color = color;
    D.accent = (sys.accent && a) ? Cat.color(Cat.sys('custom'), a) : null;
    SIZES.forEach(function (x) { if (x.id === z) { D.size = x; } });
    return true;
  }
  if (Cat) {
    var m = /[?&]design=([a-z0-9.\-]+)/.exec(location.search), saved = null;
    try { saved = JSON.parse(ss('aef_design') || 'null'); } catch (e) { saved = null; }
    if (m) { var parts = m[1].split('.'); D.chosen = loadDesign(parts[0], parts[1], parts[2], parts[3]); }
    else if (saved) { D.chosen = loadDesign(saved.s, saved.c, saved.a, saved.z); }
  }
  var onDesign = [];
  function designChanged(byUser) { if (byUser) { D.chosen = true; saveDesign(); } onDesign.forEach(function (f) { f(); }); }

  /* ---------- hero showcase ---------- */
  (function () {
    var node = $('#hero-room');
    if (!node || !Cat) { return; }
    var room = new Room(node);
    room.walls('dark'); room.setCar(true);
    var combos = [['flake', 'domino'], ['metallic', 'iron-silver'], ['flake', 'outback'], ['metallic', 'sapphire-blue'], ['flake', 'nightfall'], ['metallic', 'bronze']];
    var dots = $('#hero-dots'), name = $('#hero-name'), i = 0, timer = null, visible = true;
    combos.forEach(function () { if (dots) { dots.appendChild(el('i')); } });
    function paint() {
      var sys = Cat.sys(combos[i][0]), color = Cat.color(sys, combos[i][1]);
      room.show(sys, color, null, '');
      if (name) { name.textContent = sys.label + ' · ' + color.n; }
      if (dots) { $$('i', dots).forEach(function (d, k) { d.classList.toggle('on', k === i); }); }
    }
    paint();
    function tick() { if (!visible || document.hidden) { return; } i = (i + 1) % combos.length; paint(); }
    if (!reduced) { timer = setInterval(tick, 4200); }
    if ('IntersectionObserver' in window) { new IntersectionObserver(function (es) { visible = es[0].isIntersecting; }, { threshold: 0.2 }).observe(node); }
    void timer;
  })();

  /* ---------- floor designer ---------- */
  (function () {
    var host = $('[data-designer]');
    if (!host || !Cat) { return; }
    var room = new Room($('#dz-room'));
    var st = { walls: 'light', car: false };
    if (!D.sys) { loadDesign(host.getAttribute('data-system') || 'flake', host.getAttribute('data-color') || '', '', '2'); }
    var WALLS = [['light', 'Light'], ['gray', 'Gray'], ['dark', 'Charcoal']];
    var ACC = Cat.sys('custom').colors;
    function buttons(hostEl, items, cls, isOn, onPick, fill) {
      hostEl.textContent = '';
      items.forEach(function (it, i) {
        var b = el('button', cls); b.type = 'button';
        b.setAttribute('aria-pressed', isOn(it, i) ? 'true' : 'false');
        fill(b, it);
        b.addEventListener('click', function () { onPick(it, i); });
        hostEl.appendChild(b);
      });
    }
    function drawRoom() { room.show(D.sys, D.color, D.sys.accent ? D.accent : null, designLabel()); }
    function drawQuote() {
      $('#dz-sys').textContent = D.sys.label;
      $('#dz-name').textContent = D.color.n + (D.sys.accent && D.accent ? ' + ' + D.accent.n : '');
      $('#dz-blurb').textContent = D.sys.blurb;
      $('#dz-price').textContent = estimate();
      $('#dz-sqft').textContent = D.size.label + ' garage, about ' + D.size.sqft + ' sq ft';
      buttons($('#dz-sizes'), SIZES, 'mini', function (z) { return z === D.size; }, function (z) { D.size = z; drawQuote(); designChanged(true); }, function (b, z) { b.textContent = z.label; });
    }
    function drawControls() {
      buttons($('#dz-walls'), WALLS, 'mini', function (w) { return w[0] === st.walls; }, function (w) { st.walls = w[0]; drawControls(); }, function (b, w) { b.textContent = w[1]; });
      room.walls(st.walls); room.setCar(st.car);
      $('#dz-car').setAttribute('aria-pressed', st.car ? 'true' : 'false');
      $('#dz-accent-row').hidden = !D.sys.accent;
      var hostEl = $('#dz-accent'); hostEl.textContent = '';
      var none = el('button', 'dot none', 'None'); none.type = 'button';
      none.setAttribute('aria-pressed', D.accent ? 'false' : 'true');
      none.addEventListener('click', function () { D.accent = null; drawAll(true); });
      hostEl.appendChild(none);
      ACC.forEach(function (ac) {
        var b = el('button', 'dot'); b.type = 'button'; b.title = ac.n;
        b.setAttribute('aria-label', ac.n + ' accent flake');
        b.setAttribute('aria-pressed', D.accent === ac ? 'true' : 'false');
        Cat.paintSwatch(b, Cat.sys('custom'), ac, 120);
        b.addEventListener('click', function () { D.accent = ac; drawAll(true); });
        hostEl.appendChild(b);
      });
    }
    function drawPickers() {
      buttons($('#dz-tabs'), Cat.SYSTEMS, 'tab', function (x) { return x === D.sys; }, function (x) { D.sys = x; D.color = x.colors[0]; if (!x.accent) { D.accent = null; } drawAll(true); track('designer_use', { system: x.label }); }, function (b, x) { b.textContent = x.label; });
      buttons($('#dz-swatches'), D.sys.colors, 'sw', function (c) { return c === D.color; }, function (c) { D.color = c; drawAll(true); }, function (b, c) {
        var sw = el('i'); Cat.paintSwatch(sw, D.sys, c, 240); sw.setAttribute('aria-hidden', 'true');
        b.appendChild(sw); b.appendChild(el('span', '', c.n));
      });
      $('#dz-count').textContent = '(' + D.sys.colors.length + ' options)';
    }
    function drawAll(byUser) { drawPickers(); drawControls(); drawRoom(); drawQuote(); designChanged(byUser); }
    $('#dz-car').addEventListener('click', function () { st.car = !st.car; drawControls(); });
    $('#dz-random').addEventListener('click', function () {
      D.sys = Cat.SYSTEMS[Math.floor(Math.random() * Cat.SYSTEMS.length)];
      D.color = D.sys.colors[Math.floor(Math.random() * D.sys.colors.length)];
      D.accent = (D.sys.accent && Math.random() < 0.5) ? ACC[Math.floor(Math.random() * ACC.length)] : null;
      drawAll(true); track('designer_use', { system: D.sys.label, random: true });
    });
    var share = $('#dz-share'), toast = $('#dz-toast');
    if (share) {
      share.addEventListener('click', function () {
        var url = location.href.split('#')[0].split('?')[0] + '?design=' + D.sys.id + '.' + D.color.id + '.' + (D.accent ? D.accent.id : '') + '.' + D.size.id + '#designer';
        function ok() { toast.textContent = 'Link copied. Paste it in a text or email to share this design.'; }
        function manual() { toast.textContent = url; }
        if (navigator.clipboard && navigator.clipboard.writeText) { navigator.clipboard.writeText(url).then(ok, manual); } else { manual(); }
        track('designer_share');
      });
    }
    drawAll(false);
  })();

  /* ---------- booking ---------- */
  (function () {
    var form = $('#book-form');
    var design = $('#bk-design'), designWrap = $('#bk-design-wrap');
    function showDesign() {
      if (!design) { return; }
      var has = D.sys && (D.chosen || $('[data-designer]'));
      design.textContent = has ? designLabel() : 'Not chosen yet';
      var est = $('#bk-est');
      if (est) { est.textContent = has ? D.size.label + ' garage, estimated ' + estimate() : 'Pick a floor in the designer and it will appear here.'; }
      if (designWrap) { designWrap.hidden = false; }
    }
    onDesign.push(showDesign); showDesign();
    if (!form) { return; }
    var DOW = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'], MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
    var days = [], cur = new Date();
    while (days.length < 8) {
      cur = new Date(cur.getFullYear(), cur.getMonth(), cur.getDate() + 1);
      if (cur.getDay() !== 0) { days.push({ dow: DOW[cur.getDay()], date: MON[cur.getMonth()] + ' ' + cur.getDate() }); }
    }
    var TIMES = [['Early morning', '8 to 10 AM'], ['Late morning', '10 AM to noon'], ['Early afternoon', 'Noon to 3 PM'], ['Late afternoon', '3 to 6 PM']];
    var pick = { day: 0, time: 0 };
    function chips(hostEl, items, cls, key, fill) {
      hostEl.textContent = '';
      items.forEach(function (it, i) {
        var b = el('button', cls); b.type = 'button';
        b.setAttribute('aria-pressed', pick[key] === i ? 'true' : 'false');
        fill(b, it);
        b.addEventListener('click', function () { pick[key] = i; draw(); });
        hostEl.appendChild(b);
      });
    }
    function slotLabel() { return days[pick.day].dow + ', ' + days[pick.day].date + ' · ' + TIMES[pick.time][0].toLowerCase() + ' (' + TIMES[pick.time][1] + ')'; }
    function draw() {
      chips($('#bk-days'), days, 'slot day', 'day', function (b, d) { b.appendChild(el('span', '', d.dow)); b.appendChild(el('small', '', d.date)); });
      chips($('#bk-times'), TIMES, 'slot', 'time', function (b, t) { b.appendChild(el('span', '', t[0])); b.appendChild(el('small', '', t[1])); });
    }
    draw();
    var note = $('#bk-note'), btn = $('#bk-submit'), started = false;
    form.addEventListener('focusin', function () { if (!started) { started = true; track('form_start'); } });
    function setErr(input, msg) {
      var box = input.closest('.field'), e = $('.errmsg', box);
      input.setAttribute('aria-invalid', msg ? 'true' : 'false');
      if (msg) { if (!e) { e = el('span', 'errmsg'); e.id = input.id + '-err'; box.appendChild(e); input.setAttribute('aria-describedby', e.id); } e.textContent = msg; }
      else if (e) { e.remove(); input.removeAttribute('aria-describedby'); }
    }
    function validate() {
      var ok = true, first = null;
      var name = form.elements.name, phone = form.elements.phone, addr = form.elements.address, email = form.elements.email;
      function need(input, bad, msg) { if (bad) { setErr(input, msg); ok = false; first = first || input; } else { setErr(input, ''); } }
      need(name, name.value.trim().length < 2, 'Please enter your name.');
      var digits = phone.value.replace(/\D/g, '');
      need(phone, digits.length < 10 || digits.length > 11, 'Please enter a 10-digit mobile number.');
      need(addr, addr.value.trim().length < 3, 'Please enter the property address or ZIP code.');
      need(email, email.value.trim() !== '' && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email.value.trim()), 'That email address does not look right.');
      if (first) { first.focus(); }
      return ok;
    }
    function say(msg, bad) { note.hidden = !msg; note.className = 'formnote' + (bad ? ' bad' : ''); note.textContent = msg || ''; }
    function finish(data) {
      $('#bk-done-when').textContent = data.preferred_time;
      $('#bk-done-design').textContent = data.design || 'To be chosen at your consultation';
      $('#bk-done-name').textContent = data.name.split(' ')[0];
      form.hidden = true; $('#bk-done').hidden = false;
      $('#bk-done').focus();
      track('generate_lead', { value: D.sys ? D.size.sqft * D.sys.lo : 0, currency: 'USD' });
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault(); say('');
      if (!validate()) { return; }
      var f = form.elements, hasDesign = D.sys && (D.chosen || $('[data-designer]'));
      var src = ss('aef_src') || '';
      var data = {
        subject: 'New consultation request: ' + f.name.value.trim(),
        from_name: 'Arizona Epoxy Flooring website',
        name: f.name.value.trim(), phone: f.phone.value.trim(), email: f.email.value.trim(), address: f.address.value.trim(),
        preferred_time: slotLabel(), design: hasDesign ? designLabel() : '', garage: hasDesign ? D.size.label + ' (about ' + D.size.sqft + ' sq ft)' : '',
        estimate: hasDesign ? estimate() : '', notes: f.notes.value.trim(), page: location.href.split('#')[0], source: src
      };
      if (f.company && f.company.value) { finish(data); return; }
      if (C.formKey) {
        btn.disabled = true; var label = btn.textContent; btn.textContent = 'Sending…';
        var body = { access_key: C.formKey, botcheck: '' };
        Object.keys(data).forEach(function (k) { if (data[k]) { body[k] = data[k]; } });
        fetch(C.formUrl || 'https://api.web3forms.com/submit', { method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify(body) })
          .then(function (r) { return r.json(); })
          .then(function (j) { if (j && j.success) { finish(data); } else { throw new Error('rejected'); } })
          .catch(function () {
            say('We could not send your request just now. Please try again' + (C.phone ? ', or call or text us at ' + C.phoneDisplay.replace(/ /g, '\u00a0').replace(/-/g, '\u2011') + '.' : ' in a moment.'), true);
            track('form_error');
          })
          .then(function () { btn.disabled = false; btn.textContent = label; });
      } else if (C.email) {
        var lines = ['Name: ' + data.name, 'Phone: ' + data.phone, data.email ? 'Email: ' + data.email : '', 'Address: ' + data.address, 'Preferred time: ' + data.preferred_time, data.design ? 'Design: ' + data.design : '', data.garage ? 'Garage: ' + data.garage : '', data.notes ? 'Notes: ' + data.notes : ''].filter(Boolean);
        var mail = 'mailto:' + C.email + '?subject=' + encodeURIComponent('Consultation request: ' + data.name) + '&body=' + encodeURIComponent(lines.join('\n'));
        say('Your email app should have opened with your request filled in. Press send to finish.' + (C.phone ? ' If nothing opened, call or text us at ' + C.phoneDisplay.replace(/ /g, '\u00a0').replace(/-/g, '\u2011') + '.' : ''));
        var retry = document.createElement('a');
        retry.href = mail; retry.textContent = 'Open the email again'; retry.style.cssText = 'color:inherit;font-weight:600;text-decoration:underline;margin-left:6px;white-space:nowrap';
        note.appendChild(retry);
        location.href = mail;
        track('generate_lead', { method: 'email' });
      } else {
        say('Online requests are not switched on yet.' + (C.phone ? ' Please call or text us at ' + C.phoneDisplay.replace(/ /g, '\u00a0').replace(/-/g, '\u2011') + '.' : ''), true);
      }
    });
    var again = $('#bk-again');
    if (again) { again.addEventListener('click', function () { $('#bk-done').hidden = true; form.hidden = false; }); }
  })();

  /* ---------- floor guide: instant answers ---------- */
  (function () {
    var log = $('#guide-log'), form = $('#guide-form'), chipHost = $('#guide-chips');
    if (!log || !form) { return; }
    var book = '<a href="#book">book a free consultation</a>';
    var KB = [
      { q: 'What does it cost?', k: ['cost', 'price', 'pricing', 'much', 'expensive', 'quote', 'estimate', 'budget', 'afford'], a: 'Pricing depends on the size of the floor, the system you choose and the condition of the concrete. Solid color starts at $4 per square foot, Signature Flake at $6, Custom Blend at $7 and Designer Metallic at $9. The <a href="#designer">floor designer</a> shows a range for your garage size, and your consultation ends with an exact written price.' },
      { q: 'How long does it take?', k: ['long', 'take', 'days', 'time', 'fast', 'quick', 'schedule', 'install', 'does it take', 'will it take'], a: 'Most garage floors take one to two days: grinding, repairs and base coat first, then the clear topcoat. Metallic floors and slabs that need extra repair can take longer. We give you the schedule in writing with your quote.' },
      { q: 'When can I park on it?', k: ['park', 'drive', 'cure', 'dry', 'walk', 'use', 'ready', 'traffic'], a: 'Plan on walking on the floor the next day and parking on it after two to three days. Cure time changes with the system and the weather, so we confirm exact times at your walkthrough.' },
      { q: 'Will hot tires peel it?', k: ['hot', 'tire', 'tires', 'peel', 'peeling', 'lift', 'pickup', 'delaminate'], a: 'Hot-tire peeling is almost always a preparation problem. We diamond-grind the slab so the coating bonds into the concrete instead of sitting on top of it, and our garage flake warranty covers hot-tire pickup for 5 years.' },
      { q: 'What is the warranty?', k: ['warranty', 'warrant', 'guarantee', 'guaranteed', 'covered', 'coverage'], a: 'Residential garage flake floors carry a 5-year written warranty against peeling, delamination and hot-tire pickup. Solid color floors carry 3 years, and metallic and outdoor floors carry 2. It transfers once to the next homeowner. See the <a href="' + (C.root || '') + 'warranty/">warranty page</a> for details.' },
      { q: 'How do I clean it?', k: ['clean', 'cleaning', 'mop', 'wash', 'maintain', 'maintenance', 'care', 'stain', 'stains', 'oil'], a: 'Sweep or dust-mop as needed and mop with a mild, pH-neutral cleaner. Wipe up oil and chemicals when you notice them, and avoid soap-based cleaners that leave a film. Our <a href="' + (C.root || '') + 'floor-care/">floor care guide</a> has the full routine.' },
      { q: 'Epoxy or polyaspartic?', k: ['epoxy', 'polyaspartic', 'polyurea', 'difference', 'versus', 'vs', 'better', 'yellow', 'yellowing', 'uv', 'sun', 'fade'], a: 'We use both. Epoxy makes a thick, strong base that bonds well to ground concrete. Polyaspartic is the clear topcoat: it resists UV, so it holds its color and gloss where sunlight reaches the floor.' },
      { k: ['color', 'colors', 'colour', 'flake', 'flakes', 'blend', 'finish', 'finishes', 'options', 'metallic', 'sample', 'samples', 'choose', 'pick'], a: 'There are 77 finishes across four systems: 16 flake blends, 45 metallics, 10 accent flakes you can mix in, and 6 solid colors. Try them in the <a href="#designer">floor designer</a>. We bring physical samples to your consultation, and custom blends are available.' },
      { k: ['slip', 'slippery', 'wet', 'grip', 'traction', 'skid'], a: 'Flake floors have natural texture that helps with grip. For smoother finishes and areas that get wet, we can add a traction additive to the topcoat. Tell us at your consultation.' },
      { k: ['crack', 'cracks', 'cracked', 'pit', 'pits', 'pitted', 'spall', 'damage', 'damaged', 'repair', 'old', 'paint', 'painted', 'existing', 'previous', 'failed'], a: 'Cracks and pits are filled and leveled before coating, and that work is part of your written quote. Old paint or a failed coating is removed when we grind the slab. We look at all of it during the consultation.' },
      { k: ['moisture', 'vapor', 'damp', 'water', 'test', 'testing'], a: 'We test the concrete for moisture before we coat. If the reading shows a risk, we tell you and quote the right primer up front rather than hoping for the best.' },
      { k: ['empty', 'move', 'clear', 'stuff', 'belongings', 'storage', 'prepare', 'ready'], a: 'The floor needs to be clear before we arrive. If you need help with large items, mention it when you book and we will plan around it.' },
      { k: ['patio', 'pool', 'deck', 'outdoor', 'outside', 'driveway', 'porch', 'entry'], a: 'Garage floors are our focus. We also coat patios, pool decks and entries with a UV-stable system. Outdoor floors carry a 2-year warranty; ask about yours at the consultation.' },
      { k: ['commercial', 'warehouse', 'shop', 'business', 'restaurant', 'industrial', 'office'], a: 'Right now we focus on homes: garages, workshops, patios and interior floors. For a commercial space, send us a request and we will tell you plainly whether it is a fit.' },
      { k: ['area', 'areas', 'serve', 'service', 'city', 'cities', 'where', 'location', 'near', 'scottsdale', 'mesa', 'gilbert', 'chandler', 'glendale', 'peoria', 'tempe', 'phoenix', 'surprise', 'goodyear'], a: 'We serve the whole Phoenix Valley, including Phoenix, Scottsdale, Paradise Valley, Mesa, Gilbert, Chandler, Tempe, Glendale, Peoria, Surprise, Goodyear, Queen Creek and Cave Creek.' },
      { q: 'How do I book?', k: ['book', 'booking', 'appointment', 'consult', 'consultation', 'visit', 'come', 'meet', 'available', 'availability'], a: 'Pick a day and time in the booking section and send the request. The consultation is free, takes about 20 minutes at your home, and ends with a written quote. You can ' + book + ' now.' },
      { k: ['pay', 'payment', 'deposit', 'finance', 'financing', 'card', 'check', 'cash'], a: 'Payment terms are written on your quote so there are no surprises. Ask about them at your consultation.' },
      { k: ['diy', 'kit', 'myself', 'home depot', 'lowes', 'rustoleum'], a: 'Store kits are thin, water-based coatings applied over acid-etched concrete. A professional floor is ground mechanically, built up in thicker coats and sealed with a UV-stable topcoat, which is why it lasts years longer.' },
      { k: ['last', 'lifespan', 'durable', 'durability', 'years', 'hold', 'it last', 'will it last', 'does it last', 'they last', 'wear out'], a: 'A properly ground and coated floor is built for many years of daily parking. How long depends on the system and how the floor is used. Your written warranty spells out exactly what is covered.' },
      { k: ['smell', 'odor', 'fumes', 'voc', 'safe', 'pets', 'kids', 'dog', 'cat'], a: 'There is some odor while the coating cures, so we keep the garage ventilated and ask that people and pets stay off the floor until it is ready. We go over the details for your system before we start.' }
    ];
    if (C.license) { KB.push({ k: ['license', 'licensed', 'roc', 'insured', 'insurance', 'bonded', 'contractor'], a: 'Yes. We are a licensed Arizona contractor, ROC #' + C.license + (C.insured ? ', and we carry liability insurance.' : '.') }); }
    function add(who, html, isText) { var m = el('div', 'msg ' + who); if (isText) { m.textContent = html; } else { m.innerHTML = html; } log.appendChild(m); log.scrollTop = log.scrollHeight; }
    function stem(w) { return w.length > 4 ? w.replace(/(ing|es|s)$/, '') : w; }
    function answer(text) {
      var low = ' ' + text.toLowerCase().replace(/[^a-z0-9\s]/g, ' ').replace(/\s+/g, ' ') + ' ';
      var words = low.trim().split(' ').map(stem), best = null, bestScore = 0;
      KB.forEach(function (e) {
        var s = 0;
        e.k.forEach(function (k) {
          if (k.indexOf(' ') > -1) { if (low.indexOf(' ' + k + ' ') > -1) { s += 2; } }
          else if (words.indexOf(stem(k)) > -1) { s++; }
        });
        if (s > bestScore) { bestScore = s; best = e; }
      });
      return best ? best.a : 'That one is best answered after seeing your floor. You can ' + book + (C.phone ? ', or call or text us at <a href="tel:' + C.phone + '">' + C.phoneDisplay + '</a>' : '') + ' and we will get you a straight answer.';
    }
    function ask(text) { add('user', text, true); add('bot', answer(text)); track('guide_question'); }
    KB.forEach(function (e) {
      if (!e.q || !chipHost) { return; }
      var b = el('button', 'chip', e.q); b.type = 'button';
      b.addEventListener('click', function () { add('user', e.q, true); add('bot', e.a); track('guide_question'); });
      chipHost.appendChild(b);
    });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var input = $('#guide-input'), q = input.value.trim();
      if (!q) { return; }
      ask(q.slice(0, 300)); input.value = '';
    });
    add('bot', 'Hi. Ask me about cost, timing, colors, durability or care and I will answer right away.');
  })();
})();
