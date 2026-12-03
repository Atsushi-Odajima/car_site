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

  /* Follow the reader's position so the anchor matches the section in view. */
  var secs = document.querySelectorAll("main section[id]");
  if ("IntersectionObserver" in window && secs.length && history.replaceState) {
    var io = new IntersectionObserver(function (entries) {
      for (var i = 0; i < entries.length; i++) {
        if (!entries[i].isIntersecting) continue;
        var id = entries[i].target.id;
        history.replaceState(null, "", id === "top" ? location.pathname + location.search : "#" + id);
        sync();
      }
    }, { rootMargin: "-45% 0px -50% 0px" });
    for (var j = 0; j < secs.length; j++) io.observe(secs[j]);
  }
})();
