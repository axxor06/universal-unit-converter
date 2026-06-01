// ── Hamburger menu ──
const hamburger = document.getElementById('hamburger');
const mobileMenu = document.getElementById('mobileMenu');
if (hamburger && mobileMenu) {
  hamburger.addEventListener('click', () => {
    hamburger.classList.toggle('open');
    mobileMenu.classList.toggle('open');
  });
}

// ── Fade-in on load ──
document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('.cat-card, .stat').forEach((el, i) => {
    el.style.animationDelay = `${i * 0.04}s`;
    el.classList.add('fade-in');
  });
});
