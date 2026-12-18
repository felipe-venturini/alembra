(function () {
  var A = window.ALEMBRA || {};
  document.documentElement.classList.add("js");

  // Header border on scroll
  var top = document.querySelector(".top");
  function onScroll() { if (top) top.classList.toggle("scrolled", window.scrollY > 8); }
  window.addEventListener("scroll", onScroll, { passive: true }); onScroll();

  // Reveal on scroll
  var els = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -8% 0px" });
    els.forEach(function (el, i) { el.style.transitionDelay = (i % 3) * 80 + "ms"; io.observe(el); });
  } else { els.forEach(function (el) { el.classList.add("in"); }); }

  // Install tabs
  var tabs = Array.prototype.slice.call(document.querySelectorAll('[role="tab"]'));
  function select(tab) {
    tabs.forEach(function (t) {
      var on = t === tab;
      t.setAttribute("aria-selected", on); t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute("aria-controls")).hidden = !on;
    });
  }
  tabs.forEach(function (t, i) {
    t.addEventListener("click", function () { select(t); });
    t.addEventListener("keydown", function (e) {
      var d = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (document.dir === "rtl" && d) d = -d;
      if (d) { var n = tabs[(i + d + tabs.length) % tabs.length]; select(n); n.focus(); }
    });
  });

  // Copy buttons
  document.querySelectorAll(".copy").forEach(function (b) {
    var label = b.textContent;
    b.addEventListener("click", function () {
      var txt = b.parentNode.querySelector("code").innerText;
      (navigator.clipboard ? navigator.clipboard.writeText(txt) : Promise.reject()).then(function () {
        b.textContent = b.getAttribute("data-copied");
        setTimeout(function () { b.textContent = label; }, 1800);
      }).catch(function () {});
    });
  });

  // Close language menu when clicking outside
  var lang = document.querySelector("details.lang");
  document.addEventListener("click", function (e) { if (lang && lang.open && !lang.contains(e.target)) lang.open = false; });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && lang) lang.open = false; });

  // Remember an explicit language choice
  var KEY = "alembra-lang";
  document.querySelectorAll("a[data-lang]").forEach(function (a) {
    a.addEventListener("click", function () { try { localStorage.setItem(KEY, a.getAttribute("data-lang")); } catch (e) {} });
  });

  // Suggest the visitor's language (never redirect automatically)
  var langs = A.langs || [];
  var saved = null; try { saved = localStorage.getItem(KEY); } catch (e) {}
  var dismissed = false; try { dismissed = sessionStorage.getItem(KEY + "-dismissed") === "1"; } catch (e) {}
  function match(code) {
    if (!code) return null;
    code = code.toLowerCase();
    for (var i = 0; i < langs.length; i++) if (langs[i].code.toLowerCase() === code) return langs[i];
    var base = code.split("-")[0];
    for (var j = 0; j < langs.length; j++) if (langs[j].code.toLowerCase().split("-")[0] === base) return langs[j];
    return null;
  }
  var want = saved ? match(saved) : null;
  if (!want) {
    var prefs = navigator.languages || [navigator.language];
    for (var k = 0; k < prefs.length && !want; k++) want = match(prefs[k]);
  }
  var bar = document.getElementById("suggest");
  if (bar && want && want.code !== A.lang && !dismissed) {
    var link = document.getElementById("suggest-link");
    link.textContent = want.suggest + " →";
    link.href = A.base + want.url;
    link.lang = want.hreflang;
    link.setAttribute("data-lang", want.code);
    link.addEventListener("click", function () { try { localStorage.setItem(KEY, want.code); } catch (e) {} });
    bar.dir = want.dir;
    bar.hidden = false;
    document.getElementById("suggest-close").addEventListener("click", function () {
      bar.hidden = true;
      try { sessionStorage.setItem(KEY + "-dismissed", "1"); localStorage.setItem(KEY, A.lang); } catch (e) {}
    });
  }
})();
