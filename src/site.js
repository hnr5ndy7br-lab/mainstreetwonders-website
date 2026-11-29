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
