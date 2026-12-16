(async () => {
  await document.fonts.ready;
  const R = (el) => el.getBoundingClientRect();
  const inter = (a, b) => Math.max(0, Math.min(a.right, b.right) - Math.max(a.left, b.left)) *
                          Math.max(0, Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top));
  const contains = (o, i) => i.left >= o.left - 0.5 && i.right <= o.right + 0.5 && i.top >= o.top - 0.5 && i.bottom <= o.bottom + 0.5;
  // unexpected text: every non-blank text node must sit in a [data-seg] or a .placeholder
  const stray = [];
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (let n; (n = walker.nextNode());) {
    if (!n.textContent.trim()) continue;
    const p = n.parentElement;
    if (p.closest("script")) continue;
    if (!p.closest("[data-seg]") && !p.closest(".placeholder")) stray.push(n.textContent.trim().slice(0, 20));
  }
  const report = { cards: [], rendered: [], stray };
  document.querySelectorAll(".card").forEach((card, ci) => {
    const cr = R(card);
    const texts = [...card.querySelectorAll("[data-seg], .placeholder")];
    const figs = [...card.querySelectorAll(".fig, .photo")];
    const problems = [];
    texts.forEach((t, i) => {
      const r = R(t);
      if (!contains(cr, r)) problems.push(`text ${i} outside card`);
      // HTML text must stay inside its own section; SVG labels/placeholder must stay inside their figure
      const box = t.closest(".fig, .photo") || t.closest(".sec");
      if (box && !contains(R(box), r)) problems.push(`text ${i} overflows its box`);
      texts.forEach((u, j) => { if (j > i && inter(r, R(u)) > 1) problems.push(`text ${i} overlaps text ${j}`); });
      if (!t.closest(".fig, .photo")) figs.forEach((f, k) => { if (inter(r, R(f)) > 1) problems.push(`text ${i} overlaps figure ${k}`); });
    });
    figs.forEach((f, k) => {
      const box = f.closest(".sec") || card;
      if (!contains(R(box), R(f))) problems.push(`figure ${k} outside its section`);
    });
    // empty height: rows inside the card's padding not covered by any text or figure
    const pad = parseFloat(getComputedStyle(card).paddingTop);
    const top = cr.top + pad, bottom = cr.bottom - pad;
    const covered = new Uint8Array(Math.round(bottom - top));
    [...texts, ...figs, ...card.querySelectorAll("li")].forEach((el) => {
      const r = R(el);
      for (let y = Math.max(0, Math.floor(r.top - top)); y < Math.min(covered.length, Math.ceil(r.bottom - top)); y++) covered[y] = 1;
    });
    const empty = 1 - covered.reduce((a, b) => a + b, 0) / covered.length;
    // empty space inside each step list (list shorter than its figure)
    const listSlack = [...card.querySelectorAll("ol")].map((ol) => {
      const lis = [...ol.querySelectorAll("li")];
      const used = lis.reduce((a, li) => a + R(li).height, 0);
      return +(1 - used / R(ol).height).toFixed(2);
    });
    report.cards.push({ card: ci + 1, fs: getComputedStyle(card).getPropertyValue("--fs") || "42px", w: cr.width, h: cr.height, empty: +empty.toFixed(3), listSlack, problems });
  });
  document.querySelectorAll("[data-seg]").forEach((el) => report.rendered.push(el.textContent));
  const pre = document.createElement("pre");
  pre.id = "report";
  pre.textContent = JSON.stringify(report);
  document.body.appendChild(pre);
})();
