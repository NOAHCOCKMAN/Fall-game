{
  // tabs: the page shows the tab named in the address (#cub-corner by default)
  const tabs = [...document.querySelectorAll('.tab')], panels = [...document.querySelectorAll('.panel')];
  const show = () => {
    const name = tabs.some(t => '#' + t.dataset.tab === location.hash) ? location.hash.slice(1) : 'cub-corner';
    tabs.forEach(t => t.dataset.tab === name ? t.setAttribute('aria-current', 'page') : t.removeAttribute('aria-current'));
    panels.forEach(p => p.classList.toggle('show', p.dataset.panel === name));
  };
  addEventListener('hashchange', show); show();
  // search the shelves on this page
  const q = document.getElementById('plq');
  q.addEventListener('input', () => {
    const v = q.value.trim().toLowerCase();
    document.querySelectorAll('.item').forEach(i => { i.style.display = !v || i.textContent.toLowerCase().includes(v) ? '' : 'none'; });
  });
}
