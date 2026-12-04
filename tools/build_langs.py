#!/usr/bin/env python3
"""Genere les 3 accueils (EN par defaut = index.html, FR = fr.html, ES = es.html), les pages merci et un en.html de redirection.
Sources : tools/_src_en.html (EN) et tools/_src_fr.html (FR). Marqueur <!--signup--> remplace par le formulaire par tools/activer_formulaire.py."""
import re,html,os,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B="https://contactsnormal-sys.github.io/pocklune-site/"
def rd(p): return open(os.path.join(R,p),encoding="utf-8").read()
def wr(p,s): open(os.path.join(R,p),"w",encoding="utf-8").write(s)
EN=rd("tools/_src_en.html"); FR=rd("tools/_src_fr.html")
ES_TEXT={0:'Pocklune',1:'Ventajas',2:'Pantallas',3:'Precios',4:'Français',5:'Descargar',6:'Sin conexión bancaria · privada · sin anuncios',7:'Mira lo que te queda.',
8:'Pocklune te muestra cada día cuánto te queda realmente por gastar este mes, y por qué. Sin conectar tu banco, sin anuncios.',9:'Descárgala en la',10:'App Store',11:'Disponible en',12:'Google Play',
13:'Sin conexión bancaria',14:'Presupuesto guardado en tu teléfono',15:'Cero anuncios',16:'Gratis para empezar',17:'Por qué Pocklune',18:'Un presupuesto claro, sin exponerte.',
19:'Dos minutos para introducir lo esencial. Después, una sola cifra útil: lo que te queda.',20:'01',21:'Sin banco',
22:'Sin credenciales bancarias ni agregadores. Introduces ingresos, gastos fijos y gastos, o importas un extracto que tú eliges.',23:'02',24:'Privada',
25:'Tus importes, recibos y fotos se quedan en tu teléfono. En iPhone (1.0.190 y posteriores), la cuenta es opcional y el presupuesto se queda en el dispositivo; en Android (versión actual), se pide una cuenta de Google al abrir la app. Sin conexión bancaria.',
26:'03',27:'Sin anuncios',28:'Sin anuncios ni rastreadores publicitarios en la app. Tus datos nunca se venden.',29:'La app de verdad',30:'Una cifra. Una explicación. Un siguiente paso.',
31:'Toca cualquier importe para ver de dónde viene. Nada entra en tu presupuesto sin tu confirmación.',32:'Lo que te queda, de un vistazo',33:'Cada cifra explicada',34:'Escribe, habla o escanea',35:'Un presupuesto privado en tu teléfono',
36:'Precios simples',37:'Empieza gratis.',38:'El precio se muestra en la App Store o en Google Play antes de cualquier pago.',39:'Gratis',40:'Para empezar',
41:'Presupuesto mensual, lo que te queda, categorías, misión del día, importación y exportación manuales.',42:'Plus',43:'Suscripción',
44:'Escaneo de recibos y documentos, procesado en tu teléfono. Prueba gratuita de 2 semanas para nuevos suscriptores en la App Store (iPhone).',45:'Premium',46:'Suscripción',
47:'Todo lo de Plus, y explicaciones de tu presupuesto basadas solo en categorías, nunca en tus importes ni en tus recibos.',
48:'Suscripciones con renovación automática, cancelables en cualquier momento desde tu cuenta de Apple o de Google Play.',49:'Más información',
50:'Pocklune está disponible en iPhone y Android.',51:'Instálala gratis y mira lo que te queda esta noche.',52:'Descárgala en la',53:'App Store',54:'Disponible en',55:'Google Play',
56:'Preguntas frecuentes',57:'Presupuesto sin banco: tus preguntas',58:'¿Puedo hacer mi presupuesto sin conectar mi banco?',
59:'Sí. En Pocklune introduces tus ingresos, gastos fijos y gastos, o importas un extracto que tú eliges. La app nunca pide tus credenciales bancarias y no usa ningún agregador.',
60:'¿Por qué hacer un presupuesto sin conexión bancaria?',61:'Ningún servicio de terceros accede a tus cuentas, tú controlas lo que entra en tu presupuesto y no se añade nada sin tu confirmación.',
62:'¿Dónde se guardan mis datos?',63:'Tus importes, recibos y fotos se quedan en tu teléfono. En iPhone (1.0.190 y posteriores), la cuenta es opcional y el presupuesto se queda en tu teléfono; en Android (versión actual), se pide una cuenta de Google al abrir la app. Sin conexión bancaria.',
64:'¿Cuánto cuesta Pocklune?',65:'El presupuesto básico es gratis. Plus y Premium son opcionales. El precio se muestra en la App Store o en Google Play antes de cualquier pago.',
66:'¿Pocklune muestra anuncios?',67:'No. No hay anuncios ni rastreadores publicitarios en la app, y tus datos nunca se venden.',
68:'¿Cómo calcula Pocklune lo que me queda?',69:'Parte de tus ingresos del mes, resta tus gastos fijos y los gastos que has introducido, y muestra lo que te queda por gastar. Toca cualquier importe para ver de dónde viene.',
70:'¿En qué teléfonos funciona Pocklune?',71:'En iPhone (App Store) y en Android (Google Play).',72:'¿Puedo cancelar una suscripción fácilmente?',73:'Sí. Las suscripciones se renuevan automáticamente y se cancelan en cualquier momento desde tu cuenta de Apple o de Google Play.',
74:'Pocklune',75:'El presupuesto sin conexión bancaria: privado, sin anuncios.',76:'Pocklune ·',77:'contactsnormal@gmail.com',78:'Nuestros vídeos en YouTube',79:'Français',80:'YouTube en español',
81:'Producto',82:'Calculadora gratuita',83:'Planes',84:'Seguridad',85:'App de presupuesto por sobres sin conexión bancaria',86:'Español',87:'Tus derechos',88:'Privacidad (inglés)',89:'Eliminar la cuenta (francés)',90:'Legal',91:'Condiciones de uso (francés)',92:'Aviso legal (inglés)',93:'Ayuda (francés)'}
ES_ALT={'Pocklune screen showing what’s left to spend':'Pantalla de Pocklune que muestra lo que queda por gastar','What’s left, at a glance':ES_TEXT[32],'Every number explained':ES_TEXT[33],'Type, speak or scan':ES_TEXT[34],'A private budget on your phone':ES_TEXT[35],
'Main navigation':'Navegación principal','Commitments':'Compromisos','YouTube channels':'Canales de YouTube'}
FAQ_ES=[("¿Puedo hacer mi presupuesto sin conectar mi banco?",ES_TEXT[59]),("¿Por qué hacer un presupuesto sin conexión bancaria?",ES_TEXT[61]),("¿Dónde se guardan mis datos?",ES_TEXT[63]),("¿Cuánto cuesta Pocklune?",ES_TEXT[65]),("¿Pocklune muestra anuncios?",ES_TEXT[67]),("¿Cómo calcula Pocklune lo que me queda?",ES_TEXT[69]),("¿En qué teléfonos funciona Pocklune?",ES_TEXT[71]),("¿Puedo cancelar una suscripción fácilmente?",ES_TEXT[73])]
def to_es(src):
    head,body=src.split('<body>',1); idx=[0]
    def rep(m):
        t=m.group(1)
        if not t.strip(): return m.group(0)
        i=idx[0]; idx[0]+=1
        return '>'+html.escape(ES_TEXT[i],quote=False)+'<'
    body=re.sub(r'>([^<>]+)<',rep,body); assert idx[0]==94,idx[0]
    for k,v in ES_ALT.items(): body=body.replace('"%s"'%k,'"%s"'%v).replace('"%s"'%html.escape(k),'"%s"'%v)
    return head,body
