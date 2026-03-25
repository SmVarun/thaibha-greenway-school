/* ===================== INIT ===================== */
document.addEventListener('DOMContentLoaded', () => {
  // Init AOS
  AOS.init({ duration: 700, easing: 'ease-out-cubic', once: true, offset: 80 });

  // Init Lucide Icons
  if (window.lucide) lucide.createIcons();

  initNavbar();
  initMobileMenu();
  initCounters();
  initBackToTop();
  setActiveNavLink();
});

/* ===================== NAVBAR ===================== */
function initNavbar() {
  const navbar = document.getElementById('navbar');
  if (!navbar) return;

  let lastScrollY = 0;
  let ticking = false;

  window.addEventListener('scroll', () => {
    if (!ticking) {
      requestAnimationFrame(() => {
        const currentScrollY = window.scrollY;

        // Add 'scrolled' class after 60px to collapse top bar and tighten nav
        if (currentScrollY > 60) {
          navbar.classList.add('scrolled');
        } else {
          navbar.classList.remove('scrolled');
          navbar.classList.remove('hide-nav');
        }

        // Hide navbar when scrolling DOWN past 200px, show when scrolling UP
        if (currentScrollY > 200) {
          if (currentScrollY > lastScrollY + 5) {
            // Scrolling down — hide
            navbar.classList.add('hide-nav');
          } else if (currentScrollY < lastScrollY - 5) {
            // Scrolling up — show
            navbar.classList.remove('hide-nav');
          }
        }

        lastScrollY = currentScrollY;
        ticking = false;
      });
      ticking = true;
    }
  });
}

/* ===================== MOBILE MENU ===================== */
function initMobileMenu() {
  const btn = document.getElementById('menuToggle');
  const menu = document.getElementById('mobileMenu');
  if (!btn || !menu) return;
  btn.addEventListener('click', () => {
    menu.classList.toggle('hidden');
  });
  // Close on outside click
  document.addEventListener('click', (e) => {
    if (!btn.contains(e.target) && !menu.contains(e.target)) {
      menu.classList.add('hidden');
    }
  });
}

/* ===================== COUNTERS ===================== */
function animateCounter(el) {
  const target = parseInt(el.dataset.target);
  const duration = 2000;
  const step = target / (duration / 16);
  let current = 0;
  const timer = setInterval(() => {
    current += step;
    if (current >= target) { current = target; clearInterval(timer); }
    el.textContent = Math.floor(current);
  }, 16);
}

function initCounters() {
  const allCounters = document.querySelectorAll('.counter, .counter2');
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting && !entry.target.dataset.animated) {
        entry.target.dataset.animated = 'true';
        animateCounter(entry.target);
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.3 });
  allCounters.forEach(el => observer.observe(el));
}

/* ===================== BACK TO TOP ===================== */
function initBackToTop() {
  const btn = document.getElementById('backToTop');
  if (!btn) return;
  window.addEventListener('scroll', () => {
    if (window.scrollY > 400) btn.classList.add('visible');
    else btn.classList.remove('visible');
  });
  btn.addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));
}

/* ===================== ACTIVE NAV ===================== */
function setActiveNavLink() {
  const path = window.location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.nav-link').forEach(link => {
    const href = link.getAttribute('href');
    if (href === path || (path === '' && href === 'index.html')) {
      link.classList.add('active');
    }
  });
}

/* ===================== GALLERY FILTER ===================== */
function initGalleryFilter() {
  const btns = document.querySelectorAll('[data-filter]');
  const items = document.querySelectorAll('[data-category]');
  if (!btns.length) return;
  btns.forEach(btn => {
    btn.addEventListener('click', () => {
      btns.forEach(b => b.classList.remove('active-filter'));
      btn.classList.add('active-filter');
      const filter = btn.dataset.filter;
      items.forEach(item => {
        if (filter === 'all' || item.dataset.category === filter) {
          item.style.display = 'block';
          item.style.animation = 'fadeIn 0.4s ease';
        } else {
          item.style.display = 'none';
        }
      });
    });
  });
}

/* ===================== LIGHTBOX ===================== */
function initLightbox() {
  const lb = document.getElementById('lightbox');
  const lbImg = document.getElementById('lightboxImg');
  if (!lb) return;
  document.querySelectorAll('.gallery-item').forEach(item => {
    item.addEventListener('click', () => {
      const imgEl = item.querySelector('img');
      const src = imgEl ? imgEl.getAttribute('src') : '';
      if (lbImg) {
        lbImg.src = src;
        lbImg.alt = item.dataset.label || 'Gallery Image';
      }
      lb.classList.add('active');
    });
  });
  lb.addEventListener('click', (e) => {
    if (e.target === lb) lb.classList.remove('active');
  });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') lb.classList.remove('active');
  });
}

// Call page-specific inits
window.addEventListener('load', () => {
  initGalleryFilter();
  initLightbox();
  if (window.lucide) lucide.createIcons();
});
