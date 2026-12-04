TBC = ("[to be confirmed]","[à confirmer]","[por confirmar]")
def ph(k): return f'<span class="todo" data-legal="{k}" data-i18n="{key(TBC)}">{TBC[0]}</span>'
def line(label, k): return f"<li>{T(label)}: {ph(k)}</li>"
def sec(title, *parts):
    out = el("h2", title)
    for p in parts:
        out += p if isinstance(p, str) else el("p", p)
    return out
def legal_page(slug, lead, content, desc):
    updated = f'<p>{T(("Last updated","Dernière mise à jour","Última actualización"))}: {ph("updated")}</p>'
    inner(slug, LABEL[slug], lead, f'<section class="sec"><div class="wrap"><div class="prose">{updated}{content}</div></div></section>', desc, cta=False)
contact_us = f'<p>{T(("Contact for this subject","Contact à ce sujet","Contacto para este tema"))}: {ph("email")}</p>'

legal_page("privacy",("How personal data is handled when you use this website.","Le traitement des données personnelles sur ce site.","Cómo se tratan los datos personales en este sitio."),
 sec(("Who is responsible","Responsable du traitement","Responsable del tratamiento"), "<ul>"+line(("Publisher","Éditeur","Titular"),"entity")+line(("Address","Adresse","Dirección"),"address")+"</ul>", contact_us)
 + sec(("Data you send us","Données que vous transmettez","Datos que nos envía"),
   ("The project form asks for your name, email, country, preferred contact method, optional WhatsApp number, service, budget range, timeline and description. Please do not send passwords, payment card data or other sensitive information.","Le formulaire demande nom, e-mail, pays, contact préféré, numéro WhatsApp facultatif, service, budget, calendrier et description. N'envoyez ni mot de passe, ni données de carte, ni information sensible.","El formulario pide nombre, correo, país, medio preferido, WhatsApp opcional, servicio, presupuesto, plazo y descripción. No envíe contraseñas, datos de tarjeta ni información sensible."))
 + sec(("Purpose and legal basis","Finalité et base légale","Finalidad y base jurídica"),
   ("We use this data to answer your request, prepare a proposal and follow up on it, based on your consent and on steps taken at your request before a contract. We do not sell it or use it for unrelated advertising.","Ces données servent à répondre, préparer une proposition et en assurer le suivi, sur la base de votre consentement et des démarches précontractuelles demandées. Elles ne sont ni vendues ni utilisées pour une publicité sans rapport.","Usamos estos datos para responder, preparar una propuesta y hacer seguimiento, según su consentimiento y las gestiones precontractuales solicitadas. No los vendemos ni usamos para publicidad ajena."))
 + sec(("How the form is transmitted and which providers are involved","Transmission du formulaire et prestataires","Envío del formulario y proveedores"),
   ("This website has no database of its own. Depending on its configuration, your request is either sent to an external form service, or prepared in your own email application or WhatsApp, which you then send yourself.","Ce site n'a pas de base de données. Selon sa configuration, votre demande est envoyée à un service de formulaire externe, ou préparée dans votre messagerie ou WhatsApp, d'où vous l'envoyez vous-même.","Este sitio no tiene base de datos propia. Según su configuración, su solicitud se envía a un servicio externo de formularios, o se prepara en su correo o WhatsApp para que usted la envíe."),
   f'<ul>{line(("External form service, if used","Service de formulaire externe, le cas échéant","Servicio externo de formularios, si se usa"),"formProvider")}</ul>',
   ("Email providers process messages you send by email. WhatsApp is operated by Meta under its own terms. Cloudflare hosts this website and processes technical data such as IP addresses to deliver and protect it. These providers may process data outside your country.","Les fournisseurs de messagerie traitent vos e-mails. WhatsApp est exploité par Meta selon ses conditions. Cloudflare héberge le site et traite des données techniques comme l'adresse IP pour le diffuser et le protéger. Ces prestataires peuvent traiter des données hors de votre pays.","Los proveedores de correo tratan sus mensajes. WhatsApp lo opera Meta según sus condiciones. Cloudflare aloja el sitio y trata datos técnicos como la IP para servirlo y protegerlo. Estos proveedores pueden tratar datos fuera de su país."))
 + sec(("Cookies and local storage","Cookies et stockage local","Cookies y almacenamiento local"),
   ("The site's own code uses no advertising or analytics trackers. If you choose a language, it is saved in your browser's local storage. Cloudflare may set cookies strictly needed for security.","Le code du site n'utilise ni traceur publicitaire ni mesure d'audience. La langue choisie est enregistrée dans le stockage local du navigateur. Cloudflare peut déposer des cookies strictement nécessaires à la sécurité.","El código del sitio no usa rastreadores publicitarios ni analíticos. El idioma elegido se guarda en el almacenamiento local. Cloudflare puede usar cookies estrictamente necesarias para la seguridad."))
 + sec(("Retention","Conservation","Conservación"), f'<p>{T(("Inquiries are kept for","Les demandes sont conservées","Las solicitudes se conservan"))}: {ph("retention")}</p>')
 + sec(("Your rights","Vos droits","Sus derechos"),
   ("Depending on the law that applies to you, you may ask to access, correct, delete, restrict or export your data, object to its use or withdraw consent, and complain to a data protection authority.","Selon la loi applicable, vous pouvez demander l'accès, la rectification, l'effacement, la limitation ou la portabilité, vous opposer, retirer votre consentement et saisir une autorité de protection des données.","Según la ley aplicable, puede pedir acceso, rectificación, supresión, limitación o portabilidad, oponerse, retirar el consentimiento y reclamar ante una autoridad de protección de datos."), contact_us),
 ("How Studio INDPNS handles contact form data, providers and your rights.","Données du formulaire, prestataires et vos droits chez Studio INDPNS.","Datos del formulario, proveedores y sus derechos en Studio INDPNS."))