P={ # par langue : fichier, code, canonical, metas
 'en':dict(file='index.html',url=B,lang='en',campaign='store_launch_en',priv='./privacy-en.html',legal='./legal-notice-en.html',home='./'),
 'fr':dict(file='fr.html',url=B+'fr.html',lang='fr',campaign='store_launch_fr',priv='./privacy.html',legal='./legal-notice.html',home='./fr.html'),
 'es':dict(file='es.html',url=B+'es.html',lang='es',campaign='store_launch_es',priv='./privacy-en.html',legal='./legal-notice-en.html',home='./es.html')}
HREF=''.join(f'  <link rel="alternate" hreflang="{l}" href="{p["url"]}">\n' for l,p in P.items())+f'  <link rel="alternate" hreflang="x-default" href="{B}">\n'
SIGN={ # texte du formulaire par langue (2 cases : modele = obligatoire ; serie de 4 e-mails + offre = facultative, non cochee)
 'en':dict(h='Get a free envelope budget template',p='A simple spreadsheet (EN/FR/ES) to split your money into envelopes. Confirm your email and you get the download link.',lab='Your email',btn='Send me the template',
   c1='Send me the free template by email (one confirmation email, then the download link).',
   c2='Optional: also send me 4 budgeting tips emails over 7 days and the Pocklune offer.',
   rgpd='Without the optional box, you only receive the confirmation and the template. Unsubscribe anytime with the link in every email or by writing to contactsnormal@gmail.com. Data processed by Pocklune (2J LAMBRE) with Brevo (France/EU). See the <a href="./privacy-en.html">privacy policy</a>.',
   store='No email needed to try the app: download Pocklune directly from the <a href="https://apps.apple.com/app/id6807771884">App Store</a> or <a href="https://play.google.com/store/apps/details?id=com.pocklune.app&amp;utm_source=site&amp;utm_medium=owned_web&amp;utm_campaign=pocklune_2026q4">Google Play</a>.'),
 'fr':dict(h='Recevez un modèle de budget par enveloppes gratuit',p='Un tableur simple (EN/FR/ES) pour répartir votre argent en enveloppes. Confirmez votre e-mail et recevez le lien de téléchargement.',lab='Votre e-mail',btn='Recevoir le modèle',
   c1='Envoyez-moi le modèle gratuit par e-mail (un e-mail de confirmation, puis le lien de téléchargement).',
   c2='Facultatif : envoyez-moi aussi 4 e-mails de conseils budget sur 7 jours et l’offre Pocklune.',
   rgpd='Sans la case facultative, vous recevez seulement la confirmation et le modèle. Désinscription à tout moment via le lien présent dans chaque e-mail ou à contactsnormal@gmail.com. Données traitées par Pocklune (2J LAMBRE) avec Brevo (France/UE). Voir la <a href="./privacy.html">politique de confidentialité</a>.',
   store='Pas besoin d’e-mail pour essayer l’appli : téléchargez Pocklune directement sur l’<a href="https://apps.apple.com/app/id6807771884">App Store</a> ou <a href="https://play.google.com/store/apps/details?id=com.pocklune.app&amp;utm_source=site&amp;utm_medium=owned_web&amp;utm_campaign=pocklune_2026q4">Google Play</a>.'),
 'es':dict(h='Recibe una plantilla gratuita de presupuesto por sobres',p='Una hoja de cálculo sencilla (EN/FR/ES) para repartir tu dinero en sobres. Confirma tu correo y recibe el enlace de descarga.',lab='Tu correo',btn='Recibir la plantilla',
   c1='Envíame la plantilla gratuita por correo (un correo de confirmación y después el enlace de descarga).',
   c2='Opcional: envíame también 4 correos con consejos de presupuesto durante 7 días y la oferta de Pocklune.',
   rgpd='Sin la casilla opcional, solo recibes la confirmación y la plantilla. Date de baja cuando quieras con el enlace de cada correo o escribiendo a contactsnormal@gmail.com. Datos tratados por Pocklune (2J LAMBRE) con Brevo (Francia/UE). Consulta la <a href="./privacy-en.html">política de privacidad (en inglés)</a>.',
   store='No necesitas correo para probar la app: descarga Pocklune directamente en la <a href="https://apps.apple.com/app/id6807771884">App Store</a> o en <a href="https://play.google.com/store/apps/details?id=com.pocklune.app&amp;utm_source=site&amp;utm_medium=owned_web&amp;utm_campaign=pocklune_2026q4">Google Play</a>.')}
