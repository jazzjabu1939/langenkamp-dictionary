(() => {
  'use strict';
  const panel = document.getElementById('ts-filter');
  if (!panel) return;
  const query = document.getElementById('ts-query');
  const category = document.getElementById('ts-category');
  const entries = [...document.querySelectorAll('.ts-entry')];
  const text = new Map(entries.map(e => [e, e.textContent.toLocaleLowerCase()]));
  const apply = () => {
    const words = query.value.trim().toLocaleLowerCase().split(/\s+/).filter(Boolean);
    let count = 0;
    entries.forEach(e => {
      e.hidden = (category.value && e.dataset.category !== category.value) || !words.every(w => text.get(e).includes(w));
      if (!e.hidden) count++;
    });
    document.querySelectorAll('.ts-letter').forEach(s => { s.hidden = ![...s.querySelectorAll('.ts-entry')].some(e => !e.hidden); });
    document.getElementById('ts-count').textContent = `${count} of ${entries.length} entries`;
    document.getElementById('ts-empty').hidden = count !== 0;
  };
  const clear = () => { query.value = ''; category.value = ''; apply(); };
  query.addEventListener('input', apply);
  category.addEventListener('change', apply);
  document.getElementById('ts-reset').addEventListener('click', () => { clear(); query.focus(); });
  // Following a related/category/alphabetical link reveals its target even under a filter.
  const revealHash = () => { if (location.hash && document.getElementById(location.hash.slice(1))) { clear(); document.getElementById(location.hash.slice(1)).scrollIntoView(); } };
  window.addEventListener('hashchange', revealHash);
  document.querySelector('.ts-project').addEventListener('click', event => {
    const a = event.target.closest('a');
    if (a && new URL(a.href).pathname === location.pathname && new URL(a.href).hash) clear();
  });
  panel.hidden = false;
  apply();
  revealHash();
})();
