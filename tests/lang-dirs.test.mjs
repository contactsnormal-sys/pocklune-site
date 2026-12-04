import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
for (const [dir, target] of [['en', 'index.html'], ['es', 'es.html'], ['fr', 'fr.html']]) {
  test(`${dir}/ renvoie vers ${target}`, () => {
    const html = readFileSync(`${dir}/index.html`, 'utf8');
    assert.match(html, new RegExp(`url=\\.\\./${target.replace('.', '\\.')}`));
    assert.match(html, /noindex/);
    assert.ok(readFileSync(target, 'utf8').includes('data-pocklune-signup'), `${target} contient le formulaire`);
  });
}

for (const [dir, target] of [['pricing', 'pricing.html'], ['mentions', 'legal-notice.html']]) {
  test(`${dir}/ renvoie vers ${target}`, () => {
    const html = readFileSync(`${dir}/index.html`, 'utf8');
    assert.match(html, new RegExp(`url=\\.\\./${target.replace('.', '\\.')}`));
    assert.match(html, /noindex/);
    assert.ok(html.includes(target));
  });
}
