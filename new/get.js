(() => {
  'use strict';
  const ua = navigator.userAgent || '';
  const ios = /iPhone|iPad|iPod/i.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
  const android = /Android/i.test(ua);
  const target = ios ? document.getElementById('as') : android ? document.getElementById('gp') : null;
  if (target) window.location.replace(target.href);
})();
