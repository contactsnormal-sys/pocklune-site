(() => {
  'use strict';
  const ua = navigator.userAgent || '';
  const isIOS = /iPhone|iPad|iPod/i.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
  const isAndroid = /Android/i.test(ua);
  const platform = isIOS ? 'ios' : isAndroid ? 'android' : 'desktop';
  document.documentElement.dataset.platform = platform;

  // One clear button per device: App Store on iPhone, Google Play on Android.
  document.querySelectorAll('a.js-store').forEach((a) => {
    if (platform === 'android' && a.dataset.android) {
      a.href = a.dataset.android;
      a.dataset.analyticsEvent = 'play_store_click';
      if (a.classList.contains('top-cta')) a.textContent = 'Get the app';
    }
    if (platform === 'ios' && a.classList.contains('cta') && a.closest('.sticky')) a.textContent = 'Get Pocklune free on iPhone';
    if (platform === 'android' && a.classList.contains('cta') && a.closest('.sticky')) a.textContent = 'Get Pocklune free on Android';
  });

  if (platform === 'desktop') document.querySelectorAll('a.top-cta').forEach((a) => { a.href = '#get'; delete a.dataset.analyticsEvent; });

  // Sticky button appears once the hero buttons are off screen.
  const sticky = document.getElementById('sticky');
  const hero = document.getElementById('get');
  if (sticky && hero && 'IntersectionObserver' in window) {
    new IntersectionObserver(([e]) => sticky.classList.toggle('on', !e.isIntersecting)).observe(hero);
  }

  // Calculator (runs only in the browser, nothing is sent).
  const form = document.getElementById('calc');
  if (!form) return;
  const out = document.getElementById('left');
  const perDay = document.getElementById('perday');
  const formula = document.getElementById('formula');
  const fmt = new Intl.NumberFormat(undefined, { maximumFractionDigits: 0 });
  const num = (n) => {
    const v = parseFloat(String(form.elements[n].value || '0').replace(/[^\d.,-]/g, '').replace(',', '.'));
    return Number.isFinite(v) ? v : 0;
  };
  let used = false;
  const run = () => {
    const money = num('money'), bills = num('bills'), spent = num('spent'), margin = num('margin');
    const left = money - bills - spent - margin;
    const now = new Date();
    const last = new Date(now.getFullYear(), now.getMonth() + 1, 0).getDate();
    const days = Math.max(1, last - now.getDate() + 1);
    out.textContent = fmt.format(left);
    out.parentElement.classList.toggle('neg', left < 0);
    perDay.innerHTML = left >= 0
      ? `about <b>${fmt.format(left / days)}</b> a day for the ${days} day${days > 1 ? 's' : ''} left this month`
      : 'over budget: Pocklune shows you which bills and spending to look at first';
    formula.textContent = `${fmt.format(money)} − ${fmt.format(bills)} bills − ${fmt.format(spent)} spent − ${fmt.format(margin)} margin`;
  };
  form.addEventListener('input', () => {
    run();
    if (!used && typeof window.pockluneTrackEvent === 'function') { used = true; window.pockluneTrackEvent('calculator_used', 'new_try'); }
  });
  form.addEventListener('submit', (e) => e.preventDefault());
  run();
})();
