// Product gallery: thumbnails swap the main photo.
document.querySelectorAll('.gallery').forEach(function (g) {
  var main = g.querySelector('.js-main');
  var box = g.querySelector('.gallery-main');
  g.querySelectorAll('.thumb').forEach(function (t) {
    t.addEventListener('click', function () {
      main.srcset = t.dataset.srcset;
      main.src = t.dataset.src;
      main.alt = t.dataset.alt;
      g.querySelectorAll('.thumb').forEach(function (o) { o.classList.toggle('is-active', o === t); });
    });
  });
});

// Sale: when its end time passes, show regular prices without waiting for the next rebuild.
(function () {
  var ends = document.body.getAttribute('data-sale-ends');
  if (!ends || Date.now() < Date.parse(ends)) return;
  document.querySelectorAll('.sale-on').forEach(function (el) { el.hidden = true; el.style.display = 'none'; });
  document.querySelectorAll('.sale-off').forEach(function (el) { el.hidden = false; });
})();

// Promo code or sale pop-up: hide it once it ends; show the pop-up once per visitor, after a few seconds or some scrolling.
(function () {
  var ends = document.body.getAttribute('data-promo-ends') || document.body.getAttribute('data-sale-ends');
  var code = document.body.getAttribute('data-promo-code');
  if (!ends) return;
  if (Date.now() >= Date.parse(ends)) {
    document.querySelectorAll('.promo-on, .promo-pop').forEach(function (el) { el.remove(); });
    return;
  }
  var dlg = document.getElementById('promo-pop');
  if (!dlg || typeof dlg.showModal !== 'function') return;
  var key = 'msw-promo-seen-' + dlg.getAttribute('data-key');
  var seen = false;
  try { seen = localStorage.getItem(key) === '1'; } catch (err) {}
  function close() { dlg.close(); }
  dlg.querySelectorAll('[data-promo-close]').forEach(function (b) { b.addEventListener('click', close); });
  dlg.addEventListener('click', function (ev) { if (ev.target === dlg) close(); });   // click on the backdrop
  var copy = dlg.querySelector('.promo-copy');
  if (copy) copy.addEventListener('click', function () {
    function done() { copy.textContent = 'Copied'; setTimeout(function () { copy.textContent = 'Copy'; }, 2000); }
    if (navigator.clipboard) navigator.clipboard.writeText(code).then(done, function () {});
    else { var r = document.createRange(); r.selectNodeContents(dlg.querySelector('.promo-code span'));
           var s = getSelection(); s.removeAllRanges(); s.addRange(r); document.execCommand('copy'); done(); }
  });
  if (seen) return;
  var shown = false;
  function show() {
    if (shown) return;
    if ([].some.call(document.querySelectorAll('video'), function (v) { return !v.paused; })) { setTimeout(show, 4000); return; }   // never over a film
    shown = true;
    window.removeEventListener('scroll', onScroll);
    try { localStorage.setItem(key, '1'); } catch (err) {}
    dlg.showModal();
    if (window.umami) umami.track('Promo popup shown');
  }
  function onScroll() { if (window.scrollY > window.innerHeight * 0.6) show(); }
  window.addEventListener('scroll', onScroll, { passive: true });
  setTimeout(show, 6000);
})();

