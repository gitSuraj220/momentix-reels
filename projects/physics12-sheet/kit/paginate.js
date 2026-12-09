// Flow sections + cards through A4 pages in order. Section bands become header cards; a card that doesn't fit starts a new page.
function paginate(docTitle) {
  const old = [...document.querySelectorAll('.pg')]; const hd = old[0].querySelector('.hd');
  const items = [];
  old.forEach(p => { const b = p.querySelector('.band'); const card = document.createElement('div'); card.className = 'secbox'; card.innerHTML = b.innerHTML; items.push(card); p.querySelectorAll('.box').forEach(x => items.push(x)) });
  old.forEach(p => p.remove());
  let pageNo = 0;
  const newPage = withHd => { const pg = document.createElement('div'); pg.className = 'pg'; if (withHd) pg.appendChild(hd);
    const cols = document.createElement('div'); cols.className = 'cols'; pg.appendChild(cols);
    const f = document.createElement('div'); f.className = 'foot'; pg.appendChild(f); document.body.appendChild(pg); pageNo++;
    f.innerHTML = `<span>${docTitle}</span><span>Page ${pageNo}</span>`;
    cols.style.columnFill = 'auto'; cols.style.height = (f.getBoundingClientRect().top - cols.getBoundingClientRect().top - 8) + 'px'; return pg };
  const fits = pg => { const c = pg.querySelector('.cols'); return c.scrollWidth <= c.clientWidth + 2 };
  let pg = newPage(true);
  items.forEach((it, idx) => { if (idx > 0 && it.classList.contains('secbox')) pg = newPage(false); const c = pg.querySelector('.cols'); c.appendChild(it); if (!fits(pg)) { it.remove(); pg = newPage(false); pg.querySelector('.cols').appendChild(it) } });
  document.querySelectorAll('.pg').forEach(p => { if (!p.querySelector('.cols').children.length && !p.querySelector('.hd')) p.remove(); });
  document.querySelectorAll('.pg').forEach((p, i) => { p.querySelector('.foot').innerHTML = `<span>${docTitle}</span><span>Page ${i + 1}</span>`; });
  document.querySelectorAll('.pg .cols').forEach(c => { c.style.columnFill = 'balance'; c.style.height = 'auto'; });
  // keep a section header with its first card
  document.querySelectorAll('.pg').forEach((p, i, all) => { const c = p.querySelector('.cols'); const last = c.lastElementChild;
    if (last && last.classList.contains('secbox') && all[i + 1]) all[i + 1].querySelector('.cols').prepend(last) });
}
