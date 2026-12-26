// Screen time calculator. Simple arithmetic in the page: nothing is sent or stored.
(function () {
  "use strict";
  var box = document.getElementById("calc");
  if (!box) return;
  var text = JSON.parse(box.querySelector('script[type="application/json"]').textContent);
  var lang = box.getAttribute("data-lang");
  var hours = document.getElementById("c-hours"), age = document.getElementById("c-age"), cut = document.getElementById("c-cut");
  var AWAKE = 16, UNTIL = 80;
  function num(n, digits) { return n.toLocaleString(lang, { maximumFractionDigits: digits || 0 }); }
  function fill(s, v) { return s.replace(/\{(\w+)\}/g, function (_, k) { return v[k]; }); }
  function span(min) {
    var h = Math.floor(min / 60), m = min % 60;
    return fill(!h ? text.m : m ? text.hm : text.h, { h: num(h), m: num(m) });
  }
  function put(name, s) { box.querySelector('[data-out="' + name + '"]').textContent = s; }
  function set(input, id, s) {
    document.getElementById(id).textContent = s;
    input.setAttribute("aria-valuetext", s);
    input.style.setProperty("--at", 100 * (input.value - input.min) / (input.max - input.min) + "%");
  }
  function update() {
    var min = +hours.value, less = Math.min(+cut.value, min), years = UNTIL - age.value;
    set(hours, "o-hours", span(min));
    set(age, "o-age", num(+age.value));
    set(cut, "o-cut", span(less));
    var days = min * 365 / 60 / 24;
    put("days", num(days));
    put("week", span(min * 7));
    put("awake", fill(text.percent, { n: num(100 * min / 60 / AWAKE) }));
    put("life", fill(text.years, { n: num(days * years / 365, 1) }));
    put("back", fill(text.hours, { n: num(less * 365 / 60) }));
    box.querySelector(".water").style.height = Math.min(100, 100 * min / 60 / AWAKE) + "%";
  }
  box.addEventListener("input", update);
  update();
})();
