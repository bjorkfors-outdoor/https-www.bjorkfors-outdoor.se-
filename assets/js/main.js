// ===== Mobile menu toggle =====
const menuButton = document.getElementById('mobile-menu-button');
const menuPanel = document.getElementById('mobile-menu');
const iconOpen = document.getElementById('icon-menu-open');
const iconClose = document.getElementById('icon-menu-close');
const langButton = document.getElementById('lang-button');
const langMenu = document.getElementById('lang-menu');

// Beide Klappmenues haengen in derselben Kopfzeile und wuerden sich sonst
// ueberlagern. Sie schliessen sich deshalb gegenseitig: wer eines oeffnet,
// meint nie das andere.
let closeMobileMenu = () => {};
let closeLangMenu = () => {};

if (menuButton && menuPanel) {
  let menuCloseTimer = null;

  const setMenuState = (open) => {
    menuButton.setAttribute('aria-expanded', String(open));
    menuButton.setAttribute('aria-label', open ? 'Hauptmenü schließen' : 'Hauptmenü öffnen');
    if (iconOpen) iconOpen.classList.toggle('hidden', open);
    if (iconClose) iconClose.classList.toggle('hidden', !open);
  };

  const openMobileMenu = () => {
    closeLangMenu();
    clearTimeout(menuCloseTimer);
    menuPanel.classList.remove('hidden', 'is-closing');
    void menuPanel.offsetWidth; // reflow, damit die Transition ab dem Startzustand greift
    menuPanel.classList.add('is-open');
    setMenuState(true);
  };

  closeMobileMenu = () => {
    if (menuPanel.classList.contains('hidden')) return;
    menuPanel.classList.remove('is-open');
    menuPanel.classList.add('is-closing');
    clearTimeout(menuCloseTimer);
    menuCloseTimer = setTimeout(() => {
      menuPanel.classList.add('hidden');
      menuPanel.classList.remove('is-closing');
    }, 200);
    setMenuState(false);
  };

  menuButton.addEventListener('click', () => {
    const isOpen = menuButton.getAttribute('aria-expanded') === 'true';
    isOpen ? closeMobileMenu() : openMobileMenu();
  });
}

// ===== Language dropdown =====
if (langButton && langMenu) {
  let langCloseTimer = null;

  const openLangMenu = () => {
    closeMobileMenu();
    clearTimeout(langCloseTimer);
    langMenu.classList.remove('hidden', 'is-closing');
    void langMenu.offsetWidth; // reflow, damit die Transition ab dem Startzustand greift
    langMenu.classList.add('is-open');
    langButton.setAttribute('aria-expanded', 'true');
  };

  closeLangMenu = () => {
    if (langMenu.classList.contains('hidden')) return;
    langMenu.classList.remove('is-open');
    langMenu.classList.add('is-closing');
    langButton.setAttribute('aria-expanded', 'false');
    clearTimeout(langCloseTimer);
    langCloseTimer = setTimeout(() => {
      langMenu.classList.add('hidden');
      langMenu.classList.remove('is-closing');
    }, 120);
  };

  langButton.addEventListener('click', (e) => {
    e.stopPropagation();
    const isOpen = langButton.getAttribute('aria-expanded') === 'true';
    isOpen ? closeLangMenu() : openLangMenu();
  });
  document.addEventListener('click', () => {
    if (langButton.getAttribute('aria-expanded') === 'true') closeLangMenu();
  });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && langButton.getAttribute('aria-expanded') === 'true') {
      closeLangMenu();
      langButton.focus();
    }
  });
}

// ===== Scroll-reveal for [data-animate] =====
const revealTargets = document.querySelectorAll('[data-animate]');

if (revealTargets.length) {
  const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  if (prefersReducedMotion) {
    revealTargets.forEach((el) => el.classList.add('is-visible'));
  } else {
    const observer = new IntersectionObserver(
      (entries, obs) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-visible');
            obs.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.15, rootMargin: '0px 0px -10% 0px' }
    );
    revealTargets.forEach((el) => observer.observe(el));
  }
}

// ===== Review slider controls =====
const reviewTrack = document.getElementById('review-track');
const reviewPrev = document.getElementById('review-prev');
const reviewNext = document.getElementById('review-next');