// Seasonal decor on the visitor's own date (same rule as build.py): Christmas 1-27 Dec, New Year 28 Dec - 9 Jan.
(function () {
  var d = new Date(), m = d.getMonth() + 1, day = d.getDate();
  var s = (m === 12 && day <= 27) ? 'xmas' : ((m === 12 && day >= 28) || (m === 1 && day <= 9)) ? 'newyear' : '';
  document.body.classList.remove('xmas', 'newyear');
  if (s) document.body.classList.add(s);

  // New Year: fireworks outside the window of the home picture, behind its frame and the lamps (fireworks.js).
  var photo = s === 'newyear' && document.querySelector('.hero-photo'), me = document.querySelector('script[src*="site.js"]');
  if (!photo) return;
  function load(src) { return new Promise(function (ok, no) { var i = new Image(); i.onload = function () { ok(i); }; i.onerror = no; i.src = src; }); }
  function start() {
    var v = (me && me.src.split('?')[1]) || '', code = document.createElement('script');
    code.src = '/fireworks.js?' + v;
    code.onload = function () {
      Promise.all([load('/img/ny-sky.webp?' + v), load('/img/ny-light.webp?' + v)]).then(function (pics) {
        var c = document.createElement('canvas'); c.setAttribute('aria-hidden', 'true'); photo.appendChild(c);
        window.fireworks(c, {
          width: 1200, height: 600, scale: innerWidth < 700 ? .8 : 1, focus: .62, mask: pics[0], light: pics[1],
          colors: ['gold', 'blue', 'white', 'rose', 'gold', 'blue', 'rose'], every: [.9, 1.8], most: 3,
          area: function () {                                                      // the panes, small ones left and right of the moon; the picture is cut at the top on some screens
            var b = photo.getBoundingClientRect(), top = Math.max(0, 600 - b.height / Math.max(b.width / 1200, b.height / 600));
            return [{ x0: 365, x1: 425, r0: 56, r1: 72 }, { x0: 570, x1: 635, r0: 66, r1: 86 }, { x0: 744, x1: 750, y: 120, r0: 28, r1: 34 },
                    { x0: 365, x1: 425, r0: 50, r1: 66 }, { x0: 570, x1: 635, r0: 58, r1: 78 }, { x0: 884, x1: 890, r0: 28, r1: 36 }].map(function (p) {
              p.y0 = top + Math.min(78, p.r1 + 4); p.y1 = Math.max(p.y0, 98); if (p.y) p.y0 = p.y1 = p.y; p.floor = 168; return p;
            });
          }
        });
      }).catch(function () {});
    };
    document.head.appendChild(code);
  }
  if (document.readyState === 'complete') start(); else window.addEventListener('load', start);
})();

// Films. Things with a date show on the visitor's own date (same rule as build.py), so a film is there from the
// first minute of its day. The home page shows the newest film, and from data-rotate on a different one every day.
(function () {
  var d = new Date();
  var today = d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2);
  document.querySelectorAll('[data-from], [data-until]').forEach(function (el) {
    var from = el.dataset.from, until = el.dataset.until;
    el.hidden = !!((from && today < from) || (until && today > until));
  });
  var gone = document.querySelector('[data-gone]');   // a page that is over leads to the films page
  if (gone && today > gone.dataset.gone) { location.replace('/films/'); return; }
  var home = document.querySelector('.films-home');
  if (home) {
    var all = [].slice.call(home.querySelectorAll('.film-day'));
    var out = all.filter(function (x) { return x.dataset.date <= today; });
    var pick = out[out.length - 1] || all[0];
    if (out.length >= +home.dataset.films && today >= home.dataset.rotate) {
      pick = out[Math.round((Date.parse(today) - Date.parse(home.dataset.rotate)) / 864e5) % out.length];
    }
    all.forEach(function (x) { x.hidden = x !== pick; });
  }
  var cells = [].filter.call(document.querySelectorAll('.films .film'), function (x) { return !x.hidden; });
  cells.forEach(function (x, i) { x.classList.toggle('is-wide', i === cells.length - 1 && cells.length % 2 === 1); });

  // The film is fetched only when somebody presses play: upright on a phone, wide everywhere else.
  var phone = window.matchMedia('(max-width: 640px)').matches;
  document.querySelectorAll('.film-poster').forEach(function (b) {
    b.addEventListener('click', function () {
      var v = document.createElement('video');
      v.className = 'film-video';
      v.controls = true; v.playsInline = true; v.autoplay = true;
      v.setAttribute('aria-label', b.dataset.umamiEventProduct + ', a short film');
      v.src = '/video/' + b.dataset.film + (window.matchMedia('(max-width: 640px)').matches ? '-upright' : '') + '.mp4';
      b.replaceWith(v);
      v.focus({ preventScroll: true });
      var r = v.getBoundingClientRect();
      if (r.top < 70 || r.bottom > window.innerHeight) v.scrollIntoView({ block: 'center', behavior: 'smooth' });
      var p = v.play(); if (p) p.catch(function () {});
    });
  });
  if (phone) document.querySelectorAll('video[data-upright]').forEach(function (v) { v.poster = v.dataset.uprightPoster; v.src = v.dataset.upright; });
  document.addEventListener('play', function (ev) {   // one film at a time
    document.querySelectorAll('video').forEach(function (v) { if (v !== ev.target) v.pause(); });
  }, true);
})();

