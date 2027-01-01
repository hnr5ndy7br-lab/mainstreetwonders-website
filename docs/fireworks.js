/* New Year fireworks (28 Dec to 9 Jan), loaded by site.js only on those days.
   Every star flies out of the shell, is braked by the air, falls and burns out, and leaves a trail, like in a long exposure.
   fireworks(canvas, { width, height, scale, focus, area(), colors, size, full, every, most, mask, light })
     full     radius from which one burns at full strength (smaller ones are further away and fainter)
     area()   the places where one may go off, in canvas units: [{ x0, x1, y0, y1, r0, r1 }]
     mask     picture that is see-through where there is sky (fireworks stay behind everything else)
     light    picture of how the room lights up, laid on while one is burning */
(function () {
  'use strict';
  var KINDS = {
    gold:  { a: [255, 226, 170], b: [255, 168, 70],  c: [226, 104, 28],  n: 170, life: 3.3, tail: .66, drop: .15, sparks: 1 },
    white: { a: [255, 246, 226], b: [255, 226, 176], c: [214, 158, 92],  n: 140, life: 2.8, tail: .50, drop: .11, sparks: 1 },
    blue:  { a: [214, 236, 255], b: [96, 168, 255],  c: [44, 92, 224],   n: 130, life: 2.5, tail: .42, drop: .08 },
    rose:  { a: [255, 226, 214], b: [255, 86, 128],  c: [206, 30, 84],   n: 120, life: 2.4, tail: .42, drop: .08 },
    red:   { a: [255, 222, 190], b: [255, 78, 62],   c: [196, 26, 30],   n: 120, life: 2.4, tail: .42, drop: .08 }
  };
  var DRAG = 4, END = 1 - Math.exp(-DRAG), rnd = function (a, b) { return a + Math.random() * (b - a); };
  var ease = function (x, a, b) { var q = Math.min(1, Math.max(0, (x - a) / (b - a))); return q * q * (3 - 2 * q); };
  var mix = function (p, q, t) { return [0, 1, 2].map(function (i) { return Math.round(p[i] + (q[i] - p[i]) * t); }); };
  var rgba = function (c, a) { return 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',' + a.toFixed(3) + ')'; };

  function shell(kind, x, y, r, t0, floor) {
    var K = KINDS[kind], stars = [], n = Math.round(K.n * Math.min(1, .35 + r / 100)), turn = rnd(0, 6.28);
    for (var i = 0; i < n; i++) {
      var z = 1 - 2 * (i + .5) / n, a = turn + Math.PI * (1 + Math.sqrt(5)) * i, s = Math.sqrt(1 - z * z);
      var dx = s * Math.cos(a) + rnd(-.07, .07), dy = z + rnd(-.07, .07);
      stars.push({ x: dx, y: dy, v: r * rnd(.90, 1.06), g: i % 3, l: rnd(.90, 1.08), side: Math.sqrt(Math.max(0, 1 - dx * dx)) });
    }
    return { k: K, x: x, y: y, r: r, stars: stars, t0: t0, rise: rnd(.55, .8), from: floor, lean: rnd(-.12, .12) * r, wind: rnd(-.05, .05) };
  }
  function place(s, p, T) {
    var f = (1 - Math.exp(-DRAG * T)) / END;
    return [s.x + p.x * p.v * f + s.wind * s.r * T, s.y + p.y * p.v * f + s.k.drop * s.r * Math.pow(T, 2.1) * (.3 + .7 * p.side)];
  }

  window.fireworks = function (canvas, o) {
    var W = canvas.width = Math.round(o.width * (o.scale || 1)), H = canvas.height = Math.round(o.height * (o.scale || 1)), k = o.scale || 1;
    var ctx = canvas.getContext('2d'), sky = document.createElement('canvas'), c = sky.getContext('2d'), soft = document.createElement('canvas'), q = soft.getContext('2d');
    var w = sky.width = Math.round(W * (o.focus || 1)), h_ = sky.height = Math.round(H * (o.focus || 1)), f = k * (o.focus || 1);      // focus < 1: drawn smaller and laid on larger, soft like the background of a photo
    soft.width = Math.ceil(W / 6); soft.height = Math.ceil(H / 6);
    var live = [], next = .2, last = -1, colour = 0, seen = true, run = 0, drawn = 0, clock = 0, before = 0, tint = {}, still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

    function lit(col) {                                                            // the room's light in the colour of this firework
      if (!o.light) return null;
      var id = col.join(); if (tint[id]) return tint[id];
      var t = document.createElement('canvas'); t.width = o.light.naturalWidth; t.height = o.light.naturalHeight; var x = t.getContext('2d');
      x.drawImage(o.light, 0, 0, t.width, t.height); x.globalCompositeOperation = 'multiply'; x.fillStyle = rgba(col, 1); x.fillRect(0, 0, t.width, t.height);
      return (tint[id] = t);
    }
    function add(t) {
      var places = o.area(); if (!places.length) return;
      var free = places.filter(function (p, i) { return i !== last && !live.some(function (s) { return s.x > p.x0 - p.r1 && s.x < p.x1 + p.r1; }); });      // not where one is still burning
      if (!free.length) { if (live.length > 1) return; free = places; }
      var a = free[Math.floor(Math.random() * free.length)]; last = places.indexOf(a);
      var r = rnd(a.r0, a.r1), kind = o.colors[colour++ % o.colors.length];
      live.push(shell(kind, rnd(a.x0, a.x1), rnd(a.y0, a.y1), r, t, a.floor || o.height));
    }
    function draw(s, t) {
      var age = t - s.t0, K = s.k, near = Math.min(1, s.r / (o.full || 60)), g = (o.size || 1) * (.55 + .45 * near);
      if (age < s.rise) {                                                          // on its way up: a faint spark with a short tail
        var u = function (v) { var e = 1 - Math.pow(1 - v, 1.9); return [s.x + s.lean * (1 - v), s.from + (s.y - s.from) * e]; }, v = age / s.rise;
        for (var j = 0; j < 5; j++) {
          var p0 = u(Math.max(0, v - j * .035)), p1 = u(Math.max(0, v - (j + 1) * .035)); c.strokeStyle = rgba([255, 190, 110], .30 * (1 - j / 5) * (1 - .6 * ease(v, .7, 1)));
          c.lineWidth = 1.1 * g; c.beginPath(); c.moveTo(p0[0], p0[1]); c.lineTo(p1[0], p1[1]); c.stroke();
        }
        return 0;
      }
      var T = (age - s.rise) / K.life; if (T > 1.1) { s.done = true; return 0; }
      var flash = Math.exp(-Math.pow((age - s.rise) / .11, 2)), N = 12;
      if (flash > .02) {                                                           // the burst itself
        var h = c.createRadialGradient(s.x, s.y, 0, s.x, s.y, s.r * .55); h.addColorStop(0, rgba(K.a, .7 * flash)); h.addColorStop(.25, rgba(K.b, .30 * flash)); h.addColorStop(1, rgba(K.b, 0));
        c.fillStyle = h; c.fillRect(s.x - s.r, s.y - s.r, 2 * s.r, 2 * s.r);
      }
      var out = (1 - ease(T, .55, 1.05)) * Math.min(1, .22 + 1.15 * (1 - Math.exp(-DRAG * T)) / END) * (.35 + .65 * near);      // close together at first: each one fainter, or the heart burns out white
      for (var b = 0; b < 3; b++) for (var i = 0; i < N; i++) {                    // three brightnesses, twelve pieces of trail
        var back0 = K.tail * i / N, back1 = K.tail * (i + 1.15) / N, fade = Math.pow(1 - i / N, 1.15), col = i < 2 && T < .5 ? mix(K.a, K.b, ease(T, .05, .4)) : mix(K.b, K.c, Math.min(1, ease(T, .25, .9) + .7 * i / N));
        c.strokeStyle = rgba(col, [1, .74, .5][b] * fade * out * ease(T, 0, .04) * (i < 2 ? 1 : .58)); c.lineWidth = (i < 2 ? 2.1 : 1.6) * g * (1 - .3 * i / N); c.beginPath();
        for (var m = b; m < s.stars.length; m += 3) {
          var p = s.stars[m], t1 = T * p.l - back0 * Math.min(1, T * 3), t2 = T * p.l - back1 * Math.min(1, T * 3); if (t1 <= 0) continue;
          var A = place(s, p, t1), B = place(s, p, Math.max(0, t2)); c.moveTo(A[0], A[1]); c.lineTo(B[0], B[1]);
        }
        c.stroke();
      }
      if (K.sparks && T > .45) {                                                   // the last sparks glitter
        c.fillStyle = rgba(K.a, .9 * (1 - ease(T, .85, 1.1))); c.beginPath();
        s.stars.forEach(function (p) { if (Math.random() < .16) { var S = place(s, p, T * p.l - Math.random() * K.tail * .7), w = 1.15 * g; c.moveTo(S[0] + w, S[1]); c.arc(S[0], S[1], w, 0, 6.3); } }); c.fill();
      }
      return .55 * flash + .45 * ease(T, 0, .06) * (1 - ease(T, .30, .95));
    }
    function paint(t) {
      c.setTransform(1, 0, 0, 1, 0, 0); c.globalCompositeOperation = 'source-over'; c.clearRect(0, 0, w, h_); c.setTransform(f, 0, 0, f, 0, 0); c.globalCompositeOperation = 'lighter'; c.lineCap = 'round';
      var glow = live.map(function (s) { return [s, draw(s, t)]; });
      q.globalCompositeOperation = 'source-over'; q.clearRect(0, 0, soft.width, soft.height); q.drawImage(sky, 0, 0, soft.width, soft.height);
      c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = .5; c.imageSmoothingQuality = 'high'; c.drawImage(soft, 0, 0, w, h_); c.globalAlpha = 1;
      ctx.globalCompositeOperation = 'source-over'; ctx.imageSmoothingQuality = 'high'; ctx.clearRect(0, 0, W, H); ctx.drawImage(sky, 0, 0, W, H);
      if (o.mask) { ctx.globalCompositeOperation = 'destination-in'; ctx.drawImage(o.mask, 0, 0, W, H); }
      if (o.light) { ctx.globalCompositeOperation = 'lighter'; glow.forEach(function (g) { if (g[1] > .01) { ctx.globalAlpha = Math.min(1, g[1] * g[0].r / 62); ctx.drawImage(lit(g[0].k.b), 0, 0, W, H); } }); ctx.globalAlpha = 1; }
      live = live.filter(function (s) { return !s.done; });
    }
    function tick(now) {
      run = requestAnimationFrame(tick); if (now - drawn < 30) return;                                  // about 30 pictures a second is plenty
      clock += Math.min(.1, (now - (before || now)) / 1000); before = drawn = now;
      if (clock >= next) { if (live.length < (o.most || 3)) add(clock); next = clock + rnd(o.every[0], o.every[1]); }
      paint(clock);
    }
    function go() { var on = seen && !document.hidden; if (on && !run) { before = 0; run = requestAnimationFrame(tick); } else if (!on && run) { cancelAnimationFrame(run); run = 0; } }

    if (still) {                                                                   // no movement wanted: one quiet picture
      o.area().slice(0, 3).forEach(function (a, i) { var s = shell(o.colors[i % o.colors.length], (a.x0 + a.x1) / 2, (a.y0 + a.y1) / 2, (a.r0 + a.r1) / 2, 0, o.height); s.t0 = -s.rise - s.k.life * .5; live.push(s); }); paint(0); return;
    }
    if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { seen = e[e.length - 1].isIntersecting && canvas.isConnected; go(); }).observe(canvas);
    document.addEventListener('visibilitychange', go); go();
    return { stop: function () { seen = false; go(); document.removeEventListener('visibilitychange', go); } };
  };
})();
