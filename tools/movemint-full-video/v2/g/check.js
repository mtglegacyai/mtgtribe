// window.CHECK(t): render the scene at time t and report layout problems.
// Checks every visible element that is a direct child of #root (and any element with data-chk) for:
//   - "out": its box leaves the safe area (36 px inside the 940 x 1175 card)
//   - "overlap": two visible boxes intersect (more than 3 px both ways)
//   - "small": visible text smaller than 34 px (font-size after transforms are ignored)
// Mark a purely decorative element with data-deco (glows, particles, background shapes): it is skipped.
// Mark elements that are designed to sit on top of each other with the same data-grp="name": pairs inside one group are skipped.
// A child placed on purpose inside a container should be inside that container in the DOM (only direct children of #root are compared).
window.CHECK = (t, margin = 36) => {
  window.R(t);
  const vis = d => { for (let e = d; e && e !== document.body; e = e.parentElement) { const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity < 0.06) return false; } return true; };
  const els = [...document.querySelectorAll('#root > *, [data-chk]')].filter(d => !d.hasAttribute('data-deco') && vis(d));
  const box = d => { const r = d.getBoundingClientRect(); return { x: r.left, y: r.top, r: r.right, b: r.bottom, w: r.width, h: r.height }; };
  const name = d => (d.id ? '#' + d.id : '') + (d.className && typeof d.className === 'string' ? '.' + d.className.split(' ').join('.') : '') + ' "' + (d.textContent || '').trim().slice(0, 24) + '"';
  const out = [], B = els.map(box);
  els.forEach((d, i) => { const b = B[i]; if (b.w < 1 || b.h < 1) return;
    if (b.x < margin - 0.5 || b.y < margin - 0.5 || b.r > CW - margin + 0.5 || b.b > CH - margin + 0.5) out.push(`out ${name(d)} [${b.x | 0},${b.y | 0},${b.r | 0},${b.b | 0}]`); });
  for (let i = 0; i < els.length; i++) for (let j = i + 1; j < els.length; j++) {
    const a = B[i], b = B[j]; if (a.w < 1 || b.w < 1) continue;
    const gi = els[i].getAttribute('data-grp'), gj = els[j].getAttribute('data-grp'); if (gi && gi === gj) continue;
    if (els[i].contains(els[j]) || els[j].contains(els[i])) continue;
    const ox = Math.min(a.r, b.r) - Math.max(a.x, b.x), oy = Math.min(a.b, b.b) - Math.max(a.y, b.y);
    if (ox > 3 && oy > 3) out.push(`overlap ${name(els[i])} x ${name(els[j])} (${ox | 0}x${oy | 0})`); }
  document.querySelectorAll('#root *').forEach(d => { if (!d.childNodes.length || ![...d.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) return;
    if (!vis(d) || d.closest('[data-deco]')) return; const fs = parseFloat(getComputedStyle(d).fontSize); if (fs < 34) out.push(`small ${fs}px ${name(d)}`); });
  return [...new Set(out)];
};