// Visit counting for the shop's stats page in The Main Street News editor: no cookies, no IP
// addresses, nothing personal. A page view, and which Etsy or Instagram button was pressed.
// Open any page with ?notrack once to leave your own visits out on that device.
(function () {
  try {
    if (/[?&]notrack\b/.test(location.search)) localStorage.setItem('msw-notrack', '1');
    if (localStorage.getItem('msw-notrack') || location.hostname.indexOf('mainstreetwonders.com') < 0) return;
  } catch (e) {}
  var HIT = 'https://themainstreetnews.com/api/msw-hit';
  function send(o) {
    var body = JSON.stringify(o);
    try { if (navigator.sendBeacon && navigator.sendBeacon(HIT, new Blob([body], { type: 'text/plain' }))) return; } catch (e) {}
    try { fetch(HIT, { method: 'POST', body: body, keepalive: true, mode: 'no-cors' }); } catch (e) {}
  }
  var utm = (location.search.match(/[?&]utm_source=([^&#]+)/) || [])[1];
  send({ k: 'view', p: location.pathname, r: document.referrer, u: utm ? decodeURIComponent(utm) : '' });
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest && ev.target.closest('a[href], [data-umami-event]');
    if (!a) return;
    var label = a.getAttribute('data-umami-event');
    var what = a.getAttribute('data-umami-event-product') || a.getAttribute('data-umami-event-from');
    if (!label) {
      if (!a.host || a.host === location.host || !/^https?:/.test(a.href)) return;
      label = a.host.replace(/^www\./, '');
    }
    send({ k: 'out', p: location.pathname, v: label + (what ? ' · ' + what : '') });
  }, true);
})();

// Review carousels: arrows scroll one view; they disable at the ends and hide when everything fits.
document.querySelectorAll('.carousel').forEach(function (c) {
  var track = c.querySelector('.carousel-track');
  var nav = c.querySelector('.carousel-nav');
  var btns = c.querySelectorAll('.carousel-btn');
  function update() {
    var max = track.scrollWidth - track.clientWidth;
    nav.hidden = max <= 2;
    btns[0].disabled = track.scrollLeft <= 2;
    btns[1].disabled = track.scrollLeft >= max - 2;
  }
  btns.forEach(function (b) {
    b.addEventListener('click', function () {
      var card = track.firstElementChild;
      var step = card ? card.getBoundingClientRect().width + parseFloat(getComputedStyle(track).columnGap || 0) : track.clientWidth;
      var per = Math.max(1, Math.round(track.clientWidth / step));
      track.scrollBy({ left: b.dataset.dir * step * per, behavior: 'smooth' });
    });
  });
  track.addEventListener('scroll', update, { passive: true });
  window.addEventListener('resize', update);
  update();
});

// Home page reviews move on by themselves (one card every few seconds, back to the start at the end).
// They pause while the mouse is over them, while being touched or focused, and when off screen or the tab is hidden.
document.querySelectorAll('.carousel[data-autoplay]').forEach(function (c) {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var track = c.querySelector('.carousel-track');
  var every = parseInt(c.dataset.autoplay, 10) || 5000;
  var hover = false, visible = false, timer = null;
  function step() {
    var card = track.firstElementChild;
    if (!card) return;
    var max = track.scrollWidth - track.clientWidth;
    if (max <= 2) return;
    if (track.scrollLeft >= max - 2) track.scrollTo({ left: 0, behavior: 'smooth' });
    else track.scrollBy({ left: card.getBoundingClientRect().width + parseFloat(getComputedStyle(track).columnGap || 0), behavior: 'smooth' });
  }
  function restart() {
    clearInterval(timer); timer = null;
    if (visible && !hover && !document.hidden) timer = setInterval(step, every);
  }
  c.addEventListener('mouseenter', function () { hover = true; restart(); });
  c.addEventListener('mouseleave', function () { hover = false; restart(); });
  c.addEventListener('focusin', function () { hover = true; restart(); });
  c.addEventListener('focusout', function () { hover = false; restart(); });
  track.addEventListener('touchstart', restart, { passive: true });     // a swipe starts the wait again
  c.querySelectorAll('.carousel-btn').forEach(function (b) { b.addEventListener('click', restart); });
  document.addEventListener('visibilitychange', restart);
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) { visible = es[0].isIntersecting; restart(); }, { threshold: 0.3 }).observe(c);
  } else { visible = true; restart(); }
});