legal_page("legal",("Publisher and hosting information.","Informations sur l'éditeur et l'hébergeur.","Información del titular y del alojamiento."),
 sec(("Publisher","Éditeur","Titular"), "<ul>"+"".join([
   line(("Legal name","Dénomination","Razón social"),"entity"), line(("Legal form","Forme juridique","Forma jurídica"),"status"), line(("Registered address","Adresse","Domicilio"),"address"),
   line(("Registration number","Numéro d'immatriculation","Número de registro"),"registration"), line(("Tax identifier","Identifiant fiscal","Identificación fiscal"),"taxId"),
   line(("Publication director","Directeur de la publication","Responsable de la publicación"),"director"), line(("Email","E-mail","Correo"),"email")])+"</ul>")
 + sec(("Hosting","Hébergement","Alojamiento"), same("Cloudflare, Inc. (Cloudflare Pages), 101 Townsend Street, San Francisco, CA 94107, USA. cloudflare.com"))
 + sec(("Intellectual property","Propriété intellectuelle","Propiedad intelectual"),
   ("The text, design, illustrations and code of this website belong to their publisher or are used with permission. Third-party names and marks belong to their owners. The DM Sans typeface is used under the SIL Open Font License.","Les textes, le design, les illustrations et le code appartiennent à l'éditeur ou sont utilisés avec autorisation. Les marques tierces appartiennent à leurs propriétaires. La police DM Sans est utilisée sous licence SIL Open Font.","Los textos, el diseño, las ilustraciones y el código pertenecen al titular o se usan con permiso. Las marcas de terceros pertenecen a sus dueños. La tipografía DM Sans se usa bajo licencia SIL Open Font."))
 + sec(("Responsibility","Responsabilité","Responsabilidad"),
   ("Content is provided for general information and may change. External websites are governed by their own terms.","Le contenu est informatif et susceptible d'évoluer. Les sites externes relèvent de leurs propres conditions.","El contenido es informativo y puede cambiar. Los sitios externos se rigen por sus propias condiciones.")),
 ("Legal notice for studio.indpns.com.","Mentions légales de studio.indpns.com.","Aviso legal de studio.indpns.com."))

