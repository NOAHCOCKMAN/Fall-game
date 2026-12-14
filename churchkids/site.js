{
  const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
  const header = $('#top');
  const onScroll = () => header.classList.toggle('solid', 'solid' in document.body.dataset || scrollY > 40);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  // carousel dots follow the scroll position; clicking a dot scrolls to that card
  const rail = $('#rail'), cards = $$('#rail .card'), dots = $('#dots');
  if (rail && dots) {
  dots.innerHTML = cards.map((c, i) => `<button aria-label="Show update ${i + 1}"></button>`).join('');
  const dotBtns = [...dots.children];
  const markDot = () => {
    const i = Math.round(rail.scrollLeft / (cards[0].offsetWidth + 16));
    dotBtns.forEach((d, k) => d.setAttribute('aria-current', k === Math.min(i, cards.length - 1)));
  };
  rail.addEventListener('scroll', markDot, { passive: true }); markDot();
  dotBtns.forEach((d, i) => d.addEventListener('click', () => rail.scrollTo({ left: cards[i].offsetLeft - rail.offsetLeft, behavior: 'smooth' })));
  rail.addEventListener('keydown', e => {
    if (e.key === 'ArrowRight') rail.scrollBy({ left: cards[0].offsetWidth + 16, behavior: 'smooth' });
    if (e.key === 'ArrowLeft') rail.scrollBy({ left: -(cards[0].offsetWidth + 16), behavior: 'smooth' });
  });
  }

  // the game opens in a window on the page
  const win = $('#gameWin'), frame = $('#gameFrame');
  $$('[data-play]').forEach(el => el.addEventListener('click', e => {
    e.preventDefault();
    setMenu(false);
    frame.src = 'games/lumberman/index.html';
    win.showModal(); frame.focus();
  }));
  const closeGame = () => { win.close(); };
  $('#gameClose').addEventListener('click', closeGame);
  addEventListener('message', e => { if (e.data === 'closeGame' && win.open) closeGame(); });
  win.addEventListener('close', () => { frame.src = 'about:blank'; });
  win.addEventListener('click', e => { if (e.target === win) closeGame(); });

  // side menu
  const menu = $('#menu'), menuBtn = $('#menuBtn');
  const setMenu = open => { menu.classList.toggle('open', open); menuBtn.setAttribute('aria-expanded', open); menu.setAttribute('aria-hidden', !open); };
  menuBtn.addEventListener('click', () => setMenu(true));
  $('#menuClose').addEventListener('click', () => setMenu(false));
  $$('#menu a').forEach(a => a.addEventListener('click', () => setMenu(false)));
  addEventListener('keydown', e => { if (e.key === 'Escape') setMenu(false); });

  // pages that don't exist yet say so
  const toast = $('#toast'); let tt;
  const say = msg => { toast.textContent = msg; toast.classList.add('show'); clearTimeout(tt); tt = setTimeout(() => toast.classList.remove('show'), 2200); };
  $$('[data-soon]').forEach(el => el.addEventListener('click', e => { e.preventDefault(); say(el.dataset.soon); }));

  // search: jump to the first part of the page that mentions the words
  for (const box of [$('#q'), $('#q2')]) box.addEventListener('keydown', e => {
    if (e.key !== 'Enter') return;
    const q = e.target.value.trim().toLowerCase(); if (!q) return;
    const hit = $$('main section, footer').find(s => s.textContent.toLowerCase().includes(q));
    if (hit) { setMenu(false); hit.scrollIntoView({ behavior: 'smooth' }); } else say('Nothing found for "' + e.target.value.trim() + '".');
  });
}
