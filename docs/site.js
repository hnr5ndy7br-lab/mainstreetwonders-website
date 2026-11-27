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
