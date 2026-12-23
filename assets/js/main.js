// Event delegation, so everything keeps working if content is swapped in later.
document.addEventListener('click', e => {
  const menu = e.target.closest('.menu-button');
  if (menu) menu.setAttribute('aria-expanded', document.getElementById('menu').classList.toggle('open'));

  const f = e.target.closest('[data-show]');
  if (f) {
    document.querySelectorAll('[data-show]').forEach(b => b.setAttribute('aria-pressed', b === f));
    document.querySelectorAll('.row').forEach(r => { r.hidden = f.dataset.show !== 'all' && r.dataset.category !== f.dataset.show; });
  }

  const viewer = document.querySelector('.viewer');
  const photo = e.target.closest('.album a');
  if (photo && viewer) { e.preventDefault(); show(viewer, [...document.querySelectorAll('.album a')].indexOf(photo)); viewer.showModal(); }
  const go = e.target.closest('[data-go]');
  if (go) show(viewer, +viewer.dataset.at + +go.dataset.go);
  if (e.target.closest('[data-close]')) viewer.close();
});
document.addEventListener('keydown', e => {
  const viewer = document.querySelector('.viewer[open]');
  if (viewer && (e.key === 'ArrowLeft' || e.key === 'ArrowRight')) show(viewer, +viewer.dataset.at + (e.key === 'ArrowLeft' ? -1 : 1));
});
function show(viewer, i) {
  const all = [...document.querySelectorAll('.album a')];
  i = (i + all.length) % all.length;
  viewer.dataset.at = i;
  const img = viewer.querySelector('img');
  img.src = all[i].href; img.alt = all[i].querySelector('img').alt;
}
