#!/usr/bin/env python3
"""Active (ou desactive avec --off) le formulaire e-mail Pocklune dans les 3 accueils.
Usage : python3 tools/activer_formulaire.py https://XXXX.sibforms.com/serve/MUIE....   (URL d'action du formulaire Brevo, liste 'Pocklune - modele de budget')
Le formulaire Brevo doit etre en double opt-in (modele 24) avec 2 champs : OPT_IN (case obligatoire, modele) et POCKLUNE_SERIE (attribut booleen, case facultative non cochee : serie de 4 e-mails + offre), redirection de confirmation = <site>/thanks.html (EN), merci.html (FR), gracias.html (ES)."""
import sys,os,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import build_langs as b
R=b.R
def block(l,url):
    s=b.SIGN[l]
    return f'''<!--signup-->
    <section id="signup" class="section">
      <div class="shell"><div class="card signup-card">
        <h2>{s['h']}</h2><p>{s['p']}</p>
        <form action="{url}" method="POST" data-pocklune-signup>
          <label class="signup-hp">{s['lab']}<input type="text" name="email_address_check" value="" tabindex="-1" autocomplete="off"></label>
          <input type="email" name="EMAIL" required autocomplete="email" placeholder="{s['lab']}" aria-label="{s['lab']}">
          <input type="hidden" name="locale" value="{l}"><input type="hidden" name="html_type" value="simple">
          <label class="signup-check"><input type="checkbox" name="OPT_IN" value="1" required> {s['c1']}</label>
          <label class="signup-check"><input type="checkbox" name="POCKLUNE_SERIE" value="1"> {s['c2']}</label>
          <button type="submit">{s['btn']}</button>
        </form>
        <p class="fineprint">{s['rgpd']}</p>
        <p class="signup-store">{s['store']}</p>
      </div></div>
    </section>
    <!--/signup-->'''
def apply(url):
    for l,p in b.P.items():
        f=os.path.join(R,p['file']); t=open(f,encoding='utf-8').read()
        new=block(l,url) if url else '<!--signup--><!--/signup-->'
        t2=re.sub(r'<!--signup-->.*?<!--/signup-->',lambda m:new,t,flags=re.S)
        t2=re.sub(r"form-action [^;]*;",("form-action 'self' https://*.sibforms.com;" if url else "form-action 'none';"),t2,count=1)
        t2=re.sub(r"(connect-src 'self')( https://\*\.sibforms\.com)?",lambda m:m.group(1)+(' https://*.sibforms.com' if url else ''),t2,count=1)
        t2=t2.replace('  <script defer src="./signup.js"></script>\n','')
        if url: t2=t2.replace('  <script defer src="./analytics-consent.js"></script>','  <script defer src="./analytics-consent.js"></script>\n  <script defer src="./signup.js"></script>',1)
        open(f,'w',encoding='utf-8').write(t2)
if __name__=='__main__':
    a=sys.argv[1:]
    if not a: sys.exit(__doc__)
    if a[0]=='--off': apply(None); print('formulaire desactive')
    else:
        assert re.match(r'^https://[a-z0-9.-]+\.sibforms\.com/serve/[\w-]+',a[0]),'URL Brevo sibforms attendue'
        apply(a[0]); print('formulaire actif')
