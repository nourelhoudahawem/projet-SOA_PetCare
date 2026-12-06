(() => {
  'use strict';

  const slides = [...document.querySelectorAll('.slide')];
  const railButtons = [...document.querySelectorAll('.rail-dot')];
  const currentLabel = document.getElementById('slide-current');
  const progressFill = document.getElementById('progress-fill');
  const previousButton = document.querySelector('.previous');
  const nextButton = document.querySelector('.next');
  const notesButton = document.querySelector('.notes-toggle');
  const fullscreenButton = document.querySelector('.fullscreen-toggle');
  let current = 0;
  let touchStartX = null;

  function closeNotes() {
    const notes = slides[current]?.querySelector('.speaker-notes');
    if (notes) notes.hidden = true;
    notesButton.setAttribute('aria-expanded', 'false');
  }

  function showSlide(index, updateHash = true) {
    const target = Math.max(0, Math.min(slides.length - 1, index));
    if (target === current && slides[target].classList.contains('active')) return;
    closeNotes();
    slides[current]?.classList.remove('active');
    slides[current]?.setAttribute('hidden', '');

    current = target;
    slides[current].removeAttribute('hidden');
    // Force a style boundary so the incoming slide transition always runs.
    void slides[current].offsetWidth;
    slides[current].classList.add('active');

    railButtons.forEach((button, i) => {
      if (i === current) {
        button.classList.add('active');
        button.setAttribute('aria-current', 'step');
      } else {
        button.classList.remove('active');
        button.removeAttribute('aria-current');
      }
    });
    currentLabel.textContent = String(current + 1).padStart(2, '0');
    progressFill.style.width = `${((current + 1) / slides.length) * 100}%`;
    previousButton.disabled = current === 0;
    nextButton.disabled = current === slides.length - 1;
    slides[current].setAttribute('aria-label', `${current + 1} sur ${slides.length} — ${slides[current].getAttribute('aria-label').split('—').slice(1).join('—').trim()}`);
    if (updateHash) history.replaceState(null, '', `#slide-${current + 1}`);
  }

  document.addEventListener('click', event => {
    const goto = event.target.closest('[data-goto]');
    if (goto) showSlide(Number(goto.dataset.goto));
  });

  previousButton.addEventListener('click', () => showSlide(current - 1));
  nextButton.addEventListener('click', () => showSlide(current + 1));

  notesButton.addEventListener('click', () => {
    const notes = slides[current].querySelector('.speaker-notes');
    const opening = notes.hidden;
    notes.hidden = !opening;
    notesButton.setAttribute('aria-expanded', String(opening));
    if (opening) notes.querySelector('.notes-close')?.focus({ preventScroll: true });
  });

  slides.forEach(slide => {
    slide.querySelector('.notes-close')?.addEventListener('click', () => {
      slide.querySelector('.speaker-notes').hidden = true;
      notesButton.setAttribute('aria-expanded', 'false');
      notesButton.focus({ preventScroll: true });
    });
  });

  async function toggleFullscreen() {
    try {
      if (document.fullscreenElement) await document.exitFullscreen();
      else await document.documentElement.requestFullscreen();
    } catch (error) {
      fullscreenButton.title = 'Le plein écran est indisponible dans ce navigateur';
    }
  }

  fullscreenButton.addEventListener('click', toggleFullscreen);
  document.addEventListener('fullscreenchange', () => {
    const active = Boolean(document.fullscreenElement);
    fullscreenButton.setAttribute('aria-label', active ? 'Quitter le plein écran' : 'Passer en plein écran');
    fullscreenButton.querySelector('span').textContent = active ? 'Quitter' : 'Plein écran';
  });

  document.addEventListener('keydown', event => {
    if (event.altKey || event.ctrlKey || event.metaKey) return;
    const tag = event.target?.tagName;
    if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || event.target?.isContentEditable) return;
    if (event.key === 'ArrowRight' || event.key === 'PageDown' || event.key === ' ') {
      event.preventDefault();
      showSlide(current + 1);
    } else if (event.key === 'ArrowLeft' || event.key === 'PageUp') {
      event.preventDefault();
      showSlide(current - 1);
    } else if (event.key === 'Home') {
      event.preventDefault();
      showSlide(0);
    } else if (event.key === 'End') {
      event.preventDefault();
      showSlide(slides.length - 1);
    } else if (event.key === 'Escape' && !document.fullscreenElement) {
      closeNotes();
    }
  });

  document.getElementById('deck').addEventListener('touchstart', event => {
    touchStartX = event.changedTouches[0].clientX;
  }, { passive: true });
  document.getElementById('deck').addEventListener('touchend', event => {
    if (touchStartX === null) return;
    const delta = event.changedTouches[0].clientX - touchStartX;
    if (Math.abs(delta) > 65) showSlide(current + (delta < 0 ? 1 : -1));
    touchStartX = null;
  }, { passive: true });

  const initial = Number(location.hash.match(/^#slide-(\d+)$/)?.[1]);
  if (Number.isInteger(initial) && initial > 0 && initial <= slides.length) {
    current = 0;
    showSlide(initial - 1, false);
  } else {
    previousButton.disabled = true;
    nextButton.disabled = false;
    progressFill.style.width = `${100 / slides.length}%`;
  }
})();
