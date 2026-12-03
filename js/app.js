/* =========================================================================
   js/app.js — Samurai Auto Export
   Hash routes (#/ · #/stock · #/company · #/request), header behaviour,
   GBP/JPY switch, vehicle cards, stock filtering and the online
   Vehicle Request Form (mirrors the printed hearing sheet, 13 questions).
   Depends on js/data.js (window.JCC) and js/fx.js (window.JccFX).
   ========================================================================= */
(function () {
  "use strict";

  var CONTACT_EMAIL = "info@samuraiautoexport.net";
  var STORE_CCY = "jcc.ccy";
  var STORE_DRAFT = "jcc.requestDraft";

  var D = window.JCC;
  var FX = window.JccFX || {};
  var T = window.SAE_T;          /* UI strings (js/i18n.js) */
  var TD = window.SAE_TD;        /* data values such as "Petrol" */
  var BASE = window.SAE_BASE || "";
  var ccy = readStore(STORE_CCY) === "JPY" ? "JPY" : "GBP";

  /* ---------- storage (guarded: private mode / blocked storage) ---------- */

  function readStore(key) {
    try { return window.localStorage.getItem(key); } catch (e) { return null; }
  }

  function writeStore(key, value) {
    try {
      if (value === null) window.localStorage.removeItem(key);
      else window.localStorage.setItem(key, value);
    } catch (e) {}
  }

  function $(sel, root) { return (root || document).querySelector(sel); }
  function $all(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  function km(n) { return n.toLocaleString("en-GB") + " km"; }

  /* ---------- toast ---------- */

  var toastTimer = null;
  function toast(msg) {
    var el = $("#toast");
    if (!el) return;
    el.textContent = msg;
    el.classList.add("is-on");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { el.classList.remove("is-on"); }, 2600);
  }

  /* ---------- header ---------- */

  function initHeader() {
    var header = $("#siteHeader");
    var toggle = $("#menuToggle");
    if (toggle) {
      toggle.addEventListener("click", function () {
        var open = document.body.classList.toggle("nav-open");
        toggle.setAttribute("aria-expanded", open ? "true" : "false");
      });
    }
    $all(".site-nav a").forEach(function (a) {
      a.addEventListener("click", function () {
        document.body.classList.remove("nav-open");
        if (toggle) toggle.setAttribute("aria-expanded", "false");
      });
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && document.body.classList.contains("nav-open")) {
        document.body.classList.remove("nav-open");
        if (toggle) { toggle.setAttribute("aria-expanded", "false"); toggle.focus(); }
      }
    });
    var onScroll = function () {
      if (header) header.classList.toggle("is-scrolled", window.scrollY > 8);
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();

    $all("[data-ccy]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        setCcy(btn.getAttribute("data-ccy"));
      });
    });
    syncCcyButtons();
  }

  function syncCcyButtons() {
    $all("[data-ccy]").forEach(function (btn) {
      btn.setAttribute("aria-pressed", btn.getAttribute("data-ccy") === ccy ? "true" : "false");
    });
  }

  function setCcy(next) {
    if (next === ccy) return;
    ccy = next;
    writeStore(STORE_CCY, ccy);
    syncCcyButtons();
    $all("[data-price-gbp]").forEach(function (el) {
      var txt = D.money(+el.getAttribute("data-price-gbp"), ccy);
      el.removeAttribute("data-odo-text");
      el.textContent = txt;
      if (FX.odometer) FX.odometer(el);
    });
    toast(ccy === "GBP" ? T("PRICES IN GBP £") : T("PRICES IN JPY ¥ — INDICATIVE RATE £1 = ¥{rate}", { rate: D.GBP_TO_JPY }));
  }

  /* ---------- vehicle card ---------- */

  function bodyLabel(key) {
    for (var i = 0; i < D.bodies.length; i++) if (D.bodies[i].key === key) return T(D.bodies[i].label);
    return key.toUpperCase();
  }

  function buildCard(v, index) {
    var art = document.createElement("article");
    art.className = "card reveal";
    art.style.transitionDelay = ((index % 3) * 90) + "ms";
    var name = v.make + " " + v.model;
    var price = D.money(v.gbp, ccy);
    art.innerHTML =
      '<p class="card__no"><span>' + T("NO.") + String(index + 1).padStart(2, "0") + '</span>' +
        '<span class="card__tag">' + esc(bodyLabel(v.body)) + '</span></p>' +
      '<div class="card__inner">' +
        (v.img
          ? '<div class="card__face card__front card__front--photo' + (v.fit === "cover" ? " card__front--cover" : "") + '"><img src="' + BASE + v.img + '" alt="' + esc(name + " " + v.grade) + '" loading="lazy">'
          : '<div class="card__face card__front">' + D.carSVG(v.body)) +
          '<span class="card__plate">' + esc(v.id) + ' / ' + v.year + '</span>' +
          '<button type="button" class="card__flipbtn" aria-label="' + esc(T("Show specification")) + '">↻</button>' +
        '</div>' +
        '<div class="card__face card__back">' +
          '<dl>' +
            '<dt>' + T("EXAMPLE") + '</dt><dd>' + esc(v.id) + '</dd>' +
            '<dt>' + T("GRADE") + '</dt><dd>' + esc(v.grade) + '</dd>' +
            '<dt>' + T("YEAR") + '</dt><dd>' + v.year + '</dd>' +
            '<dt>' + T("MILEAGE") + '</dt><dd>' + km(v.km) + '</dd>' +
            '<dt>' + T("ENGINE") + '</dt><dd>' + esc(TD(v.engine)) + '</dd>' +
            '<dt>' + T("SEATS") + '</dt><dd>' + v.seats + '</dd>' +
            '<dt>' + T("AUCTION") + '</dt><dd>' + esc(T("GRADE {score}", { score: v.score })) + '</dd>' +
          '</dl>' +
          '<div class="card__backfoot">' +
            '<span class="card__bcode" aria-hidden="true"></span>' +
            '<a class="card__enquire" href="#/request?v=' + encodeURIComponent(v.id) + '">' + T("ENQUIRE →") + '</a>' +
          '</div>' +
        '</div>' +
      '</div>' +
      '<div class="card__cap">' +
        '<h3 class="card__name">' + esc(name) + '<span class="card__sub">' + esc(v.grade) + ' · ' + v.year + ' · ' + km(v.km) + '</span></h3>' +
        '<p class="card__price"><span data-odo data-price-gbp="' + v.gbp + '">' + price + '</span><small>' + T("GUIDE PRICE") + '</small></p>' +
      '</div>';
    var flip = art.querySelector(".card__flipbtn");
    flip.addEventListener("click", function () { art.classList.add("is-flipped"); });
    art.querySelector(".card__back").addEventListener("click", function (e) {
      if (e.target.closest("a")) return;
      art.classList.remove("is-flipped");
    });
    return art;
  }

  function afterRender(root) {
    if (FX.observe) FX.observe(root);
    if (FX.odometerOnView) FX.odometerOnView(root);
    if (FX.bindScramble) FX.bindScramble(root);
  }

  /* ---------- HOME: featured ---------- */

  function renderFeatured() {
    var grid = $("#featuredGrid");
    if (!grid) return;
    var list = D.vehicles.filter(function (v) { return v.featured; }).slice(0, 3);
    list.forEach(function (v, i) { grid.appendChild(buildCard(v, i)); });
    afterRender(grid);
  }

  /* ---------- STOCK ---------- */

  var stockState = { body: "all", q: "", sort: "new" };

  function renderChips() {
    var wrap = $("#bodyChips");
    if (!wrap) return;
    var all = [{ key: "all", label: "ALL" }].concat(D.bodies);   /* labels go through T() below */
    wrap.innerHTML = all.map(function (b) {
      var count = b.key === "all" ? D.vehicles.length
        : D.vehicles.filter(function (v) { return v.body === b.key; }).length;
      if (!count) return "";
      return '<button type="button" class="chip" data-body="' + b.key + '" aria-pressed="' +
        (stockState.body === b.key) + '">' + esc(T(b.label)) + ' (' + count + ')</button>';
    }).join("");
    $all(".chip", wrap).forEach(function (chip) {
      chip.addEventListener("click", function () {
        stockState.body = chip.getAttribute("data-body");
        $all(".chip", wrap).forEach(function (c) {
          c.setAttribute("aria-pressed", c === chip ? "true" : "false");
        });
        renderStock();
      });
    });
  }

  function visibleStock() {
    var q = stockState.q.trim().toLowerCase();
    var list = D.vehicles.filter(function (v) {
      if (stockState.body !== "all" && v.body !== stockState.body) return false;
      if (!q) return true;
      return (v.make + " " + v.model + " " + v.grade + " " + v.id + " " + v.fuel + " " + v.year)
        .toLowerCase().indexOf(q) !== -1;
    });
    var s = stockState.sort;
    list.sort(function (a, b) {
      if (s === "price-asc") return a.gbp - b.gbp;
      if (s === "price-desc") return b.gbp - a.gbp;
      if (s === "km-asc") return a.km - b.km;
      if (s === "year-desc") return b.year - a.year;
      return a.id < b.id ? -1 : 1; /* example number order */
    });
    return list;
  }

  function renderStock() {
    var grid = $("#stockGrid");
    if (!grid) return;
    var list = visibleStock();
    grid.innerHTML = "";
    list.forEach(function (v, i) { grid.appendChild(buildCard(v, i)); });
    $("#stockEmpty").hidden = list.length > 0;
    $("#stockCount").textContent = T("{n} / {total} EXAMPLES", {
      n: String(list.length).padStart(2, "0"), total: String(D.vehicles.length).padStart(2, "0") });
    afterRender(grid);
    if (FX.refreshRail) FX.refreshRail();
  }

  function initStock() {
    renderChips();
    var search = $("#stockSearch");
    var sort = $("#stockSort");
    var t = null;
    search.addEventListener("input", function () {
      clearTimeout(t);
      t = setTimeout(function () { stockState.q = search.value; renderStock(); }, 120);
    });
    sort.addEventListener("change", function () { stockState.sort = sort.value; renderStock(); });
    renderStock();
  }

  /* ---------- REQUEST form ---------- */

  var RADIO_LABELS = {}; /* name -> {value: label}, filled from markup */

  function formData(form) {
    var data = {};
    $all("input, textarea, select", form).forEach(function (el) {
      if (!el.name) return;
      if (el.type === "radio") { if (el.checked) data[el.name] = el.value; }
      else if (el.type === "checkbox") { if (el.checked) data[el.name] = el.value; }
      else data[el.name] = el.value;
    });
    return data;
  }

  function fillForm(form, data) {
    Object.keys(data || {}).forEach(function (name) {
      $all('[name="' + name + '"]', form).forEach(function (el) {
        if (el.type === "radio" || el.type === "checkbox") el.checked = el.value === data[name];
        else el.value = data[name];
      });
    });
  }

  function label(name, value) {
    return (RADIO_LABELS[name] && RADIO_LABELS[name][value]) || value || "—";
  }

  function summary(d) {
    var colour = d.colour === "other" ? T("Other: ") + (d.colour_other || "—") : label("colour", d.colour);
    var amount = Number(d.budget_amount);
    var budget = d.budget_amount
      ? (d.budget_ccy === "JPY" ? "¥" : "£") + (isNaN(amount) ? d.budget_amount : amount.toLocaleString("en-GB"))
      : "—";
    var rows = [
      [T("VEHICLE PREFERENCES"), null],
      [T("01 Make and model"), d.make_model || "—"],
      [T("02 Model year"), T("{from} to {to}", { from: d.year_from || "—", to: d.year_to || "—" })],
      [T("03 Budget"), budget + " (" + (d.budget_ccy || "GBP") + ")"],
      [T("04 Maximum mileage"), d.max_km ? Number(d.max_km).toLocaleString("en-GB") + " km" : "—"],
      [T("HISTORY AND EQUIPMENT"), null],
      [T("05 Exterior colour"), colour],
      [T("06 Accident / repair history"), label("repair", d.repair)],
      [T("07 Smoking history"), label("smoking", d.smoking)],
      [T("08 Sunroof"), label("sunroof", d.sunroof)],
      [T("09 Leather seats"), label("leather", d.leather)],
      [T("10 Number of seats"), label("seats", d.seats)],
      [T("ESSENTIAL CONDITIONS"), null],
      [T("11 Other must-have features"), d.must_have || "—"],
      [T("12 Unacceptable conditions"), d.unacceptable || "—"],
      [T("13 Top priority"), label("priority", d.priority)],
      [T("CONTACT"), null],
      [T("Name"), d.name || "—"],
      [T("Email"), d.email || "—"],
      [T("Phone"), d.phone || "—"],
      [T("Town / postcode"), d.location || "—"],
      [T("Preferred contact"), label("contact_pref", d.contact_pref)]
    ];
    return rows.map(function (r) {
      return r[1] === null ? "\n— " + r[0] + " —" : r[0] + ": " + r[1];
    }).join("\n").replace(/^\n/, "");
  }

  function makeRef() {
    var d = new Date();
    var p = function (n) { return String(n).padStart(2, "0"); };
    return "SAE-REQ-" + String(d.getFullYear()).slice(2) + p(d.getMonth() + 1) + p(d.getDate()) +
      "-" + Math.random().toString(36).slice(2, 6).toUpperCase();
  }

  function validate(form) {
    var ok = true;
    var first = null;
    ["make_model", "name", "email"].forEach(function (name) {
      var el = form.elements[name];
      var wrap = el.closest(".field, .q");
      var bad = !el.value.trim() || (name === "email" && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(el.value.trim()));
      if (wrap) wrap.classList.toggle("is-invalid", bad);
      if (bad) { ok = false; if (!first) first = el; }
    });
    if (first) first.focus();
    return ok;
  }

  function prefillFromStock(id) {
    var form = $("#requestForm");
    if (!form || !id) return;
    var v = null;
    D.vehicles.forEach(function (x) { if (x.id === id) v = x; });
    if (!v && window.SaeCatalog && window.SaeCatalog.find) {
      var c = window.SaeCatalog.find(id);
      if (c) {
        fillForm(form, {
          make_model: c.make + " " + c.model + " " + c.grade + " " + T("(catalogue ID {id})", { id: c.id }),
          year_from: String(c.year), year_to: String(c.year),
          budget_ccy: "JPY", budget_amount: String(c.priceVehicle),
          max_km: String(Math.ceil((c.km || 0) / 10000) * 10000)
        });
        saveDraft();
        toast(T("FORM PRE-FILLED FROM CATALOGUE {id}", { id: c.id }));
      }
      return;
    }
    if (!v) return;
    fillForm(form, {
      make_model: v.make + " " + v.model + " " + v.grade + " " + T("(example {id})", { id: v.id }),
      year_from: String(v.year),
      year_to: String(v.year),
      budget_ccy: "GBP",
      budget_amount: String(v.gbp),
      max_km: String(Math.ceil(v.km / 10000) * 10000)
    });
    saveDraft();
    toast(T("FORM PRE-FILLED WITH {id}", { id: v.id }));
  }

  function saveDraft() {
    var form = $("#requestForm");
    if (form) writeStore(STORE_DRAFT, JSON.stringify(formData(form)));
  }

  function initRequest() {
    var form = $("#requestForm");
    if (!form) return;

    $all('input[type="radio"]', form).forEach(function (el) {
      var txt = el.parentNode.querySelector("span");
      RADIO_LABELS[el.name] = RADIO_LABELS[el.name] || {};
      RADIO_LABELS[el.name][el.value] = txt ? txt.textContent.trim() : el.value;
    });

    try {
      var draft = JSON.parse(readStore(STORE_DRAFT) || "null");
      if (draft) fillForm(form, draft);
    } catch (e) {}

    var otherInput = form.elements.colour_other;
    otherInput.addEventListener("focus", function () {
      var r = form.querySelector('input[name="colour"][value="other"]');
      if (r) r.checked = true;
    });

    form.addEventListener("input", function (e) {
      var wrap = e.target.closest(".is-invalid");
      if (wrap) wrap.classList.remove("is-invalid");
      saveDraft();
    });
    form.addEventListener("change", saveDraft);

    var done = $("#requestDone");
    var lastText = "";
    var lastRef = "";

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!validate(form)) { toast(T("PLEASE COMPLETE THE REQUIRED FIELDS")); return; }
      lastRef = makeRef();
      lastText = T("Vehicle Request — {ref}", { ref: lastRef }) + "\n\n" + summary(formData(form));
      $("#requestRef").textContent = lastRef;
      $("#requestAddr").textContent = CONTACT_EMAIL;
      $("#requestSummary").textContent = lastText;
      form.hidden = true;
      done.hidden = false;
      done.scrollIntoView({ behavior: FX.REDUCED ? "auto" : "smooth", block: "start" });
    });

    $("#reqMail").addEventListener("click", function () {
      var href = "mailto:" + CONTACT_EMAIL +
        "?subject=" + encodeURIComponent(T("Vehicle Request {ref}", { ref: lastRef })) +
        "&body=" + encodeURIComponent(lastText);
      window.location.href = href;
    });

    $("#reqCopy").addEventListener("click", function () {
      var ok = function () { toast(T("REQUEST COPIED TO CLIPBOARD")); };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(lastText).then(ok, function () { toast(T("COPY FAILED — SELECT THE TEXT ABOVE")); });
      } else {
        toast(T("COPY NOT AVAILABLE — SELECT THE TEXT ABOVE"));
      }
    });

    $("#reqEdit").addEventListener("click", function () {
      done.hidden = true;
      form.hidden = false;
      form.scrollIntoView({ behavior: FX.REDUCED ? "auto" : "smooth", block: "start" });
    });

    $("#reqReset").addEventListener("click", function () {
      form.reset();
      writeStore(STORE_DRAFT, null);
      $all(".is-invalid", form).forEach(function (el) { el.classList.remove("is-invalid"); });
      toast(T("FORM CLEARED"));
    });
  }

  /* ---------- router ---------- */

  var PAGES = ["home", "stock", "catalog", "catalog-detail", "calculator", "process", "company", "privacy", "request"];
  var current = null;

  function parseHash() {
    var h = (window.location.hash || "").replace(/^#\/?/, "");
    var parts = h.split("?");
    var page = (parts[0] || "home").replace(/\/+$/, "").replace(/\//g, "-") || "home";
    /* the old 16-step page is gone; its links land on the 4-step overview */
    if (page === "process-details") page = "process";
    /* the representative page was merged into About */
    if (page === "representative") page = "company";
    var params = {};
    /* "#/catalog/55748394" → the detail page for that listing */
    var cat = page.match(/^catalog-(\d+)$/);
    if (cat) { page = "catalog-detail"; params.id = cat[1]; }
    (parts[1] || "").split("&").forEach(function (kv) {
      if (!kv) return;
      var p = kv.split("=");
      params[decodeURIComponent(p[0])] = decodeURIComponent(p[1] || "");
    });
    if (PAGES.indexOf(page) === -1) {
      /* in-page anchors such as #main fall through to the current page */
      return { page: current || "home", params: {}, anchor: h };
    }
    return { page: page, params: params };
  }

  function route() {
    var r = parseHash();
    if (r.anchor) return;
    var changed = r.page !== current;
    PAGES.forEach(function (p) {
      var el = document.querySelector('[data-page="' + p + '"]');
      if (!el) return;
      el.hidden = p !== r.page;
      if (p === r.page && changed) {
        el.classList.remove("is-entering");
        void el.offsetWidth;
        el.classList.add("is-entering");
      }
    });
    $all(".site-nav a, .footer-nav a").forEach(function (a) {
      var target = ((a.getAttribute("href") || "").replace(/^#\/?/, "") || "home").replace(/\//g, "-");
      if (target === r.page || r.page.indexOf(target + "-") === 0) a.setAttribute("aria-current", "page");
      else a.removeAttribute("aria-current");
    });
    current = r.page;
    var titles = {
      home: T("Samurai Auto Export — Japanese used vehicles for UK dealers"),
      stock: T("Example vehicles — Samurai Auto Export"),
      catalog: T("Catalogue — Samurai Auto Export"),
      "catalog-detail": T("Catalogue — Samurai Auto Export"),
      calculator: T("Import cost calculator — Samurai Auto Export"),
      process: T("How it works — Samurai Auto Export"),
      company: T("About — Samurai Auto Export"),
      privacy: T("Privacy Notice — Samurai Auto Export"),
      request: T("Vehicle Request — Samurai Auto Export")
    };
    document.title = titles[r.page];
    if (r.page === "request" && r.params.v) prefillFromStock(r.params.v);
    if (r.page === "catalog-detail" && window.SaeCatalog) window.SaeCatalog.showDetail(r.params.id);
    if (r.page === "calculator" && r.params.jpy && window.JccCalc && window.JccCalc.prefill) {
      window.JccCalc.prefill({ amount: Number(r.params.jpy), size: r.params.size });
    }
    if (changed) window.scrollTo(0, 0);
    document.body.classList.toggle("is-home", r.page === "home");
    document.body.classList.toggle("is-dark", r.page === "catalog" || r.page === "catalog-detail");
    gateInk();
    if (FX.observe) FX.observe(document);
    if (FX.odometerOnView) FX.odometerOnView(document);
    if (FX.refreshRail) FX.refreshRail();
  }

  /* ---------- hero car + route parallax ---------- */

  function initRoad() {
    var car = $("#heroCar");
    if (car) car.innerHTML = D.carSVG("minivan", true);
    var route = $(".route");
    var media = route && $(".route__media", route);
    if (!media || FX.REDUCED) return;
    var ticking = false;
    var update = function () {
      ticking = false;
      if (!route.offsetParent) return;
      var r = route.getBoundingClientRect();
      if (r.bottom < 0 || r.top > window.innerHeight) return;
      var p = (r.top + r.height / 2 - window.innerHeight / 2) / window.innerHeight;
      media.style.transform = "translateY(" + (p * -9).toFixed(2) + "%)";
    };
    window.addEventListener("scroll", function () {
      if (!ticking) { ticking = true; requestAnimationFrame(update); }
    }, { passive: true });
    update();
  }

  /* ---------- PROCESS: a line-art car drives down the rail with the scroll ---------- */

  function initProcess() {
    var proc = $("#proc");
    var car = $("#procCar");
    if (!proc || !car) return;
    car.innerHTML = D.carSVG("minivan", true);
    if (FX.REDUCED) return;
    var ticking = false;
    var update = function () {
      ticking = false;
      if (!proc.offsetParent) return;
      var r = proc.getBoundingClientRect();
      var span = r.height - 120;
      var p = (window.innerHeight * 0.45 - r.top) / span;
      p = Math.max(0, Math.min(1, p));
      car.style.transform = "translateY(" + (p * span).toFixed(1) + "px)";
    };
    window.addEventListener("scroll", function () {
      if (!ticking) { ticking = true; requestAnimationFrame(update); }
    }, { passive: true });
    window.addEventListener("resize", update, { passive: true });
    update();
  }

  function initFlowRoad() {
    var car = $("#pflowCar");
    if (car) car.innerHTML = D.carSVG("minivan", true);
  }

  /* ---------- the ink wash lives behind the home hero only ---------- */

  function gateInk() {
    if (!window.JccInk || !window.JccInk.setOpacity) return;
    if (current !== "home") { window.JccInk.setOpacity(0); return; }
    var hero = $('[data-page="home"] .hero');
    if (!hero) { window.JccInk.setOpacity(0); return; }
    var bottom = hero.getBoundingClientRect().bottom;
    window.JccInk.setOpacity((bottom - 64) / 260);
  }

  function initInkGate() {
    var ticking = false;
    window.addEventListener("scroll", function () {
      if (!ticking) { ticking = true; requestAnimationFrame(function () { ticking = false; gateInk(); }); }
    }, { passive: true });
    window.addEventListener("resize", gateInk, { passive: true });
  }

  /* ---------- boot ---------- */

  function init() {
    initHeader();
    initRoad();
    initProcess();
    initFlowRoad();
    initInkGate();
    renderFeatured();
    initStock();
    initRequest();
    var y = $("#year");
    if (y) y.textContent = String(new Date().getFullYear());
    window.addEventListener("hashchange", route);
    route();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
