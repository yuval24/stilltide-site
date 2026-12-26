// Focus timer. Counts how often you leave the page while it runs. Nothing is sent or stored.
(function () {
  "use strict";
  var box = document.getElementById("timer");
  if (!box) return;
  var text = JSON.parse(box.querySelector('script[type="application/json"]').textContent);
  var timeEl = box.querySelector('[data-out="time"]'), noteEl = box.querySelector('[data-out="note"]');
  var water = box.querySelector(".water"), say = box.querySelector(".say");
  var start = box.querySelector('[data-do="start"]'), reset = box.querySelector('[data-do="reset"]');
  var picks = box.querySelector(".picks"), sound = box.querySelector('[data-in="sound"]');
  var title = document.title, total = 0, left = 0, endAt = 0, switches = 0, tick = null, done = false, audio = null, lock = null;

  function fill(s, v) { return s.replace(/\{(\w+)\}/g, function (_, k) { return v[k]; }); }
  function chosen() { return +box.querySelector('input[name="len"]:checked').value; }
  function clock(ms) { var s = Math.ceil(ms / 1000); return Math.floor(s / 60) + ":" + ("0" + s % 60).slice(-2); }
  function draw() {
    timeEl.textContent = clock(left);
    water.style.height = (total ? 100 * (1 - left / total) : 0) + "%";
    document.title = tick ? clock(left) + " · " + title : title;
  }
  function count() { noteEl.textContent = switches ? fill(switches === 1 ? text.one : text.many, { n: switches }) : text.none; }
  function awake(on) {           // keep the screen on while the timer runs, where the browser allows it
    if (on && navigator.wakeLock) navigator.wakeLock.request("screen").then(function (l) { if (tick) lock = l; else l.release(); }, function () {});
    if (!on && lock) { lock.release(); lock = null; }
  }
  function idle() {
    clearInterval(tick); tick = null; done = false; switches = 0;
    total = left = chosen() * 60000;
    start.textContent = text.start; reset.hidden = true; picks.disabled = false;
    noteEl.textContent = text.ready; say.textContent = "";
    awake(false); draw();
  }
  function chime() {
    if (!sound.checked || !audio) return;
    [0, 0.5].forEach(function (at, i) {
      var o = audio.createOscillator(), g = audio.createGain(), t = audio.currentTime + at;
      o.frequency.value = i ? 660 : 528; o.connect(g); g.connect(audio.destination);
      g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.25, t + 0.04); g.gain.exponentialRampToValueAtTime(0.0001, t + 1.6);
      o.start(t); o.stop(t + 1.7);
    });
  }
  function finish() {
    clearInterval(tick); tick = null; left = 0; done = true;
    var msg = switches ? fill(switches === 1 ? text.done_one : text.done_many, { n: switches }) : text.done_clean;
    noteEl.textContent = msg; say.textContent = msg;
    start.textContent = text.again; reset.hidden = true; picks.disabled = false;
    awake(false); draw(); chime();
  }
  function step() { left = Math.max(0, endAt - Date.now()); if (left) draw(); else finish(); }
  function run() {
    if (sound.checked) {
      var A = window.AudioContext || window.webkitAudioContext;
      if (A) { audio = audio || new A(); if (audio.state === "suspended") audio.resume(); }
    }
    endAt = Date.now() + left; tick = setInterval(step, 250);
    start.textContent = text.pause; reset.hidden = false; picks.disabled = true;
    count(); awake(true); draw();
  }
  start.addEventListener("click", function () {
    if (tick) { step(); if (!tick) return; clearInterval(tick); tick = null; start.textContent = text.resume; awake(false); draw(); return; }
    if (done) idle();
    run();
  });
  reset.addEventListener("click", function () { idle(); start.focus(); });
  picks.addEventListener("change", idle);
  document.addEventListener("visibilitychange", function () {
    if (!tick) return;
    if (document.hidden) { if (endAt > Date.now()) switches++; }
    else { step(); if (tick) { count(); awake(true); } }
  });
  idle();
})();
