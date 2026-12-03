/* Dealer Guide: mobile menu and language switch. The page works without it. */
(function () {
  "use strict";
  var root = document.documentElement;
  root.classList.remove("no-js");
  root.classList.add("js");

  var toggle = document.getElementById("ghToggle");
  var nav = document.getElementById("ghNav");
  if (toggle && nav) {
    var setOpen = function (open) {
      nav.classList.toggle("is-open", open);
      toggle.setAttribute("aria-expanded", String(open));
    };
    toggle.addEventListener("click", function () { setOpen(!nav.classList.contains("is-open")); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("is-open")) { setOpen(false); toggle.focus(); }
    });
    nav.addEventListener("click", function (e) { if (e.target.closest("a")) setOpen(false); });
  }

  /* Keep the reader in the same place when they change language:
     carry the query string and the section anchor over to the other version. */
  var links = document.querySelectorAll("[data-lang-link]");
  var sync = function () {
    for (var i = 0; i < links.length; i++) {
      var base = links[i].getAttribute("data-base") || links[i].getAttribute("href");
      links[i].setAttribute("data-base", base);
      links[i].setAttribute("href", base + location.search + location.hash);
    }
  };
  sync();
  window.addEventListener("hashchange", sync);

  /* Follow the reader's position so the anchor matches the section they are
     reading. A jump to an anchor (a link, or arriving with #faq-fees) is left
     alone until that scroll has come to rest, so the address that was asked
     for is never overwritten by the sections passed on the way. */
  var marks = document.querySelectorAll("main section[id], main [id^='faq-']");
  if (marks.length && history.replaceState) {
    var head = document.querySelector("header");
    var jumping = false, restY = window.pageYOffset, timer = 0, queued = false;
    var rest = function () { jumping = false; restY = window.pageYOffset; };
    var jump = function () { jumping = true; clearTimeout(timer); timer = setTimeout(rest, 400); };
    var place = function () {
      queued = false;
      if (jumping || Math.abs(window.pageYOffset - restY) < 8) return;
      restY = -1e9;
      var line = (head ? head.getBoundingClientRect().bottom : 0) + 16, id = "top";
      for (var k = 0; k < marks.length; k++) if (marks[k].getBoundingClientRect().top <= line) id = marks[k].id;
      var hash = id === "top" ? "" : "#" + id;
      if (location.hash !== hash) {
        history.replaceState(null, "", location.pathname + location.search + hash);
        sync();
      }
    };
    if (location.hash) jump();
    window.addEventListener("hashchange", jump);
    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest('a[href^="#"]');
      if (a) jump();
    });
    window.addEventListener("scroll", function () {
      if (jumping) { clearTimeout(timer); timer = setTimeout(rest, 200); return; }
      if (!queued) { queued = true; window.requestAnimationFrame(place); }
    }, { passive: true });
  }
})();
