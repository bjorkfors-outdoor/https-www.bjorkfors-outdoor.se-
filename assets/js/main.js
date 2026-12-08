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

/* ---- Bild-Vergrößerung (Lightbox) ----
   Jedes <img data-gross="…"> wird anklickbar und öffnet die Großfassung (ganzes Foto, ohne Zuschnitt).
   Geblättert wird innerhalb derselben Liste (<ul>): Pfeile, Pfeiltasten oder Wischen. Esc/X/Klick daneben schließt. */
(function () {
  var TEXTE = {
    sv: ['Förstora bild', 'Stäng', 'Föregående bild', 'Nästa bild'],
    de: ['Bild vergrößern', 'Schließen', 'Vorheriges Bild', 'Nächstes Bild'],
    en: ['Enlarge image', 'Close', 'Previous image', 'Next image'],
    nl: ['Afbeelding vergroten', 'Sluiten', 'Vorige afbeelding', 'Volgende afbeelding']
  };
  var PFEIL = '<svg width="22" height="22" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="%s" /></svg>';
  var CSS =
    'img[data-gross]{cursor:zoom-in}' +
    '.lb{position:fixed;inset:0;width:100%;height:100%;max-width:none;max-height:none;margin:0;padding:0;border:0;background:rgba(8,20,13,.97);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);color:#f5f1ea;overflow:hidden}' +
    '.lb::backdrop{background:transparent}' +
    '.lb-fig{margin:0;box-sizing:border-box;width:100%;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:68px 12px 84px}' +
    '.lb-img{display:block;max-width:100%;max-height:calc(100% - 44px);object-fit:contain;border-radius:10px;user-select:none}' +
    '.lb-cap{margin-top:14px;max-width:40rem;text-align:center;font:400 14px/1.45 Inter,system-ui,sans-serif;color:rgba(245,241,234,.75)}' +
    '.lb-btn{position:absolute;width:46px;height:46px;border:0;border-radius:999px;background:rgba(245,241,234,.14);color:#f5f1ea;display:flex;align-items:center;justify-content:center;cursor:pointer;transition:background .2s}' +
    '.lb-btn:hover{background:rgba(245,241,234,.28)}' +
    '.lb-btn:focus-visible{outline:2px solid #f5f1ea;outline-offset:3px}' +
    '.lb-zu{top:12px;right:12px}' +
    '.lb-zurueck{left:16px;bottom:18px}.lb-vor{right:16px;bottom:18px}' +
    '@media (min-width:768px){.lb-fig{padding:72px 96px 28px}.lb-zu{top:20px;right:24px}' +
      '.lb-zurueck,.lb-vor{bottom:auto;top:50%;transform:translateY(-50%)}.lb-zurueck{left:24px}.lb-vor{right:24px}}';

  function init() {
    var bilder = [].slice.call(document.querySelectorAll('img[data-gross]'));
    if (!bilder.length || typeof HTMLDialogElement === 'undefined') return;
    var t = TEXTE[(document.documentElement.lang || 'sv').slice(0, 2)] || TEXTE.sv;

    var stil = document.createElement('style');
    stil.textContent = CSS;
    document.head.appendChild(stil);

    var dlg = document.createElement('dialog');
    dlg.className = 'lb';
    dlg.setAttribute('aria-label', t[0]);
    dlg.innerHTML =
      '<figure class="lb-fig"><img class="lb-img" alt=""><figcaption class="lb-cap"></figcaption></figure>' +
      '<button type="button" class="lb-btn lb-zu" aria-label="' + t[1] + '">' + PFEIL.replace('%s', 'M6 18L18 6M6 6l12 12') + '</button>' +
      '<button type="button" class="lb-btn lb-zurueck" aria-label="' + t[2] + '">' + PFEIL.replace('%s', 'M15.75 19.5L8.25 12l7.5-7.5') + '</button>' +
      '<button type="button" class="lb-btn lb-vor" aria-label="' + t[3] + '">' + PFEIL.replace('%s', 'M8.25 4.5l7.5 7.5-7.5 7.5') + '</button>';
    document.body.appendChild(dlg);

    var gross = dlg.querySelector('.lb-img');
    var text = dlg.querySelector('.lb-cap');
    var zurueck = dlg.querySelector('.lb-zurueck');
    var vor = dlg.querySelector('.lb-vor');
    var gruppe = [], pos = 0;

    function zeige(i) {
      pos = (i + gruppe.length) % gruppe.length;
      var b = gruppe[pos];
      gross.src = b.getAttribute('data-gross');
      gross.alt = b.alt;
      text.textContent = b.alt + (gruppe.length > 1 ? '  ·  ' + (pos + 1) + ' / ' + gruppe.length : '');
      zurueck.hidden = vor.hidden = gruppe.length < 2;
      // nächstes Bild schon vorladen, damit das Blättern ohne Wartezeit klappt
      if (gruppe.length > 1) { new Image().src = gruppe[(pos + 1) % gruppe.length].getAttribute('data-gross'); }
    }
    function oeffne(b) {
      var liste = b.closest('ul') || document.body;
      gruppe = [].slice.call(liste.querySelectorAll('img[data-gross]'));
      zeige(gruppe.indexOf(b));
      dlg.showModal();
      document.documentElement.style.overflow = 'hidden';
    }

    bilder.forEach(function (b) {
      b.tabIndex = 0;
      b.setAttribute('role', 'button');
      b.setAttribute('aria-label', t[0] + ': ' + b.alt);
      b.addEventListener('click', function () { oeffne(b); });
      b.addEventListener('keydown', function (e) {
        if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); oeffne(b); }
      });
    });

    dlg.querySelector('.lb-zu').addEventListener('click', function () { dlg.close(); });
    zurueck.addEventListener('click', function () { zeige(pos - 1); });
    vor.addEventListener('click', function () { zeige(pos + 1); });
    dlg.addEventListener('click', function (e) {
      if (e.target === dlg || e.target.classList.contains('lb-fig')) dlg.close();
    });
    dlg.addEventListener('keydown', function (e) {
      if (gruppe.length < 2) return;
      if (e.key === 'ArrowLeft') zeige(pos - 1);
      if (e.key === 'ArrowRight') zeige(pos + 1);
    });
    dlg.addEventListener('close', function () {
      document.documentElement.style.overflow = '';
      gross.removeAttribute('src');
    });

    var startX = null;
    dlg.addEventListener('touchstart', function (e) { startX = e.touches[0].clientX; }, { passive: true });
    dlg.addEventListener('touchend', function (e) {
      if (startX === null || gruppe.length < 2) return;
      var dx = e.changedTouches[0].clientX - startX;
      if (Math.abs(dx) > 50) zeige(pos + (dx < 0 ? 1 : -1));
      startX = null;
    }, { passive: true });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
