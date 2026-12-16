/* Native interactions for the lab layout; no external script dependencies. */
(() => {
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
