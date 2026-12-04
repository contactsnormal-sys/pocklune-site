// Pocklune : envoi du formulaire e-mail Brevo sans quitter la page (sinon Brevo affiche une reponse brute).
(() => {
  const T = {
    en: { ok: 'Almost done: check your inbox and click the confirmation link to get your template.', ko: 'Something went wrong. Please try again in a moment.', wait: 'Sending…' },
    fr: { ok: 'Presque fini : ouvrez votre boîte mail et cliquez sur le lien de confirmation pour recevoir le modèle.', ko: 'Une erreur est survenue. Réessayez dans un instant.', wait: 'Envoi…' },
    es: { ok: 'Casi listo: abre tu correo y pulsa el enlace de confirmación para recibir la plantilla.', ko: 'Algo ha fallado. Inténtalo de nuevo en un momento.', wait: 'Enviando…' },
  };
  const tx = T[(document.documentElement.lang || 'en').slice(0, 2)] || T.en;
  document.querySelectorAll('form[data-pocklune-signup]').forEach((form) => {
    const msg = document.createElement('p');
    msg.className = 'signup-msg'; msg.setAttribute('role', 'status'); msg.setAttribute('aria-live', 'polite');
    form.after(msg);
    form.addEventListener('submit', async (event) => {
      event.preventDefault();
      const button = form.querySelector('button[type="submit"]');
      button.disabled = true; msg.textContent = tx.wait;
      try {
        const r = await fetch(form.action, { method: 'POST', body: new URLSearchParams(new FormData(form)), mode: 'cors' });
        const j = await r.json().catch(() => ({}));
        if (!r.ok || j.success === false) throw new Error('fail');
        form.reset(); form.hidden = true; msg.textContent = tx.ok;
        if (typeof window.pockluneTrackEvent === 'function') window.pockluneTrackEvent('email_signup', 'signup');
      } catch {
        msg.textContent = tx.ko; button.disabled = false;
      }
    });
  });
})();