def switch(cur):
    names={'en':'English','fr':'Français','es':'Español'}
    return '<span class="lang-switch" role="group" aria-label="Language / Langue / Idioma">'+''.join(
        f'<a href="{P[l]["home"]}" hreflang="{l}" lang="{l}"'+(' aria-current="page"' if l==cur else '')+f'>{l.upper()}</a>' for l in ('en','fr','es'))+'</span>'
def finish(l,head,body):
    p=P[l]
    head=re.sub(r'<html lang="[a-z]+"','<html lang="%s"'%l,head)
    head=re.sub(r'<link rel="canonical" href="[^"]*">','<link rel="canonical" href="%s">'%p['url'],head)
    head=re.sub(r'  <link rel="alternate" hreflang="[^"]*" href="[^"]*">\n','',head)
    head=head.replace('<link rel="stylesheet" href="./styles.css">','<link rel="stylesheet" href="./styles.css">\n'+HREF.rstrip('\n'),1)
    # selecteur : remplace le lien de langue unique de la nav
    body=re.sub(r'<a href="[^"]*" hreflang="(?:fr|en)" lang="(?:fr|en)">(?:Français|English)</a>\n(\s*<a class="button")',lambda m:switch(l)+'\n'+m.group(1),body,count=1)
    body=re.sub(r'(<a class="brand" href=")[^"]*(")',r'\g<1>%s\g<2>'%p['home'],body)
    body=body.replace('./privacy-en.html',p['priv']).replace('./privacy.html',p['priv']).replace('./legal-notice-en.html',p['legal']).replace('./legal-notice.html',p['legal'])
    body=body.replace('<section id="telecharger"','<!--signup--><!--/signup-->\n    <section id="telecharger"',1)
    body=re.sub(r'utm_campaign=store_launch_[a-z]{2}','utm_campaign='+p['campaign'],body)
    return head+'<body>'+body