legal_page("terms",("Conditions for using this website and requesting services.","Conditions d'utilisation du site et de demande de services.","Condiciones de uso del sitio y de solicitud de servicios."),
 sec(("Scope","Objet","Objeto"),("These terms apply to your use of studio.indpns.com. A development project is governed by a separate written proposal or contract, which prevails if they differ.","Ces conditions régissent l'utilisation de studio.indpns.com. Chaque projet fait l'objet d'une proposition ou d'un contrat écrit distinct, qui prévaut en cas de différence.","Estas condiciones rigen el uso de studio.indpns.com. Cada proyecto se rige por una propuesta o contrato escrito, que prevalece en caso de discrepancia."))
 + sec(("Estimates and quotations","Estimations et devis","Estimaciones y presupuestos"),DISCLAIMER,("Sending a request creates no obligation for either party.","L'envoi d'une demande n'engage aucune des parties.","Enviar una solicitud no obliga a ninguna de las partes."))
 + sec(("Project agreement","Contrat de projet","Acuerdo de proyecto"),("The written agreement states scope, deliverables, price, taxes, payment schedule, timeline, change procedure, acceptance, ownership, warranty, support, confidentiality and termination.","Le contrat écrit précise périmètre, livrables, prix, taxes, échéancier, calendrier, modifications, recette, propriété, garantie, support, confidentialité et résiliation.","El acuerdo escrito define alcance, entregables, precio, impuestos, pagos, plazos, cambios, aceptación, propiedad, garantía, soporte, confidencialidad y rescisión."))
 + sec(("Your responsibilities","Vos responsabilités","Sus responsabilidades"),("Provide accurate information and only content and access that you are entitled to share. Do not misuse the website or attempt to disrupt it.","Fournissez des informations exactes et seulement des contenus et accès que vous avez le droit de partager. N'utilisez pas le site de façon abusive.","Aporte información veraz y solo contenidos y accesos que tenga derecho a compartir. No haga un uso indebido del sitio."))
 + sec(("Third-party services","Services tiers","Servicios de terceros"),("Linked products and external providers have their own terms and availability.","Les produits liés et prestataires externes ont leurs propres conditions et disponibilités.","Los productos enlazados y proveedores externos tienen sus propias condiciones y disponibilidad."))
 + sec(("Liability","Responsabilité","Responsabilidad"),("The website is provided as is. To the extent permitted by law, we are not liable for indirect loss arising from its use. Nothing here limits rights that cannot legally be limited.","Le site est fourni en l'état. Dans les limites légales, nous ne répondons pas des dommages indirects liés à son usage. Les droits impératifs restent intacts.","El sitio se ofrece tal cual. En lo que permita la ley, no respondemos de daños indirectos por su uso. No se limitan derechos irrenunciables."))
 + sec(("Governing law","Droit applicable","Ley aplicable"), f'<p>{T(("Applicable law and courts","Droit et juridiction applicables","Ley y tribunales aplicables"))}: {ph("jurisdiction")}</p>'),
 ("Terms and conditions for studio.indpns.com.","Conditions générales de studio.indpns.com.","Términos y condiciones de studio.indpns.com."))

# ================= 404 =================
nf = ("Page not found","Page introuvable","Página no encontrada")
write("404", nf, nf, f'<section class="page-hero"><div class="wrap">{el("h1",nf)}{el("p",("This address does not exist. Go back to the home page or tell us what you were looking for.","Cette adresse n'existe pas. Revenez à l'accueil ou dites-nous ce que vous cherchiez.","Esta dirección no existe. Vuelva al inicio o díganos qué buscaba."),"class=\"lead\"")}<div class="actions">{el("a",HOME,"class=\"btn btn-primary\" href=\"/\"")}{el("a",LABEL["contact"],"class=\"btn btn-line\" href=\"/contact\"")}</div></div></section>', noindex=True)

