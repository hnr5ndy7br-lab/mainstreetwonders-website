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

// Promo code: hide it all once it ends; show the pop-up once per visitor, after a few seconds or some scrolling.
(function () {
  var ends = document.body.getAttribute('data-promo-ends');
  var code = document.body.getAttribute('data-promo-code');
  if (!ends) return;
  if (Date.now() >= Date.parse(ends)) {
    document.querySelectorAll('.promo-on, .promo-pop').forEach(function (el) { el.remove(); });
    return;
  }
  var dlg = document.getElementById('promo-pop');
  if (!dlg || typeof dlg.showModal !== 'function') return;
  var key = 'msw-promo-seen-' + code;
  var seen = false;
  try { seen = localStorage.getItem(key) === '1'; } catch (err) {}
  function close() { dlg.close(); }
  dlg.querySelectorAll('[data-promo-close]').forEach(function (b) { b.addEventListener('click', close); });
  dlg.addEventListener('click', function (ev) { if (ev.target === dlg) close(); });   // click on the backdrop
  var copy = dlg.querySelector('.promo-copy');
  copy.addEventListener('click', function () {
    function done() { copy.textContent = 'Copied'; setTimeout(function () { copy.textContent = 'Copy'; }, 2000); }
    if (navigator.clipboard) navigator.clipboard.writeText(code).then(done, function () {});
    else { var r = document.createRange(); r.selectNodeContents(dlg.querySelector('.promo-code span'));
           var s = getSelection(); s.removeAllRanges(); s.addRange(r); document.execCommand('copy'); done(); }
  });
  if (seen) return;
  var shown = false;
  function show() {
    if (shown) return; shown = true;
    window.removeEventListener('scroll', onScroll);
    try { localStorage.setItem(key, '1'); } catch (err) {}
    dlg.showModal();
    if (window.umami) umami.track('Promo popup shown');
  }
  function onScroll() { if (window.scrollY > window.innerHeight * 0.6) show(); }
  window.addEventListener('scroll', onScroll, { passive: true });
  setTimeout(show, 6000);
})();

// Seasonal decor on the visitor's own date (same rule as build.py): Christmas 1-25 Dec, New Year 28 Dec - 10 Jan.
(function () {
  var d = new Date(), m = d.getMonth() + 1, day = d.getDate();
  var s = (m === 12 && day <= 25) ? 'xmas' : ((m === 12 && day >= 28) || (m === 1 && day <= 10)) ? 'newyear' : '';
  document.body.classList.remove('xmas', 'newyear');
  if (s) document.body.classList.add(s);
})();