def main():
    # EN (par defaut)
    h,b=EN.split('<body>',1); h=h.replace('Pocklune — See what\'s left. Understand why.','Pocklune — See what’s left. Budget without a bank link.')
    wr('index.html',finish('en',h,b))
    # FR
    h,b=FR.split('<body>',1); b=b.replace('<a href="./en.html" hreflang="en" lang="en">English</a>','<a href="./en.html" hreflang="en" lang="en">English</a>')
    b=b.replace('./en.html" hreflang="en" lang="en">English</a>','./en.html" hreflang="en" lang="en">English</a>')
    wr('fr.html',finish('fr',h,b))
    # ES
    h,b=EN.split('<body>',1); h2,b2=to_es(EN)
    h2=h2.replace('Pocklune — See what\'s left. Understand why.','Pocklune — Mira lo que te queda. Presupuesto sin banco.')
    h2=re.sub(r'(<meta name="description" content=")[^"]*"',r'\g<1>Pocklune es una app de presupuesto privada, sin conexión bancaria. Mira lo que te queda por gastar y por qué."',h2)
    q=[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":t}} for a,t in FAQ_ES]
    import json
    h2=re.sub(r'<script type="application/ld\+json">.*?</script>','<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":q},ensure_ascii=False)+'</script>',h2,flags=re.S)
    b2=b2.replace('./app-presupuesto-sin-banco.html" hreflang="es" lang="es">Español</a>','./app-presupuesto-sin-banco.html" hreflang="es" lang="es">Español</a>')
    wr('es.html',finish('es',h2,b2))
    # EN description meta/title for root + FR en.html -> redirection
    wr('en.html','<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><title>Pocklune</title><meta name="robots" content="noindex"><link rel="canonical" href="%s"><meta http-equiv="refresh" content="0; url=./"></head><body><p><a href="./">Pocklune</a></p></body></html>\n'%B)
    # page merci x3 + signup html
    THX={'en':('Thank you! Your template','Your email is confirmed. Download your free envelope budget template (spreadsheet, EN/FR/ES):','Download the template','Back to Pocklune'),
         'fr':('Merci ! Votre modèle','Votre e-mail est confirmé. Téléchargez votre modèle de budget par enveloppes gratuit (tableur, EN/FR/ES) :','Télécharger le modèle','Retour à Pocklune'),
         'es':('¡Gracias! Tu plantilla','Tu correo está confirmado. Descarga tu plantilla gratuita de presupuesto por sobres (hoja de cálculo, EN/FR/ES):','Descargar la plantilla','Volver a Pocklune')}
    for l,(t,p_,btn,back) in THX.items():
        fn={'en':'thanks.html','fr':'merci.html','es':'gracias.html'}[l]
        wr(fn,f'''<!doctype html>
    <html lang="{l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
    <meta http-equiv="Content-Security-Policy" content="default-src 'none'; base-uri 'none'; object-src 'none'; style-src 'self'; img-src 'self' data:; font-src 'self'; form-action 'none'; upgrade-insecure-requests">
    <title>{t} — Pocklune</title><link rel="stylesheet" href="./styles.css"></head>
    <body><main class="shell section"><div class="section-head"><h1>{t}</h1><p>{p_}</p>
    <p><a class="button" href="./downloads/pocklune-envelope-budget-template.xlsx" download>{btn}</a></p>
    <p><a href="{P[l]['home']}">{back}</a></p></div></main></body></html>
    ''')
    print("ok")

if __name__=='__main__': main()