# ================= assets and config files =================
MSG = {
 "msg.required":("This field is required.","Ce champ est obligatoire.","Este campo es obligatorio."),
 "msg.email":("Enter a valid email, like name@company.com.","Saisissez un e-mail valide, ex. nom@societe.com.","Escriba un correo válido, p. ej. nombre@empresa.com."),
 "msg.short":("Add a little more detail (at least 30 characters).","Ajoutez quelques détails (30 caractères minimum).","Añada más detalle (mínimo 30 caracteres)."),
 "msg.phone":("Enter your WhatsApp number so we can reply there.","Indiquez votre numéro WhatsApp pour la réponse.","Escriba su número de WhatsApp para responderle."),
 "msg.phonebad":("Use digits with the country code, e.g. +1 809 000 0000.","Chiffres avec indicatif, ex. +1 809 000 0000.","Use cifras con prefijo, p. ej. +1 809 000 0000."),
 "msg.consent":("Tick this box so we can use your details to reply.","Cochez la case pour que nous puissions répondre.","Marque la casilla para que podamos responder."),
 "msg.fix":("Please correct the fields marked above.","Corrigez les champs signalés ci-dessus.","Corrija los campos señalados."),
 "msg.sent":("Your request was sent. We will reply using your preferred contact method.","Votre demande est envoyée. Nous répondrons par le moyen choisi.","Su solicitud fue enviada. Responderemos por el medio elegido."),
 "msg.failed":("The request could not be sent. Your text is kept below so you can send it another way.","L'envoi a échoué. Votre texte est conservé ci-dessous pour l'envoyer autrement.","No se pudo enviar. Su texto queda abajo para enviarlo por otro medio."),
 "msg.mailto":("Not sent yet: your email application should open with the message ready. Press send there. If nothing opens, use the options below.","Pas encore envoyé : votre messagerie doit s'ouvrir avec le message prêt. Cliquez sur Envoyer. Sinon, utilisez les options ci-dessous.","Aún no enviado: su correo debería abrirse con el mensaje listo. Pulse enviar. Si no se abre, use las opciones de abajo."),
 "msg.wa":("Not sent yet: open WhatsApp below and send the prepared message.","Pas encore envoyé : ouvrez WhatsApp ci-dessous et envoyez le message préparé.","Aún no enviado: abra WhatsApp abajo y envíe el mensaje preparado."),
 "msg.noconfig":("Not sent: online sending is not available yet. Copy your message below so you do not lose it.","Non envoyé : l'envoi en ligne n'est pas encore disponible. Copiez votre message pour le conserver.","No enviado: el envío en línea aún no está disponible. Copie su mensaje para no perderlo."),
 "msg.yours":("Your message","Votre message","Su mensaje"),
 "msg.openmail":("Open email","Ouvrir l'e-mail","Abrir correo"),
 "msg.openwa":("Open WhatsApp","Ouvrir WhatsApp","Abrir WhatsApp"),
 "msg.copy":("Copy message","Copier le message","Copiar mensaje"),
 "msg.copied":("Copied","Copié","Copiado"),
}
for k,(a,b,c) in MSG.items(): EN[k], FR[k], ES[k] = a,b,c
shutil.copytree(ROOT/"static"/"assets", OUT/"assets", dirs_exist_ok=True)
runtime = (ROOT/"static"/"assets"/"js"/"i18n-runtime.js").read_text(encoding="utf-8")
(OUT/"assets/js/i18n-runtime.js").unlink()
(OUT/"assets/js/translations.js").write_text("window.I18N=" + json.dumps({"en":EN,"fr":FR,"es":ES}, ensure_ascii=False, separators=(",",":")) + ";\n" + runtime, encoding="utf-8")

