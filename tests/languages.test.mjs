import assert from 'node:assert/strict';
import { readFileSync, readdirSync, existsSync } from 'node:fs';
import test from 'node:test';
const root = new URL('../', import.meta.url);
const read = (f) => readFileSync(new URL(f, root), 'utf8');
const B = 'https://contactsnormal-sys.github.io/pocklune-site/';
const homes = { 'index.html': ['en', B], 'fr.html': ['fr', B + 'fr.html'], 'es.html': ['es', B + 'es.html'] };
for (const [file, [lang, url]] of Object.entries(homes)) {
  test(`${file}: langue, canonical, hreflang en/fr/es/x-default, sélecteur`, () => {
    const h = read(file);
    assert.match(h, new RegExp(`<html lang="${lang}"`));
    assert.ok(h.includes(`<link rel="canonical" href="${url}">`));
    for (const [l, u] of [['en', B], ['fr', B + 'fr.html'], ['es', B + 'es.html'], ['x-default', B]])
      assert.ok(h.includes(`<link rel="alternate" hreflang="${l}" href="${u}">`), `${file} hreflang ${l}`);
    assert.match(h, /class="lang-switch"/);
    assert.equal((h.match(/aria-current="page"/g) || []).length, 1);
    assert.ok(h.includes('<!--signup-->'));
    assert.ok(h.includes('id6807771884') && h.includes('com.pocklune.app'));
  });
}
test('aucun lien ni mention 2jagency dans le site', () => {
  for (const f of readdirSync(root).filter((n) => /\.(html|xml|txt|js|css)$/.test(n)))
    assert.doesNotMatch(read(f), /2jagency/i, f);
});
test('formulaire actif = double opt-in Brevo + honeypot + case consentement textuelle', () => {
  for (const f of Object.keys(homes)) {
    const h = read(f);
    if (!h.includes('data-pocklune-signup')) continue;
    assert.match(h, /action="https:\/\/[a-z0-9.-]+\.sibforms\.com\/serve\//);
    assert.match(h, /name="email_address_check"/);
    assert.match(h, /privacy/);
    assert.match(h, /name="OPT_IN" value="1" required/);
    assert.match(h, /name="POCKLUNE_SERIE" value="1">/);
    assert.doesNotMatch(h, /POCKLUNE_SERIE[^>]*checked/);
    assert.doesNotMatch(h, /2 per month|2 par mois|2 al mes/);
    assert.match(h, /class="signup-store"[\s\S]*apps\.apple\.com[\s\S]*play\.google\.com/);
  }
});
test('page de remerciement et modèle présents', () => {
  for (const f of ['thanks.html', 'merci.html', 'gracias.html', 'downloads/pocklune-envelope-budget-template.xlsx']) assert.ok(existsSync(new URL(f, root)), f);
});
