// The one-minute attention test. Runs only in this page: nothing is sent, nothing is stored.
// Timing and formulas follow the Stilltide app (src/app/test.tsx and src/lib/scoring.ts), with fewer trials.
(function () {
  "use strict";
  var NO_GO = 3, DIGIT_MS = 900, TRIAL_MS = 1150;       // numbers, as in the app
  var ARROW_LIMIT_MS = 2000, ARROW_GAP_MS = 400;         // arrows, as in the app
  var NUMBERS = 30, NUMBERS_NO_GO = 4, ARROWS = 12;      // the app uses 45, 5 and 24
  var SETTLE_MS = 500;                                   // a new screen ignores clicks this long
  var LEAD_MS = 1000;                                    // calm moment before the first item

  var stage = document.getElementById("stage");
  if (!stage) return;
  var text = JSON.parse(document.getElementById("test-strings").textContent);
  var circle = stage.querySelector(".circle"), digitEl = stage.querySelector(".digit"), waterEl = circle.querySelector(".water");
  var arrowsEl = stage.querySelector('[data-out="arrows"]'), sayEl = stage.querySelector(".say");
  var arrowPaths = { left: "M19 12H5M11 6l-6 6 6 6", right: "M5 12h14M13 6l6 6-6 6" };

  var task = null;      // the running task: { name, key, tap, begin }
  var timers = [];
  var pausedTask = null;
  var results = {};
  var shownScreenAt = 0; // when the current screen appeared
  var afterReady = null; // what "Start" and "Practise again" do on the ready screen

  // ---------- scoring, same as scoring.ts ----------
  function clamp01(n) { return Math.max(0, Math.min(1, n)); }
  function mean(xs) { return xs.length ? xs.reduce(function (a, b) { return a + b; }, 0) / xs.length : 0; }

  function scoreFocus(trials) {
    var go = trials.filter(function (t) { return t.digit !== NO_GO; });
    var noGo = trials.filter(function (t) { return t.digit === NO_GO; });
    var hits = go.filter(function (t) { return t.tapped; });
    var slips = noGo.filter(function (t) { return t.tapped; }).length;
    var hitRate = go.length ? hits.length / go.length : 0;
    var slipRate = noGo.length ? slips / noGo.length : 0;
    var speed = clamp01((900 - mean(hits.map(function (t) { return t.rt || 0; }))) / 600);
    return {
      score: Math.round(100 * (0.5 * (1 - slipRate) + 0.35 * hitRate + 0.15 * speed)),
      hitRate: hitRate, hits: hits.length, go: go.length, slips: slips, noGo: noGo.length
    };
  }

  function scoreImpulse(trials) {
    function share(xs) { return xs.filter(function (t) { return t.correct; }).length / xs.length; }
    var accuracy = trials.length ? share(trials) : 0;
    var mixed = trials.filter(function (t) { return !t.congruent; });
    var mixedAccuracy = mixed.length ? share(mixed) : accuracy;
    var rts = trials.filter(function (t) { return t.correct && t.rt; }).map(function (t) { return t.rt; });
    var speed = clamp01((1300 - mean(rts)) / 800);
    return {
      score: Math.round(100 * (0.45 * accuracy + 0.35 * mixedAccuracy + 0.2 * speed)),
      correct: trials.filter(function (t) { return t.correct; }).length, total: trials.length,
      answered: trials.filter(function (t) { return t.rt !== undefined; }).length
    };
  }

  // The app weighs focus 0.4, impulse 0.3 and reading 0.3. There is no reading here, so 0.4 : 0.3.
  function overall(focus, impulse) { return Math.round((0.4 * focus + 0.3 * impulse) / 0.7); }

  // ---------- small helpers ----------
  function shuffle(xs) {
    for (var i = xs.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1)), x = xs[i];
      xs[i] = xs[j]; xs[j] = x;
    }
    return xs;
  }
  function makeDigits(total, noGo) {
    var others = [1, 2, 4, 5, 6, 7, 8, 9], xs = [], i;
    for (i = 0; i < total - noGo; i++) xs.push(others[i % others.length]);
    for (i = 0; i < noGo; i++) xs.push(NO_GO);
    shuffle(xs);
    if (xs[0] === NO_GO) { xs[0] = xs[1]; xs[1] = NO_GO; } // never start on a 3
    for (i = 1; xs[0] === NO_GO; i++) { xs[0] = xs[i]; xs[i] = NO_GO; }
    return xs;
  }
  function makeArrows(total) {
    var xs = [];
    for (var i = 0; i < total; i++) xs.push({ dir: i % 2 === 0 ? "left" : "right", congruent: i % 4 < 2 });
    return shuffle(xs);
  }
  function fill(s, values) { return s.replace(/\{(\w+)\}/g, function (m, k) { return k in values ? values[k] : m; }); }
  function screenEl(name) { return stage.querySelector('[data-screen="' + name + '"]'); }
  function out(screen, name, value) { screenEl(screen).querySelector('[data-out="' + name + '"]').textContent = value; }
  function say(s) { sayEl.textContent = s; }
  function later(fn, ms) { timers.push(setTimeout(fn, ms)); }
  function clearTimers() { timers.forEach(clearTimeout); timers = []; }

  function show(name, focusEl) {
    stage.querySelectorAll(".scr").forEach(function (s) { s.hidden = s.dataset.screen !== name; });
    shownScreenAt = performance.now();
    var el = focusEl || screenEl(name).querySelector("[tabindex]");
    if (el) el.focus({ preventScroll: true });
  }

  // While the test runs it fills the window, and the rest of the page is out of reach
  function takeOver(on) {
    stage.classList.toggle("run", on);
    document.documentElement.classList.toggle("testing", on);
    for (var el = stage; el !== document.body; el = el.parentElement) {
      Array.prototype.forEach.call(el.parentElement.children, function (sib) { if (sib !== el) sib.inert = on; });
    }
    if (!on) stage.scrollIntoView({ block: "start", behavior: "auto" });
  }

  // Draw on the next frame and take the time there, so the clock starts when the item appears
  function onFrame(owner, draw) {
    requestAnimationFrame(function () {
      if (task === owner) draw(performance.now());
    });
  }

  function start(t) { task = t; pausedTask = null; clearTimers(); later(t.begin, LEAD_MS); }
  function finish(done) { task = null; clearTimers(); done(); }

  // ---------- part 1: numbers ----------
  function runNumbers(digits, practice, done) {
    var trials = [], i = 0, shownAt = null, rt;
    var me = { name: "numbers" };
    function count() { out("numbers", "count", practice ? text.practice : fill(text.count, { n: i + 1, total: digits.length })); }
    function hint(s) { out("numbers", "hint", s); if (s) say(s); }

    me.begin = function () {
      shownAt = null; rt = undefined;
      onFrame(me, function (now) {
        shownAt = now;
        digitEl.textContent = digits[i];
        waterEl.style.height = (100 * i / digits.length) + "%";
        count();
        later(function () { digitEl.textContent = ""; }, DIGIT_MS);
        later(function () {
          var digit = digits[i], tapped = rt !== undefined;
          trials.push({ digit: digit, tapped: tapped, rt: rt });
          if (practice) hint(digit === NO_GO ? (tapped ? text.hint_no_go : "") : (tapped ? "" : text.hint_missed));
          shownAt = null;
          i += 1;
          if (i >= digits.length) finish(function () { done(trials); }); else me.begin();
        }, TRIAL_MS);
      });
    };
    me.tap = function () {
      if (shownAt === null || rt !== undefined) return;
      rt = performance.now() - shownAt;
      circle.classList.add("hit");
      setTimeout(function () { circle.classList.remove("hit"); }, 120);
    };
    me.halt = function () { shownAt = null; digitEl.textContent = ""; };
    me.enter = function () { hint(""); count(); show("numbers", circle); };

    digitEl.textContent = ""; waterEl.style.height = "0%";
    me.enter(); start(me);
  }

  // ---------- part 2: arrows ----------
  function runArrows(items, practice, done) {
    var trials = [], i = 0, shownAt = null;
    var me = { name: "arrows" };
    function count() { out("arrows", "count", practice ? text.practice : fill(text.count, { n: Math.min(i + 1, items.length), total: items.length })); }
    function hint(s) { out("arrows", "hint", s); if (s) say(s); }

    function answer(side) {
      var item = items[i], now = performance.now(), trial = { correct: side === item.dir, congruent: item.congruent };
      if (side) trial.rt = now - shownAt;
      shownAt = null; clearTimers();
      arrowsEl.classList.add("off");
      trials.push(trial);
      if (practice) hint(!side ? text.hint_slow : trial.correct ? text.hint_right : text.hint_wrong);
      i += 1;
      later(function () {
        if (i >= items.length) finish(function () { done(trials); }); else me.begin();
      }, practice ? ARROW_GAP_MS * 3 : ARROW_GAP_MS);
    }
    me.begin = function () {
      if (i >= items.length) { finish(function () { done(trials); }); return; } // paused after the last answer
      onFrame(me, function (now) {
        var item = items[i], other = item.congruent ? item.dir : item.dir === "left" ? "right" : "left";
        arrowsEl.querySelectorAll("path").forEach(function (p, k) { p.setAttribute("d", arrowPaths[k === 2 ? item.dir : other]); });
        arrowsEl.classList.remove("off");
        count();
        shownAt = now;
        later(function () { answer(null); }, ARROW_LIMIT_MS);
      });
    };
    me.side = function (side) { if (shownAt !== null) answer(side); };
    me.halt = function () { shownAt = null; arrowsEl.classList.add("off"); };
    me.enter = function () { hint(""); count(); show("arrows"); };

    arrowsEl.classList.add("off");
    me.enter(); start(me);
  }

  // ---------- pause ----------
  function pause() {
    if (!task) return;
    clearTimers();
    pausedTask = task; task = null;
    pausedTask.halt();
    show("paused"); say(text.said_paused);
  }
  function resume() {
    if (!pausedTask) return;
    var t = pausedTask;
    say(""); t.enter(); start(t); // the item that was interrupted is shown again
  }

  // ---------- flow ----------
  function practiseNumbers() {
    var digits = makeDigits(5, 0);
    digits.splice(2 + Math.floor(Math.random() * 3), 0, NO_GO);
    runNumbers(digits, true, function (trials) {
      var s = scoreFocus(trials);
      ready(s.slips ? text.ready_no_go : s.hits < s.go ? text.ready_missed : text.ready_good, numbers, practiseNumbers);
    });
  }
  function numbers() {
    runNumbers(makeDigits(NUMBERS, NUMBERS_NO_GO), false, function (trials) {
      results.focusTrials = trials;
      results.focus = scoreFocus(trials);
      if (results.focus.hitRate < 0.5) invalid(); else { say(""); show("arrows-intro"); }
    });
  }
  function practiseArrows() {
    var sides = shuffle(["left", "right"]);
    runArrows([
      { dir: sides[0], congruent: true }, { dir: sides[1], congruent: false }, { dir: sides[0], congruent: false }
    ], true, function () { ready(text.ready_arrows, arrows, practiseArrows); });
  }
  function arrows() {
    runArrows(makeArrows(ARROWS), false, function (trials) {
      results.impulseTrials = trials;
      results.impulse = scoreImpulse(trials);
      if (results.impulse.answered < trials.length / 2) invalid(); else result();
    });
  }
  function ready(message, go, again) {
    afterReady = { go: go, again: again };
    say(""); out("ready", "ready", message);
    show("ready");
  }
  // The formulas give points for not tapping a 3 and for speed even when nothing is tapped,
  // so a run with fewer than half of the answers gets no score instead of a misleading one.
  function invalid() { takeOver(false); show("invalid"); report(null); }

  function result() {
    var f = results.focus, m = results.impulse;
    results.total = overall(f.score, m.score);
    out("result", "score", results.total);
    out("result", "focus", f.score);
    out("result", "impulse", m.score);
    out("result", "focus-note", fill(text.focus_note, { slips: f.slips, no_go: f.noGo, hits: f.hits, go: f.go }));
    out("result", "impulse-note", fill(text.impulse_note, { correct: m.correct, total: m.total }));
    var water = stage.querySelector(".tank .water");
    water.style.height = "0%";
    say(""); takeOver(false); show("result");
    requestAnimationFrame(function () { requestAnimationFrame(function () { water.style.height = results.total + "%"; }); });
    report(results.total);
  }
  // An event inside this page, for our own checks of the scoring
  function report(total) {
    stage.dispatchEvent(new CustomEvent("attention-test:done", {
      detail: { total: total, focus: results.focus, impulse: results.impulse, focusTrials: results.focusTrials, impulseTrials: results.impulseTrials }
    }));
  }
  function reset() {
    task = pausedTask = null; clearTimers(); results = {};
    copyBox().hidden = true; say("");
  }

  // ---------- share ----------
  function copyBox() { return stage.querySelector('[data-out="copy"]'); }
  function share() {
    var withScore = stage.querySelector('[data-in="with-score"]').checked;
    var words = withScore ? fill(text.share_text_score, { score: results.total }) : text.share_text;
    var url = stage.dataset.url;
    copyBox().hidden = true; say("");
    if (navigator.share) {
      navigator.share({ title: text.share_title, text: words, url: url }).catch(function (err) {
        if (err.name !== "AbortError") copy(words + " " + url);
      });
    } else copy(words + " " + url);
  }
  function copy(words) {
    var ok = navigator.clipboard && navigator.clipboard.writeText ? navigator.clipboard.writeText(words) : Promise.reject();
    ok.then(function () { say(text.copied); }, function () {
      var box = copyBox();
      box.value = words; box.hidden = false; box.focus(); box.select();
      say(text.copy_failed);
    });
  }

  // ---------- input ----------
  var actions = {
    "practise-numbers": function () { reset(); takeOver(true); practiseNumbers(); },
    "numbers": function () { reset(); takeOver(true); numbers(); },
    "practise-arrows": practiseArrows,
    "arrows": arrows,
    "go": function () { afterReady.go(); },
    "again": function () { afterReady.again(); },
    "pause": pause,
    "resume": resume,
    "stop": function () { reset(); takeOver(false); show("start"); },
    "retry": function () { reset(); show("start"); stage.scrollIntoView({ block: "start", behavior: "auto" }); },
    "share": share
  };
  stage.addEventListener("click", function (e) {
    var b = e.target.closest("[data-do]");
    // A late tap from the task, or the second half of a double click, must not press a button on the
    // screen that just appeared. Keyboard and assistive technology clicks have no click count.
    if (b && e.detail > 0 && performance.now() - shownScreenAt < SETTLE_MS) return;
    if (b) actions[b.dataset.do]();
  });

  // Answer when the finger or button goes down. A click without one comes from assistive technology.
  function onPress(el, fn) {
    var pressed = false;
    el.addEventListener("pointerdown", function (e) { if (e.button === 0) { pressed = true; fn(); } });
    el.addEventListener("click", function () { if (!pressed) fn(); pressed = false; });
    el.addEventListener("contextmenu", function (e) { e.preventDefault(); });
  }
  onPress(circle, function () { if (task && task.tap) task.tap(); });
  stage.querySelectorAll("[data-side]").forEach(function (b) {
    onPress(b, function () { if (task && task.side) task.side(b.dataset.side); });
  });

  function onKey(e) {
    if (!task || e.ctrlKey || e.metaKey || e.altKey) return;
    if (e.key === "Escape") { if (e.type === "keydown") pause(); return; }
    if (e.target.closest && e.target.closest('[data-do="pause"]')) return;
    var down = e.type === "keydown" && !e.repeat;
    if (task.tap && (e.code === "Space" || e.key === " " || e.key === "Enter")) {
      e.preventDefault(); // no page scroll, no second click from the focused circle
      if (down) task.tap();
    } else if (task.side && (e.key === "ArrowLeft" || e.key === "ArrowRight")) {
      e.preventDefault();
      if (down) task.side(e.key === "ArrowLeft" ? "left" : "right");
    }
  }
  document.addEventListener("keydown", onKey);
  document.addEventListener("keyup", onKey);
  document.addEventListener("visibilitychange", function () { if (document.hidden) pause(); });
})();
