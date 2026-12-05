/* Demo-Website · kleine, abhängigkeitsfreie Helfer
   - Mobile Navigation
   - Header-Zustand beim Scrollen
   - sanfte Einblend-Animationen
   - "Jetzt geöffnet"-Anzeige aus den Öffnungszeiten
   - Google Maps erst nach Klick laden (DSGVO-freundlich)
   - Kategorie-Navigation auf der Karten-/Preisseite */
(function () {
  "use strict";
  var doc = document.documentElement;
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* Navigation */
  var toggle = document.querySelector(".nav-toggle");
  var links = document.querySelector(".nav-links");
  if (toggle && links) {
    toggle.addEventListener("click", function () {
      var open = toggle.getAttribute("aria-expanded") === "true";
      toggle.setAttribute("aria-expanded", String(!open));
      links.classList.toggle("is-open", !open);
      doc.classList.toggle("nav-open", !open);
      document.body.style.overflow = open ? "" : "hidden";
    });
    links.addEventListener("click", function (e) {
      if (e.target.closest("a")) {
        toggle.setAttribute("aria-expanded", "false");
        links.classList.remove("is-open");
        doc.classList.remove("nav-open");
        document.body.style.overflow = "";
      }
    });
  }

  /* Header + mobile Aktionsleiste + Parallax */
  var header = document.querySelector(".site-header");
  var bar = document.querySelector(".action-bar");
  var heroImg = document.querySelector(".hero-media img");
  var ticking = false;
  function onScroll() {
    var y = window.scrollY || window.pageYOffset;
    if (header) header.classList.toggle("is-scrolled", y > 40);
    if (bar) bar.classList.toggle("is-visible", y > 260);
    if (heroImg && !reduce && y < window.innerHeight * 1.2) {
      heroImg.style.setProperty("--parallax", (y * 0.25).toFixed(1) + "px");
    }
    ticking = false;
  }
  window.addEventListener("scroll", function () {
    if (!ticking) { window.requestAnimationFrame(onScroll); ticking = true; }
  }, { passive: true });
  onScroll();

  /* Einblend-Animationen */
  var items = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("is-visible"); io.unobserve(en.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add("is-visible"); });
  }

  /* Öffnungszeiten: "Jetzt geöffnet" + heutigen Tag markieren */
  var hoursData = document.body.getAttribute("data-hours");
  if (hoursData) {
    try {
      var hours = JSON.parse(hoursData); // { "1": [["10:00","21:00"]], ... } 0 = Sonntag
      var names = ["So", "Mo", "Di", "Mi", "Do", "Fr", "Sa"];
      var now = new Date();
      var day = now.getDay();
      var mins = now.getHours() * 60 + now.getMinutes();
      var toMin = function (t) { var p = t.split(":"); return +p[0] * 60 + +p[1]; };
      var openUntil = null;
      (hours[day] || []).forEach(function (r) {
        if (mins >= toMin(r[0]) && mins < toMin(r[1])) openUntil = r[1];
      });
      var text, cls;
      if (openUntil) {
        text = "Jetzt geöffnet · bis " + openUntil + " Uhr"; cls = "is-open";
      } else {
        var next = null;
        for (var i = 0; i < 8 && !next; i++) {
          var d = (day + i) % 7;
          (hours[d] || []).some(function (r) {
            if (i > 0 || toMin(r[0]) > mins) { next = (i === 0 ? "heute" : i === 1 ? "morgen" : names[d]) + " " + r[0]; return true; }
            return false;
          });
        }
        text = "Gerade geschlossen" + (next ? " · öffnet " + next + " Uhr" : ""); cls = "is-closed";
      }
      document.querySelectorAll(".js-status").forEach(function (el) {
        el.textContent = text; el.classList.add(cls);
      });
      document.querySelectorAll(".hours tr[data-day]").forEach(function (tr) {
        if (tr.getAttribute("data-day").split(",").indexOf(String(day)) > -1) tr.classList.add("is-today");
      });
    } catch (e) { /* ignorieren */ }
  }

  /* Google Maps nach Einwilligung laden */
  document.querySelectorAll(".js-map-load").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var box = btn.closest(".map");
      var iframe = document.createElement("iframe");
      iframe.src = box.getAttribute("data-src");
      iframe.title = "Google Maps Karte";
      iframe.loading = "lazy";
      iframe.referrerPolicy = "no-referrer-when-downgrade";
      iframe.setAttribute("allowfullscreen", "");
      box.innerHTML = "";
      box.appendChild(iframe);
    });
  });

  /* Kategorie-Navigation (Karte/Preise) */
  var catLinks = document.querySelectorAll(".menu-nav a");
  if (catLinks.length && "IntersectionObserver" in window) {
    var map = {};
    catLinks.forEach(function (a) { map[a.getAttribute("href").slice(1)] = a; });
    var so = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting && map[en.target.id]) {
          catLinks.forEach(function (a) { a.classList.remove("is-active"); });
          var a = map[en.target.id];
          a.classList.add("is-active");
          a.scrollIntoView({ block: "nearest", inline: "center", behavior: reduce ? "auto" : "smooth" });
        }
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    document.querySelectorAll(".menu-section").forEach(function (s) { so.observe(s); });
  }

  /* Demo-Formular: öffnet E-Mail-Programm statt zu versenden */
  document.querySelectorAll("form[data-mailto]").forEach(function (f) {
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var data = new FormData(f), body = [];
      data.forEach(function (v, k) { if (k !== "consent") body.push(k + ": " + v); });
      window.location.href = "mailto:" + f.getAttribute("data-mailto") +
        "?subject=" + encodeURIComponent(f.getAttribute("data-subject") || "Anfrage über die Website") +
        "&body=" + encodeURIComponent(body.join("\n"));
    });
  });

  /* Jahr im Footer */
  document.querySelectorAll(".js-year").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
