// Stilltide: the water calms as you scroll. Choppy at the top of the page, mirror-still at the bottom.
(function () {
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var calm = 0; // 0 = choppy, 1 = still

  function readCalm() {
    var max = document.documentElement.scrollHeight - window.innerHeight;
    calm = max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0;
  }

  function Tide(canvas, opts) {
    this.c = canvas;
    this.x = canvas.getContext("2d");
    this.horizon = opts.horizon; // fraction of height
    this.moonX = opts.moonX;     // fraction of width
    this.bias = opts.bias || 0;  // extra calm for this scene
    this.moonUp = opts.moonUp;   // px above the horizon
    this.visible = true;
    this.resize();
  }
  Tide.prototype.resize = function () {
    var r = this.c.getBoundingClientRect();
    var d = Math.min(window.devicePixelRatio || 1, 2);
    this.w = r.width; this.h = r.height;
    this.c.width = Math.round(r.width * d); this.c.height = Math.round(r.height * d);
    this.x.setTransform(d, 0, 0, d, 0, 0);
  };
  Tide.prototype.draw = function (t) {
    var x = this.x, w = this.w, h = this.h;
    var k = Math.min(1, calm * 1.15 + this.bias);      // stillness 0..1
    var chop = Math.pow(1 - k, 1.4);                     // 1 = rough water
    var hy = h * this.horizon;
    var mx = w * this.moonX, my = hy - Math.min(h * 0.16, this.moonUp);
    x.clearRect(0, 0, w, h);

    // moon glow
    var g = x.createRadialGradient(mx, my, 0, mx, my, 160);
    g.addColorStop(0, "rgba(127,209,185,.22)"); g.addColorStop(1, "rgba(127,209,185,0)");
    x.fillStyle = g; x.fillRect(mx - 170, my - 170, 340, 340);
    x.save(); x.beginPath(); x.arc(mx, my, 15, 0, Math.PI * 2); x.clip(); // crescent: disc minus offset disc
    x.beginPath(); x.rect(mx - 16, my - 16, 32, 32); x.arc(mx + 7, my - 4, 13, 0, Math.PI * 2, true);
    x.fillStyle = "#CFEFE4"; x.fill("evenodd"); x.restore();

    // water lines, closer together near the horizon (perspective)
    var lines = 34, speed = 0.00055 + chop * 0.0016;
    for (var i = 0; i < lines; i++) {
      var p = i / (lines - 1);                 // 0 at horizon, 1 at front
      var y0 = hy + Math.pow(p, 1.7) * (h - hy + 10);
      var amp = (0.4 + p * 1.6) * (0.6 + chop * 15);
      var freq = (0.006 + (1 - p) * 0.014);
      var alpha = 0.08 + (1 - p) * 0.24 + k * 0.08;
      x.strokeStyle = "rgba(127,209,185," + alpha.toFixed(3) + ")";
      x.lineWidth = 0.6 + p * 0.9;
      x.beginPath();
      for (var px = -10; px <= w + 10; px += 8) {
        var yy = y0
          + Math.sin(px * freq + t * speed * (1 + i * 0.04) + i) * amp
          + Math.sin(px * freq * 2.3 - t * speed * 1.7 + i * 2.1) * amp * 0.45 * chop;
        px === -10 ? x.moveTo(px, yy) : x.lineTo(px, yy);
      }
      x.stroke();
    }

    // moon reflection: broken dashes when rough, one clean column when still
    var segs = 22;
    for (var j = 0; j < segs; j++) {
      var q = j / segs;
      var ry = hy + 6 + q * (h - hy) * 0.8;
      var spread = (1 - k) * (10 + q * 70);
      var wob = Math.sin(t * 0.002 + j * 1.7) * spread;
      var len = (6 + q * 26) * (0.35 + k * 0.65);
      var a = (0.55 - q * 0.45) * (0.45 + k * 0.55);
      x.strokeStyle = "rgba(207,239,228," + a.toFixed(3) + ")";
      x.lineWidth = 1.4 + q * 2.2;
      x.beginPath(); x.moveTo(mx + wob - len, ry); x.lineTo(mx + wob + len, ry); x.stroke();
    }
  };

  var scenes = [];
  document.querySelectorAll("canvas[data-tide]").forEach(function (c) {
    var s = new Tide(c, {
      horizon: parseFloat(c.dataset.horizon || "0.68"),
      moonX: parseFloat(c.dataset.moon || "0.72"),
      bias: parseFloat(c.dataset.bias || "0"),
      moonUp: parseFloat(c.dataset.moonup || "120")
    });
    scenes.push(s);
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (e) { s.visible = e[0].isIntersecting; }).observe(c);
    }
  });

  window.addEventListener("resize", function () { scenes.forEach(function (s) { s.resize(); }); readCalm(); });
  window.addEventListener("scroll", readCalm, { passive: true });
  readCalm();

  if (reduce) {
    calm = 1; scenes.forEach(function (s) { s.draw(0); });
    window.addEventListener("resize", function () { scenes.forEach(function (s) { s.draw(0); }); });
  } else {
    (function loop(t) {
      scenes.forEach(function (s) { if (s.visible) s.draw(t); });
      requestAnimationFrame(loop);
    })(0);
  }

  // How it works: swap the phone screen as each step reaches the middle of the screen
  var steps = document.querySelectorAll(".steps li");
  var img = document.querySelector(".stick .phone img");
  if (steps.length && img && "IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        steps.forEach(function (li) { li.classList.toggle("on", li === en.target); });
        var src = en.target.dataset.screen;
        if (img.getAttribute("src") !== src) {
          img.style.opacity = 0;
          setTimeout(function () { img.src = src; img.alt = en.target.dataset.alt; img.style.opacity = 1; }, reduce ? 0 : 220);
        }
      });
    }, { rootMargin: "-45% 0px -45% 0px" });
    steps.forEach(function (li) { io.observe(li); });
  }

  // Step-down bars grow once when they come into view
  var bars = document.querySelector(".bars");
  if (bars && !reduce && "IntersectionObserver" in window) {
    var kids = bars.querySelectorAll("div");
    kids.forEach(function (b) { b.style.transform = "scaleY(0)"; });
    new IntersectionObserver(function (e, o) {
      if (!e[0].isIntersecting) return;
      kids.forEach(function (b, i) {
        b.style.transition = "transform .9s cubic-bezier(.2,.8,.2,1) " + (i * 0.07) + "s";
        b.style.transform = "scaleY(1)";
      });
      o.disconnect();
    }, { threshold: 0.4 }).observe(bars);
  }
})();