if (reviewTrack && reviewPrev && reviewNext) {
  const cards = () => Array.from(reviewTrack.querySelectorAll('.review-card'));

  // Karte, die dem linken Rand des Sichtfensters am naechsten liegt
  const currentIndex = () => {
    const list = cards();
    let best = 0;
    let bestDistance = Infinity;
    list.forEach((card, i) => {
      const distance = Math.abs(card.offsetLeft - reviewTrack.scrollLeft);
      if (distance < bestDistance) {
        bestDistance = distance;
        best = i;
      }
    });
    return best;
  };

  const scrollByCard = (direction) => {
    const list = cards();
    if (!list.length) return;
    const index = Math.min(list.length - 1, Math.max(0, currentIndex() + direction));
    // Ziel ist die Kartenposition selbst statt einer berechneten Breite - so
    // landet der Track immer exakt auf einem Snap-Punkt. Am rechten Ende auf die
    // maximale Scrollposition begrenzen, damit der Pfeil dort sauber ausgraut.
    const maxScroll = reviewTrack.scrollWidth - reviewTrack.clientWidth;
    reviewTrack.scrollTo({ left: Math.min(list[index].offsetLeft, maxScroll), behavior: 'smooth' });
  };

  // Pfeile ausgrauen, sobald Anfang bzw. Ende erreicht ist
  const syncArrows = () => {
    const atStart = reviewTrack.scrollLeft <= 1;
    const atEnd = reviewTrack.scrollLeft >= reviewTrack.scrollWidth - reviewTrack.clientWidth - 1;
    reviewPrev.disabled = atStart;
    reviewNext.disabled = atEnd;
    reviewPrev.classList.toggle('opacity-30', atStart);
    reviewNext.classList.toggle('opacity-30', atEnd);
  };

  reviewPrev.addEventListener('click', () => scrollByCard(-1));
  reviewNext.addEventListener('click', () => scrollByCard(1));
  reviewTrack.addEventListener('scroll', syncArrows, { passive: true });
  window.addEventListener('resize', syncArrows);
  syncArrows();
}

// ===== Header elevation on scroll =====
const siteHeader = document.getElementById('site-header');
if (siteHeader) {
  const onScroll = () => siteHeader.classList.toggle('is-scrolled', window.scrollY > 8);
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
}

// ===== Interactive slideshow: autoplay + arrows + dots + swipe =====
// Opt-in via [data-slideshow-root] on the wrapping section/container, which must
// also hold the .fade-slide images plus [data-slide-prev], [data-slide-next] and
// [data-slide-dots] controls somewhere inside it.
const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

document.querySelectorAll('[data-slideshow-root]').forEach((root) => {
  const slides = Array.from(root.querySelectorAll('.fade-slide'));
  if (slides.length < 2) return;

  let i = Math.max(0, slides.findIndex((s) => s.classList.contains('is-active')));

  const prevBtn = root.querySelector('[data-slide-prev]');
  const nextBtn = root.querySelector('[data-slide-next]');
  const dotsWrap = root.querySelector('[data-slide-dots]');
  const dots = [];

  const dotLabel = root.getAttribute('data-dot-label') || 'Bild {n} von {total} anzeigen';

  if (dotsWrap) {
    slides.forEach((_, idx) => {
      // Tippflaeche und sichtbarer Punkt sind getrennt: der Punkt bleibt 6px klein,
      // die Schaltflaeche darum herum ist 44px hoch und damit auf dem Handy treffbar.
      const dot = document.createElement('button');
      dot.type = 'button';
      dot.setAttribute('aria-label', dotLabel.replace('{n}', idx + 1).replace('{total}', slides.length));
      dot.className = 'group grid h-11 w-5 place-items-center rounded-full focus:outline-none focus-visible:ring-2 focus-visible:ring-cream';
      const kern = document.createElement('span');
      // Breite kommt aus dem Stylesheet ueber aria-current, siehe src/tailwind-input.css
      kern.className = 'block h-1.5 rounded-full bg-cream/50 group-hover:bg-cream';
      dot.appendChild(kern);
      dot.addEventListener('click', () => goTo(idx));
      dotsWrap.appendChild(dot);
      dots.push({ btn: dot, kern });
    });
  }

  const render = () => {
    slides.forEach((s, idx) => s.classList.toggle('is-active', idx === i));
    dots.forEach(({ btn, kern }, idx) => {
      const active = idx === i;
      kern.classList.toggle('bg-cream', active);
      kern.classList.toggle('bg-cream/50', !active);
      btn.setAttribute('aria-current', active ? 'true' : 'false');
    });
  };

  let timer;
  const restartAutoplay = () => {
    if (prefersReducedMotion) return;
    clearInterval(timer);
    timer = setInterval(() => goTo(i + 1), 3000);
  };

  function goTo(idx) {
    i = (idx + slides.length) % slides.length;
    render();
    restartAutoplay();
  }

  if (prevBtn) prevBtn.addEventListener('click', () => goTo(i - 1));
  if (nextBtn) nextBtn.addEventListener('click', () => goTo(i + 1));

  let touchStartX = null;
  root.addEventListener('touchstart', (e) => { touchStartX = e.changedTouches[0].clientX; }, { passive: true });
  root.addEventListener('touchend', (e) => {
    if (touchStartX === null) return;
    const delta = e.changedTouches[0].clientX - touchStartX;
    if (Math.abs(delta) > 40) goTo(delta < 0 ? i + 1 : i - 1);
    touchStartX = null;
  }, { passive: true });

  render();
  restartAutoplay();
});
