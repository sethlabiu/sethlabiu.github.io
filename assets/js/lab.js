/* Native interactions for the lab layout; no external script dependencies. */
(() => {
  const root = document.documentElement;
  const preference = window.matchMedia('(prefers-color-scheme: dark)');
  const toggle = document.querySelector('#theme-toggle');
  let savedTheme;

  try {
    savedTheme = localStorage.getItem('theme');
  } catch (_) {
    // Theme switching still works when persistent storage is unavailable.
  }

  function applyTheme(theme) {
    if (theme === 'dark') root.setAttribute('data-theme', 'dark');
    else root.removeAttribute('data-theme');
    if (toggle) toggle.setAttribute('aria-pressed', String(theme === 'dark'));
  }

  applyTheme(savedTheme === 'dark' || savedTheme === 'light'
    ? savedTheme : (preference.matches ? 'dark' : 'light'));

  if (toggle) toggle.addEventListener('click', () => {
    savedTheme = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    applyTheme(savedTheme);
    try { localStorage.setItem('theme', savedTheme); } catch (_) { /* Optional storage. */ }
  });

  preference.addEventListener('change', (event) => {
    if (savedTheme !== 'dark' && savedTheme !== 'light') {
      applyTheme(event.matches ? 'dark' : 'light');
    }
  });

  const menu = document.querySelector('.lab-mobile-menu');
  if (menu) menu.addEventListener('keydown', (event) => {
    if (event.key === 'Escape') {
      menu.open = false;
      menu.querySelector('summary').focus();
    }
  });

  const photoViewer = document.querySelector('#lab-photo-viewer');
  if (photoViewer && typeof photoViewer.showModal === 'function') {
    const fullPhoto = photoViewer.querySelector('img');
    const photoTitle = photoViewer.querySelector('#lab-photo-viewer-title');
    let photoTrigger;

    document.querySelectorAll('.lab-social-gallery a').forEach((link) => {
      link.addEventListener('click', (event) => {
        if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
        event.preventDefault();
        photoTrigger = link;
        fullPhoto.src = link.href;
        fullPhoto.alt = link.querySelector('img').alt;
        photoTitle.textContent = link.dataset.photoTitle;
        photoViewer.showModal();
        document.body.classList.add('lab-photo-open');
      });
    });

    photoViewer.querySelector('button').addEventListener('click', () => photoViewer.close());
    photoViewer.addEventListener('click', (event) => {
      const bounds = photoViewer.getBoundingClientRect();
      if (event.target === photoViewer && (event.clientX < bounds.left || event.clientX > bounds.right || event.clientY < bounds.top || event.clientY > bounds.bottom)) photoViewer.close();
    });
    photoViewer.addEventListener('close', () => {
      document.body.classList.remove('lab-photo-open');
      fullPhoto.removeAttribute('src');
      if (photoTrigger) photoTrigger.focus();
    });
  }
})();
