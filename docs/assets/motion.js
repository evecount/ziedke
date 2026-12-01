/* ZIEDKE motion layer: scroll reveals, ratchet divider band, scroll progress.
   Progressive enhancement only: with no JS, everything is simply visible. */
(function () {
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ——— Ratchet divider band: K(t) → K(t+1), the house motif ——— */
  var main = document.querySelector("main");
  if (main && !document.querySelector(".ratchet-band")) {
    var band = document.createElement("div");
    band.className = "ratchet-band";
    band.setAttribute("aria-hidden", "true");
    var seq = "";
    for (var i = 0; i < 6; i++) seq += "<span>K(t) &rarr; K(t+1) &nbsp;&middot;&nbsp; &Delta;&beta;(t) &nbsp;&middot;&nbsp; SHA3-256 &nbsp;&middot;&nbsp; HKDF &nbsp;&middot;&nbsp; ML-KEM &nbsp;&middot;&nbsp; </span>";
    band.innerHTML = '<div class="ratchet-track">' + seq + seq + "</div>";
    var anchor = main.querySelector(".hero") || main.querySelector("h1");
    if (anchor && anchor.parentNode === main) anchor.after(band);
    else if (anchor && anchor.closest("main")) anchor.closest("section, div").after(band);
    else main.prepend(band);
  }

  /* ——— Scroll progress hairline ——— */
  var bar = document.createElement("div");
  bar.className = "scroll-progress";
  document.body.appendChild(bar);
  var ticking = false;
  function paint() {
    var h = document.documentElement;
    var max = h.scrollHeight - h.clientHeight;
    bar.style.transform = "scaleX(" + (max > 0 ? h.scrollTop / max : 0) + ")";
    ticking = false;
  }
  window.addEventListener("scroll", function () {
    if (!ticking) { ticking = true; requestAnimationFrame(paint); }
  }, { passive: true });
  paint();

  if (reduced || !("IntersectionObserver" in window)) return;

  /* ——— Scroll reveals ——— */
  document.documentElement.classList.add("js-motion");
  var targets = main
    ? main.querySelectorAll("h2, .card, .proof, .offer, .steps li, table, .quote, .eq, form, img.pageimg, .faq h3, .trustbar")
    : [];
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting) { e.target.classList.add("rv-in"); io.unobserve(e.target); }
    });
  }, { threshold: 0.1, rootMargin: "0px 0px -6% 0px" });
  var group = 0, lastTop = -1;
  targets.forEach(function (el) {
    el.classList.add("rv");
    var top = el.getBoundingClientRect().top;
    if (Math.abs(top - lastTop) > 40) { group = 0; lastTop = top; }
    el.style.setProperty("--rvd", Math.min(group++, 5) * 70 + "ms");
    io.observe(el);
  });
})();