def art(name, inner_svg):
    grid = "".join(f'<path d="M{x} 0V400"/>' for x in range(40,640,40)) + "".join(f'<path d="M0 {y}H640"/>' for y in range(40,400,40))
    (OUT/f"assets/images/{name}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 400" width="640" height="400"><rect width="640" height="400" fill="#102B35"/><g stroke="#1C444C">{grid}</g>{inner_svg}</svg>', encoding="utf-8")
(OUT/"assets/images").mkdir(parents=True, exist_ok=True)
art("mindus-forge",'<rect x="70" y="60" width="500" height="280" rx="10" fill="#0B222B" stroke="#35606A"/><g fill="#21C7B7"><rect x="100" y="100" width="120" height="10" rx="5"/><rect x="124" y="126" width="170" height="10" rx="5" opacity=".6"/><rect x="124" y="152" width="90" height="10" rx="5" opacity=".6"/><rect x="100" y="178" width="140" height="10" rx="5"/></g><rect x="340" y="100" width="200" height="70" rx="10" fill="#124B4A"/><rect x="380" y="186" width="160" height="50" rx="10" fill="#13A889"/><rect x="100" y="276" width="440" height="36" rx="8" fill="none" stroke="#21C7B7"/><path d="M470 52l8 24 24 8-24 8-8 24-8-24-24-8 24-8z" fill="#E6F7F1"/>')
art("indpns-market", "".join(f'<g transform="translate({80+c*170} {64+r*148})"><rect width="140" height="124" rx="8" fill="{"#13A889" if (r,c)==(0,1) else "#124B4A"}"/><path d="M70 22l30 16-30 16-30-16z" fill="#E6F7F1"/><path d="M40 42v22l30 16V58z" fill="#21C7B7"/><path d="M100 42v22L70 80V58z" fill="#8FDDD0"/><rect x="18" y="96" width="70" height="8" rx="4" fill="#E6F7F1" opacity=".8"/><rect x="100" y="96" width="22" height="8" rx="4" fill="#21C7B7"/></g>' for r in range(2) for c in range(3)))
art("indpns-cloud",'<path d="M230 190a56 56 0 0 1 6-112 80 80 0 0 1 152 4 54 54 0 0 1 16 108z" fill="#124B4A" stroke="#21C7B7" stroke-width="3"/><path d="M320 190v50M320 240H160v34M320 240h160v34M320 240v34" stroke="#21C7B7" stroke-width="3" fill="none"/>' + "".join(f'<g transform="translate({x} 274)"><rect width="110" height="66" rx="8" fill="#0B222B" stroke="#13A889" stroke-width="2"/><rect x="16" y="18" width="60" height="8" rx="4" fill="#E6F7F1"/><rect x="16" y="40" width="40" height="8" rx="4" fill="#21C7B7"/><circle cx="90" cy="44" r="5" fill="#13A889"/></g>' for x in (105,265,425)))
art("indpns-pay",'<g transform="rotate(-8 250 190)"><rect x="100" y="100" width="300" height="186" rx="16" fill="#13A889"/><rect x="128" y="148" width="52" height="38" rx="7" fill="#E6F7F1"/><rect x="128" y="222" width="170" height="10" rx="5" fill="#06231F"/><rect x="128" y="248" width="90" height="10" rx="5" fill="#06231F" opacity=".55"/></g><rect x="382" y="150" width="190" height="190" rx="14" fill="#FAFBF8"/><circle cx="477" cy="210" r="32" fill="#21C7B7"/><path d="M462 210l11 11 20-22" fill="none" stroke="#102B35" stroke-width="7"/><rect x="414" y="268" width="126" height="10" rx="5" fill="#102B35"/><rect x="438" y="294" width="78" height="10" rx="5" fill="#9CBDB4"/>')
(OUT/"assets/icons").mkdir(parents=True, exist_ok=True)
(OUT/"assets/icons/favicon.svg").write_text(LOGO.replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true"',''), encoding="utf-8")

(OUT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc></url>\n" for u in PAGES) + "</urlset>\n")
(OUT/"robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
(OUT/"_headers").write_text("""/*
  Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'self' https://formspree.io https://api.web3forms.com; form-action 'self'; base-uri 'self'; frame-ancestors 'none'; object-src 'none'
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()
  Strict-Transport-Security: max-age=31536000

/assets/fonts/*
  Cache-Control: public, max-age=31536000, immutable

/assets/images/*
  Cache-Control: public, max-age=86400
""")
(OUT/"_redirects").write_text("/quote /contact 301\n/work /portfolio 301\n")
print(len(PAGES), "indexable pages,", len(EN), "strings")
