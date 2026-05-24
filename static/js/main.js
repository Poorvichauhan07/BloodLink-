/* ═══════════════════════════════════════════════════════════
   BloodLink — Main JavaScript
═══════════════════════════════════════════════════════════ */

// ── Preloader ──────────────────────────────────────────────
window.addEventListener('load', () => {
  const preloader = document.getElementById('preloader');
  if (preloader) {
    setTimeout(() => preloader.classList.add('hidden'), 700);
  }
});

// ── Navbar scroll effect ───────────────────────────────────
const nav = document.getElementById('mainNav');
if (nav) {
  window.addEventListener('scroll', () => {
    nav.classList.toggle('scrolled', window.scrollY > 60);
  });
}

// ── Scroll Animations (custom AOS) ────────────────────────
const observerOptions = {
  threshold: 0.12,
  rootMargin: '0px 0px -60px 0px'
};

const observer = new IntersectionObserver((entries) => {
  entries.forEach((entry, i) => {
    if (entry.isIntersecting) {
      const delay = entry.target.dataset.aosDelay
        ? parseInt(entry.target.dataset.aosDelay)
        : 0;
      setTimeout(() => {
        entry.target.classList.add('aos-animate');
        // Trigger counter animation when stats enter view
        const counters = entry.target.querySelectorAll('[data-count]');
        if (counters.length) animateCounters(counters);
      }, delay);
      observer.unobserve(entry.target);
    }
  });
}, observerOptions);

document.querySelectorAll('[data-aos]').forEach(el => observer.observe(el));

// ── Animated Counters ──────────────────────────────────────
function animateCounters(elements) {
  elements.forEach(el => {
    const target = parseInt(el.dataset.count);
    if (isNaN(target)) return;
    const duration = 1800;
    const start = performance.now();
    const startVal = parseInt(el.textContent) || 0;

    function step(timestamp) {
      const progress = Math.min((timestamp - start) / duration, 1);
      const eased = 1 - Math.pow(1 - progress, 3); // ease-out cubic
      const current = Math.floor(startVal + eased * (target - startVal));
      el.textContent = current.toLocaleString('en-IN');
      if (progress < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  });
}

// Watch stat sections for counter trigger
document.querySelectorAll('.stat-number, .bb-sum-num').forEach(el => {
  if (el.dataset.count) {
    const io = new IntersectionObserver(entries => {
      if (entries[0].isIntersecting) {
        animateCounters([el]);
        io.disconnect();
      }
    }, { threshold: 0.5 });
    io.observe(el);
  }
});

// ── Hero entrance animation ────────────────────────────────
document.addEventListener('DOMContentLoaded', () => {
  const heroContent = document.querySelector('.hero-content');
  if (heroContent) {
    heroContent.style.opacity = '0';
    heroContent.style.transform = 'translateX(-30px)';
    heroContent.style.transition = 'all 0.9s cubic-bezier(0.4,0,0.2,1) 0.3s';
    setTimeout(() => {
      heroContent.style.opacity = '1';
      heroContent.style.transform = 'none';
    }, 100);
  }

  const heroVisual = document.querySelector('.hero-visual');
  if (heroVisual) {
    heroVisual.style.opacity = '0';
    heroVisual.style.transform = 'translateX(30px)';
    heroVisual.style.transition = 'all 0.9s cubic-bezier(0.4,0,0.2,1) 0.6s';
    setTimeout(() => {
      heroVisual.style.opacity = '1';
      heroVisual.style.transform = 'none';
    }, 100);
  }
});

// ── Smooth scroll for anchor links ────────────────────────
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
  anchor.addEventListener('click', e => {
    const target = document.querySelector(anchor.getAttribute('href'));
    if (target) {
      e.preventDefault();
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  });
});

// ── Card hover 3D tilt effect ──────────────────────────────
document.querySelectorAll('.glass-card').forEach(card => {
  card.addEventListener('mousemove', e => {
    const rect = card.getBoundingClientRect();
    const x = (e.clientX - rect.left) / rect.width - 0.5;
    const y = (e.clientY - rect.top) / rect.height - 0.5;
    card.style.transform = `translateY(-6px) perspective(600px) rotateY(${x * 5}deg) rotateX(${-y * 5}deg)`;
  });
  card.addEventListener('mouseleave', () => {
    card.style.transform = '';
    card.style.transition = 'transform 0.5s ease';
    setTimeout(() => card.style.transition = '', 500);
  });
});

// ── Ripple effect on buttons ───────────────────────────────
function addRipple(e) {
  const btn = e.currentTarget;
  const ripple = document.createElement('span');
  const rect = btn.getBoundingClientRect();
  const size = Math.max(rect.width, rect.height);
  ripple.style.cssText = `
    position:absolute;width:${size}px;height:${size}px;
    border-radius:50%;background:rgba(255,255,255,0.2);
    pointer-events:none;transform:scale(0);
    left:${e.clientX - rect.left - size/2}px;
    top:${e.clientY - rect.top - size/2}px;
    animation:rippleAnim 0.6s ease-out forwards;
  `;
  btn.style.position = 'relative';
  btn.style.overflow = 'hidden';
  btn.appendChild(ripple);
  setTimeout(() => ripple.remove(), 700);
}

if (!document.querySelector('#rippleStyle')) {
  const s = document.createElement('style');
  s.id = 'rippleStyle';
  s.textContent = `@keyframes rippleAnim{to{transform:scale(2.5);opacity:0}}`;
  document.head.appendChild(s);
}

document.querySelectorAll('.btn-hero-primary,.btn-donate,.btn-cta-primary,.btn-contact').forEach(btn => {
  btn.addEventListener('click', addRipple);
});

// ── Active nav link highlight ──────────────────────────────
const currentPath = window.location.pathname;
document.querySelectorAll('.nav-link').forEach(link => {
  const href = link.getAttribute('href');
  if (href && href !== '/' && currentPath.startsWith(href)) {
    link.classList.add('active');
  }
});

// ── Back to top on double-click logo ──────────────────────
document.querySelector('.navbar-brand')?.addEventListener('dblclick', () => {
  window.scrollTo({ top: 0, behavior: 'smooth' });
});

// ── Expose animateCounters globally (for inline scripts) ───
window.animateCounters = animateCounters;
