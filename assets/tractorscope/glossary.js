(() => {
  'use strict';
  const panel = document.getElementById('ts-filter');
  if (!panel) return;
  const query = document.getElementById('ts-query');
  const category = document.getElementById('ts-category');
  const entries = [...document.querySelectorAll('.ts-entry')];
  const text = new Map(entries.map(e => [e, e.textContent.toLocaleLowerCase()]));
  const notice = document.getElementById('ts-jump-notice');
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
  const save = () => {
    const url = new URL(location.href);
    query.value ? url.searchParams.set('q', query.value) : url.searchParams.delete('q');
    category.value ? url.searchParams.set('category', category.value) : url.searchParams.delete('category');
    history.replaceState({...history.state, ts: true, y: scrollY}, '', url);
  };
  const restore = () => {
    const url = new URL(location.href);
    query.value = url.searchParams.get('q') || '';
    category.value = url.searchParams.get('category') || '';
    apply();
    notice.hidden = !history.state?.jump;
    if (history.state?.ts) requestAnimationFrame(() => scrollTo(0, history.state.y || 0));
  };
  const edit = () => { notice.hidden = true; history.replaceState({...history.state, jump: false}, ''); apply(); save(); };
  query.addEventListener('input', edit);
  category.addEventListener('change', edit);
  document.getElementById('ts-reset').addEventListener('click', () => { query.value = ''; category.value = ''; edit(); query.focus(); });
  document.getElementById('ts-return').addEventListener('click', () => history.back());
  document.querySelector('.ts-project').addEventListener('click', event => {
    const a = event.target.closest('a');
    if (!a || event.button || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    const url = new URL(a.href);
    if (url.origin !== location.origin || url.pathname !== location.pathname || !url.hash) return;
    const target = document.getElementById(decodeURIComponent(url.hash.slice(1)));
    if (!target) return;
    event.preventDefault();
    save();
    url.search = '';
    history.pushState({ts: true, jump: true, y: 0}, '', url);
    query.value = ''; category.value = ''; apply(); notice.hidden = false;
    target.scrollIntoView();
    history.replaceState({...history.state, y: scrollY}, '');
  });
  window.addEventListener('popstate', restore);
  window.addEventListener('pagehide', save);
  window.addEventListener('pageshow', restore);
  panel.hidden = false;
  restore();
  if (!history.state?.ts && location.hash) {
    const target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (target && !target.hidden) target.scrollIntoView();
  }
  save();
})();
