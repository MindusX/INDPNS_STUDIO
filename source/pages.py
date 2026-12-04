# Page content. Executed by build.py. Every text is a tuple (English, French, Spanish).

# ---------- hero illustration ----------
def slab(n, top, label, detail, face):
    cx = 240
    return f'''<g class="layer l{n}">
<path d="M50 {top+95}v20L{cx} {top+210}V{top+190}z" fill="#124B4A"/>
<path d="M430 {top+95}v20L{cx} {top+210}V{top+190}z" fill="#102B35"/>
<path d="M{cx} {top} 430 {top+95} {cx} {top+190} 50 {top+95}z" fill="{face}" stroke="#13A889" stroke-width="1.5"/>
<g transform="matrix(1.9 .95 -1.9 .95 {cx} {top})">{detail}</g>
<g class="tag"><path d="M430 {top+95}h24" stroke="#13A889" stroke-width="1.5"/><circle cx="430" cy="{top+95}" r="4" fill="#21C7B7"/>{el("text",label,f'x="462" y="{top+100}"')}</g></g>'''
UI = '<g fill="#21C7B7"><rect x="12" y="12" width="76" height="12" rx="2" fill="#124B4A"/><rect x="12" y="32" width="34" height="56" rx="3"/><rect x="54" y="32" width="34" height="8" rx="2" fill="#9ADFD2"/><rect x="54" y="46" width="34" height="8" rx="2" fill="#9ADFD2"/><rect x="54" y="70" width="24" height="18" rx="3" fill="#13A889"/></g>'
LOGIC = '<g stroke="#21C7B7" stroke-width="1.4" fill="none"><path d="M18 22H50V50H80M50 50V80H24M80 50V78"/></g><g fill="#6FE0D2"><circle cx="18" cy="22" r="5"/><circle cx="50" cy="50" r="7"/><circle cx="80" cy="50" r="5"/><circle cx="24" cy="80" r="5"/><circle cx="80" cy="80" r="4"/></g>'
DATA = '<g fill="#13A889">' + "".join(f'<rect x="{12+c*27}" y="{14+r*19}" width="22" height="13" rx="2" opacity="{1 if r==0 else .38}"/>' for r in range(4) for c in range(3)) + '</g>'
CLOUD = '<g stroke="#13A889" stroke-width=".7" opacity=".55">' + "".join(f'<path d="M{v} 6V94M6 {v}H94"/>' for v in range(14,95,16)) + '</g>'
STACK = f'''<svg class="stack" viewBox="0 0 580 520" role="img" {at("aria-label",("Illustration of a software system in four layers: interface, logic, data and cloud","Illustration d'un système logiciel en quatre couches : interface, logique, données et cloud","Ilustración de un sistema de software en cuatro capas: interfaz, lógica, datos y nube"))}>
{slab(1,290,("Cloud","Cloud","Nube"),CLOUD,"#D5F1E9")}
{slab(2,200,("Data","Données","Datos"),DATA,"#E6F7F1")}
{slab(3,110,("Logic","Logique","Lógica"),LOGIC,"#12373F")}
{slab(4,20,("Interface","Interface","Interfaz"),UI,"#FFFFFF")}
<path class="signal" d="M50 115V405" fill="none" stroke="#13A889" stroke-width="4"/>
<path class="signal" d="M430 115V405" fill="none" stroke="#21C7B7" stroke-width="4"/>
</svg>'''

# ---------- portfolio ----------
PR = [
 dict(slug="mindus-forge", name="Mindus Forge", url="https://forge.indpns.com/",
  cat=("AI-powered software creation and engineering","Création et ingénierie logicielle assistées par l'IA","Creación e ingeniería de software con IA"),
  desc=("A platform for building software with an AI assistant, connected to the developer services used to store and host code.","Une plateforme pour créer des logiciels avec un assistant IA, connectée aux services de code et d'hébergement.","Una plataforma para crear software con un asistente de IA, conectada a servicios de código y alojamiento."),
  status=("In active development","En développement actif","En desarrollo activo"),
  live=[("AI chat assistant for software work","Assistant conversationnel IA pour le développement","Asistente de chat con IA para desarrollo"),("Plugin connections to GitHub, Vercel and Render","Connexions à GitHub, Vercel et Render","Conexiones con GitHub, Vercel y Render")],
  soon=[("Deployment carried out by the assistant","Déploiement effectué par l'assistant","Despliegue realizado por el asistente")],
  tech=[same("Python"),same("Flask"),("AI integration","Intégration IA","Integración de IA"),("Developer APIs","API pour développeurs","API para desarrolladores")]),
 dict(slug="indpns-market", name="INDPNS Market", url="https://market.indpns.com/",
  cat=("Digital products and software marketplace","Place de marché de produits numériques et logiciels","Marketplace de productos digitales y software"),
  desc=("The ecosystem's marketplace, dedicated to digital products and software.","La place de marché de l'écosystème, dédiée aux produits numériques et aux logiciels.","El marketplace del ecosistema, dedicado a productos digitales y software."),
  status=("Online","En ligne","En línea"),
  live=[("Public marketplace website","Site public de la place de marché","Sitio público del marketplace"),("Focus on digital products and software","Spécialisation produits numériques et logiciels","Enfoque en productos digitales y software")], soon=[],
  tech=[("Marketplace engineering","Ingénierie de marketplace","Ingeniería de marketplace"),("Digital commerce","Commerce numérique","Comercio digital")]),
 dict(slug="indpns-cloud", name="INDPNS Cloud", url="https://cloud.indpns.com/",
  cat=("Cloud services and file management","Services cloud et gestion de fichiers","Servicios en la nube y gestión de archivos"),
  desc=("A cloud management console at an early (MVP) stage, built on an account and identity foundation. It is not yet a full infrastructure provider.","Une console de gestion cloud au stade MVP, bâtie sur un socle de comptes et d'identité. Ce n'est pas encore un fournisseur d'infrastructure complet.","Una consola de gestión cloud en fase MVP, creada sobre una base de cuentas e identidad. Aún no es un proveedor de infraestructura completo."),
  status=("Early version (MVP)","Première version (MVP)","Versión inicial (MVP)"),
  live=[("Accounts, sessions and two-factor authentication","Comptes, sessions et double authentification","Cuentas, sesiones y doble factor"),("OAuth 2.0 and OpenID Connect","OAuth 2.0 et OpenID Connect","OAuth 2.0 y OpenID Connect"),("Project console and resource request records","Console de projets et demandes de ressources","Consola de proyectos y solicitudes de recursos")],
  soon=[("File and object storage","Stockage de fichiers et d'objets","Almacenamiento de archivos y objetos"),("Compute and managed databases","Calcul et bases de données gérées","Cómputo y bases de datos gestionadas"),("DNS, CDN, metrics and billing","DNS, CDN, métriques et facturation","DNS, CDN, métricas y facturación")],
  tech=[same("Python"),same("Flask"),same("PostgreSQL"),same("Redis"),same("Docker")]),
 dict(slug="indpns-pay", name="INDPNS Pay", url="https://pay.indpns.com/",
  cat=("Payment infrastructure and financial technology","Infrastructure de paiement et technologie financière","Infraestructura de pagos y tecnología financiera"),
  desc=("The ecosystem's payment and financial technology product. See its website for what is available today.","Le produit de paiement et de technologie financière de l'écosystème. Consultez son site pour connaître les fonctions disponibles.","El producto de pagos y tecnología financiera del ecosistema. Consulte su sitio para ver lo disponible hoy."),
  status=("See site for availability","Disponibilité à vérifier sur le site","Consulte disponibilidad en el sitio"),
  live=[("Public product website","Site public du produit","Sitio público del producto"),("Focus on payment infrastructure","Axé sur l'infrastructure de paiement","Enfocado en infraestructura de pagos")], soon=[],
  tech=[("Payment interfaces","Interfaces de paiement","Interfaces de pago"),("Financial technology","Technologie financière","Tecnología financiera")]),
]
def thumb(p):
    alt = (f"Illustration representing {p['name']}", f"Illustration représentant {p['name']}", f"Ilustración que representa {p['name']}")
    return f'<a class="thumb" href="{p["url"]}" rel="noopener" target="_blank" tabindex="-1"><img src="/assets/images/{p["slug"]}.svg" width="640" height="400" loading="lazy" {at("alt",alt)}></a>'
def visit(p):
    t = (f"Visit {p['name']}", f"Visiter {p['name']}", f"Visitar {p['name']}")
    return el("a", t, f'class="more" href="{p["url"]}" rel="noopener" target="_blank"')

def service_index():
    return '<ul class="index">' + "".join(f'<li><a href="/services#{s["slug"]}">{icon(s["icon"])}<div>{el("h3",s["name"])}{el("p",s["desc"])}</div></a></li>' for s in S) + "</ul>"

STEPS = [
 (("Discovery and requirements","Découverte et besoins","Descubrimiento y requisitos"),("We clarify your goals, users, constraints and what success looks like.","Nous précisons vos objectifs, utilisateurs, contraintes et critères de réussite.","Aclaramos objetivos, usuarios, límites y criterios de éxito."),("A written summary of needs for you to correct or confirm.","Une synthèse écrite des besoins, à corriger ou valider.","Un resumen escrito de necesidades para corregir o confirmar.")),
 (("Technical assessment","Étude technique","Evaluación técnica"),("We examine feasibility, integrations, existing code and risks.","Nous examinons la faisabilité, les intégrations, le code existant et les risques.","Analizamos viabilidad, integraciones, código existente y riesgos."),("A recommended approach, with open questions and risks.","Une approche recommandée, avec les questions ouvertes et les risques.","Un enfoque recomendado, con dudas y riesgos.")),
 (("Proposal and quotation","Proposition et devis","Propuesta y presupuesto"),("We set out scope, price, schedule, payment terms and ownership.","Nous détaillons périmètre, prix, calendrier, paiement et propriété.","Detallamos alcance, precio, calendario, pagos y propiedad."),("A proposal to review. Development starts only after agreement.","Une proposition à examiner. Le développement ne commence qu'après accord.","Una propuesta para revisar. El desarrollo empieza solo tras el acuerdo.")),
 (("Project planning","Planification","Planificación"),("We break the work into milestones and agree how we will communicate.","Nous découpons le travail en jalons et convenons des échanges.","Dividimos el trabajo en hitos y acordamos cómo comunicarnos."),("A milestone plan and the list of content and access we need.","Un plan de jalons et la liste des contenus et accès nécessaires.","Un plan de hitos y la lista de contenidos y accesos necesarios.")),
 (("Design and development","Design et développement","Diseño y desarrollo"),("We design the interface, then build in increments you can review.","Nous concevons l'interface puis développons par incréments à valider.","Diseñamos la interfaz y desarrollamos en entregas que puede revisar."),("Reviewable previews and progress updates at each milestone.","Des aperçus et un point d'avancement à chaque jalon.","Vistas previas e informes de avance en cada hito.")),
 (("Testing and quality assurance","Tests et assurance qualité","Pruebas y control de calidad"),("We check functions, devices, accessibility basics and security basics.","Nous vérifions fonctions, appareils, accessibilité et sécurité de base.","Comprobamos funciones, dispositivos, accesibilidad y seguridad básicas."),("A list of what was tested and any known limits.","La liste des points testés et des limites connues.","La lista de lo probado y las limitaciones conocidas.")),
 (("Delivery and deployment","Livraison et mise en ligne","Entrega y despliegue"),("After your approval, we publish and verify the live version.","Après votre validation, nous publions et vérifions la version en ligne.","Tras su aprobación, publicamos y verificamos la versión en producción."),("The deliverables named in the proposal and handover notes.","Les livrables prévus et les notes de passation.","Los entregables acordados y las notas de entrega.")),
 (("Maintenance and continued support","Maintenance et suivi","Mantenimiento y soporte"),("If agreed, we keep the system updated and improve it over time.","Si convenu, nous maintenons le système à jour et l'améliorons.","Si se acuerda, mantenemos el sistema actualizado y lo mejoramos."),("A record of the work done under your support arrangement.","Un relevé des travaux réalisés dans le cadre du suivi.","Un registro del trabajo realizado en el soporte.")),
]
PRICES = [
 (("Landing pages","Pages d'atterrissage","Páginas de aterrizaje"),150,("One focused page with sections, contact action and responsive layout","Une page ciblée avec sections, contact et affichage responsive","Una página enfocada con secciones, contacto y diseño adaptable")),
 (("Business websites","Sites vitrines d'entreprise","Sitios web corporativos"),250,("Several pages presenting your company, services and contact options","Plusieurs pages présentant entreprise, services et contacts","Varias páginas sobre su empresa, servicios y contacto")),
 (("Website modernization","Modernisation de site","Modernización de sitios"),300,("Redesign and technical improvement of an existing site","Refonte et amélioration technique d'un site existant","Rediseño y mejora técnica de un sitio existente")),
 (("E-commerce projects","Projets e-commerce","Proyectos de comercio electrónico"),350,("Catalog, cart, checkout and a payment provider","Catalogue, panier, paiement et prestataire","Catálogo, carrito, pago y proveedor de cobro")),
 (("Custom web applications","Applications web sur mesure","Aplicaciones web a medida"),600,("A defined workflow with accounts and data","Un processus défini avec comptes et données","Un flujo definido con cuentas y datos")),
 (("AI integrations and automation","Intégrations IA et automatisation","Integraciones de IA y automatización"),200,("One scoped use case connected to your tools","Un cas d'usage cadré et connecté à vos outils","Un caso de uso definido y conectado a sus herramientas")),
]
def money(n): return (f"from ${n}", f"à partir de {n} $", f"desde ${n}")
DISCLAIMER = ("These are indicative starting estimates in US dollars, not fixed quotations. The final price depends on technical requirements and project complexity.",
 "Ces montants en dollars américains sont des estimations de départ indicatives, non des devis fermes. Le prix final dépend des exigences techniques et de la complexité.",
 "Son estimaciones iniciales orientativas en dólares estadounidenses, no presupuestos cerrados. El precio final depende de los requisitos técnicos y la complejidad.")

# ================= HOME =================
facts = [
 ("layers",("Our own product ecosystem","Notre propre écosystème","Ecosistema propio de productos"),("Forge, Market, Cloud and Pay","Forge, Market, Cloud et Pay","Forge, Market, Cloud y Pay")),
 ("doc",("Written scope first","Un périmètre écrit d'abord","Primero, alcance por escrito"),("You approve before we build","Vous validez avant le développement","Usted aprueba antes de construir")),
 ("globe",("Three working languages","Trois langues de travail","Tres idiomas de trabajo"),("English, French and Spanish","Anglais, français et espagnol","Inglés, francés y español")),
 ("window",("Remote, international delivery","Collaboration internationale à distance","Trabajo internacional en remoto"),("Review progress wherever you are","Suivez l'avancement où que vous soyez","Revise avances desde donde esté")),
]
caps = [
 (("Interfaces","Interfaces","Interfaces"),[same("HTML"),same("CSS"),same("JavaScript"),("Responsive design","Design responsive","Diseño adaptable"),("Accessibility","Accessibilité","Accesibilidad")]),
 (("Back end and data","Back-end et données","Backend y datos"),[same("Python"),same("Flask"),same("PostgreSQL"),same("Redis"),same("REST API")]),
 (("AI and automation","IA et automatisation","IA y automatización"),[("AI assistants","Assistants IA","Asistentes de IA"),("Chatbots","Chatbots","Chatbots"),("Model APIs","API de modèles","API de modelos"),("Workflows","Flux automatisés","Flujos de trabajo")]),
 (("Cloud and security","Cloud et sécurité","Nube y seguridad"),[same("Docker"),same("Cloudflare"),same("Render"),same("OAuth 2.0 / OIDC"),("Two-factor sign-in","Double authentification","Doble factor")]),
]
why = [
 (("We build our own products","Nous créons nos propres produits","Creamos productos propios"),("Running an ecosystem of platforms keeps our advice grounded in what it takes to ship and maintain software.","Faire vivre un écosystème de plateformes ancre nos conseils dans la réalité de la livraison et de la maintenance.","Mantener un ecosistema de plataformas basa nuestro consejo en lo que cuesta publicar y mantener software.")),
 (("Clear scope and price","Périmètre et prix clairs","Alcance y precio claros"),("You see what is included, what is not and what could change the cost.","Vous voyez ce qui est inclus, ce qui ne l'est pas et ce qui peut modifier le coût.","Verá qué incluye, qué no y qué podría cambiar el coste.")),
 (("Sized to your business","Adapté à votre taille","A la medida de su negocio"),("We recommend the simplest architecture that does the job, to keep running costs low.","Nous recommandons l'architecture la plus simple qui répond au besoin, pour limiter les coûts.","Recomendamos la arquitectura más sencilla que cumpla, para contener costes.")),
 (("Honest about limits","Francs sur les limites","Honestos sobre los límites"),("If something is risky, unrealistic or unnecessary, we say so before you pay for it.","Si un point est risqué, irréaliste ou inutile, nous le disons avant que vous payiez.","Si algo es arriesgado, irreal o innecesario, lo decimos antes de que pague.")),
]
engage = [
 (("Defined project","Projet défini","Proyecto definido"),("For a clear need such as a website or a single integration.","Pour un besoin clair : site web ou intégration précise.","Para una necesidad clara: un sitio o una integración."),[("Agreed scope and quotation","Périmètre et devis convenus","Alcance y presupuesto acordados"),("Milestone reviews","Validations par jalons","Revisión por hitos"),("Handover","Passation","Entrega")]),
 (("Phased product build","Produit par phases","Producto por fases"),("For SaaS, marketplaces and applications that grow in stages.","Pour SaaS, places de marché et applications évolutives.","Para SaaS, marketplaces y aplicaciones que crecen por etapas."),[("First version, then iterations","Première version puis itérations","Primera versión y luego iteraciones"),("Each phase quoted","Chaque phase chiffrée","Cada fase presupuestada"),("Priorities reviewed between phases","Priorités revues entre phases","Prioridades revisadas entre fases")]),
 (("Maintenance and support","Maintenance et support","Mantenimiento y soporte"),("For a live system that needs a dependable technical partner.","Pour un système en production qui a besoin d'un partenaire technique.","Para un sistema en producción que necesita un socio técnico."),[("Defined coverage","Couverture définie","Cobertura definida"),("Updates and fixes","Mises à jour et correctifs","Actualizaciones y correcciones"),("Small improvements","Petites évolutions","Pequeñas mejoras")]),
]
home_faq = [F[2][2][0], F[3][2][0], F[5][2][0], F[8][2][0]]
body = f'''<section class="hero"><div class="wrap"><div>
{el("h1",("Engineering Digital Solutions That Move Businesses Forward.","Des solutions numériques conçues pour faire avancer les entreprises.","Ingeniería de soluciones digitales que impulsan los negocios."))}
{el("p",("We design, build and modernize powerful digital products, intelligent software and scalable technology solutions for ambitious businesses worldwide.","Nous concevons, développons et modernisons des produits numériques performants, des logiciels intelligents et des solutions évolutives pour les entreprises ambitieuses du monde entier.","Diseñamos, desarrollamos y modernizamos productos digitales potentes, software inteligente y soluciones escalables para empresas ambiciosas de todo el mundo."),'class="lead"')}
<div class="actions">{el("a",START,'class="btn btn-primary" href="/contact"')}{el("a",WORK,'class="btn btn-line" href="/portfolio"')}</div></div>
<div>{STACK}</div></div></section>
<section class="facts" {at("aria-label",("Studio at a glance","Le studio en bref","El estudio en resumen"))}><div class="wrap"><ul>{"".join(f"<li>{icon(i)}<div>{el('strong',a)}{el('small',b)}</div></li>" for i,a,b in facts)}</ul></div></section>
<section class="sec"><div class="wrap grid two"><div>{el("h2",("A development studio that builds its own technology","Un studio qui développe sa propre technologie","Un estudio que construye su propia tecnología"))}</div><div>
{el("p",("Studio INDPNS is the client-facing engineering studio of the INDPNS ecosystem. We apply the same practical work behind our own platforms to your website, application or automation.","Studio INDPNS est le studio d'ingénierie de l'écosystème INDPNS au service des clients. Nous mettons le savoir-faire de nos plateformes au service de votre site, application ou automatisation.","Studio INDPNS es el estudio de ingeniería del ecosistema INDPNS para clientes. Aplicamos la experiencia de nuestras plataformas a su sitio, aplicación o automatización."),'class="lead"')}
{el("p",("You bring the business goal. We turn it into a written scope, a sensible architecture and working software.","Vous apportez l'objectif. Nous en faisons un périmètre écrit, une architecture adaptée et un logiciel qui fonctionne.","Usted trae el objetivo. Lo convertimos en un alcance escrito, una arquitectura sensata y software que funciona."))}
{el("a",("About the studio","Découvrir le studio","Conocer el estudio"),'class="more" href="/about"')}</div></div></section>
<section class="sec sec-white"><div class="wrap">{head_block(("What we can build for you","Ce que nous pouvons créer pour vous","Lo que podemos crear para usted"))}{service_index()}</div></section>
<section class="sec"><div class="wrap">{head_block(("Technology from our own ecosystem","La technologie de notre écosystème","Tecnología de nuestro ecosistema"),("Four products we develop under the INDPNS name, each at its own stage.","Quatre produits développés sous la marque INDPNS, chacun à son stade.","Cuatro productos que desarrollamos bajo la marca INDPNS, cada uno en su etapa."))}
<div class="projects">{"".join(f'<article class="project">{thumb(p)}<h3>{p["name"]}</h3>{el("p",p["cat"],"class=\"cat\"")}{el("p",p["desc"])}{visit(p)}</article>' for p in PR)}</div>
<div class="actions">{el("a",("See the full portfolio","Voir toutes les réalisations","Ver el portafolio completo"),'class="btn btn-line" href="/portfolio"')}</div></div></section>
<section class="sec sec-dark"><div class="wrap">{head_block(("Technology capabilities","Nos compétences techniques","Capacidades tecnológicas"),("Tools chosen for the project, not the other way round.","Des outils choisis pour le projet, et non l'inverse.","Herramientas elegidas para el proyecto, no al revés."))}
<div class="caps">{"".join(f"<div>{el('h3',a)}{tags(b)}</div>" for a,b in caps)}</div></div></section>
<section class="sec sec-white"><div class="wrap">{head_block(("Why work with INDPNS","Pourquoi travailler avec INDPNS","Por qué trabajar con INDPNS"))}<div class="defs">{"".join(f"<div>{el('h3',a)}{el('p',b)}</div>" for a,b in why)}</div></div></section>
<section class="sec sec-mint"><div class="wrap">{head_block(("How a project moves from idea to launch","De l'idée à la mise en ligne","De la idea a la publicación"))}
<ol class="flow">{"".join(f"<li>{el('h3',a)}{el('p',b)}</li>" for a,b,c in STEPS)}</ol>{el("a",("See what you receive at each step","Voir les livrables de chaque étape","Ver lo que recibe en cada paso"),'class="more" href="/process"')}</div></section>
<section class="sec"><div class="wrap">{head_block(("Ways to work together","Formules de collaboration","Formas de colaborar"))}<div class="plans">{"".join(f'<div class="plan">{el("h3",a)}{el("p",b)}{ticks(c)}{el("a",QUOTE,"class=\"btn btn-line\" href=\"/contact\"")}</div>' for a,b,c in engage)}</div></div></section>
<section class="sec sec-white"><div class="wrap grid two"><div>{el("h2",("Common questions","Questions fréquentes","Preguntas habituales"))}{el("a",("Read all answers","Lire toutes les réponses","Leer todas las respuestas"),'class="more" href="/faq"')}</div>
<div>{"".join(qa(f"h{i}",q,a) for i,(q,a) in enumerate(home_faq))}</div></div></section>
{final_cta()}'''
write("index",("Studio INDPNS | Digital Engineering, Software and AI Studio","Studio INDPNS | Studio d'ingénierie numérique, logiciels et IA","Studio INDPNS | Estudio de ingeniería digital, software e IA"),
 ("Studio INDPNS designs, builds and modernizes websites, applications, SaaS platforms and AI automation for businesses worldwide.","Studio INDPNS conçoit, développe et modernise sites, applications, plateformes SaaS et automatisations IA pour les entreprises.","Studio INDPNS diseña, desarrolla y moderniza sitios, aplicaciones, plataformas SaaS y automatización con IA."),
 body, ld=[{"@context":"https://schema.org","@type":"Organization","name":"Studio INDPNS","url":BASE+"/","logo":BASE+"/assets/icons/favicon.svg","description":TAGLINE[0],"parentOrganization":{"@type":"Organization","name":"INDPNS","url":"https://indpns.com/"}}])

# ================= SERVICES =================
def inner(slug, h1, lead, content, desc, scripts=(), ld=(), cta=True):
    write(slug, LABEL[slug], desc, page_hero(h1, lead, [(LABEL[slug], None)]) + content + (final_cta() if cta else ""),
          cur=slug, scripts=scripts, ld=[crumbs_ld(LABEL[slug][0], slug), *ld])

rows = ""
for s in S:
    price = money(s["price"]) if s["price"] else ("Quoted after assessment","Devis après étude","Presupuesto tras evaluación")
    ask = el("a", QUOTE, f'class="btn btn-primary" href="/contact?service={s["slug"]}"')
    rows += f'''<article class="service" id="{s["slug"]}"><div>{icon(s["icon"])}{el("h2",s["name"])}{el("p",s["desc"],'class="lead"')}{el("p",price,'class="price"')}{ask}</div>
<div class="split"><div>{el("h3",("Business benefits","Bénéfices","Beneficios"))}{ticks(s["ben"])}</div><div>{el("h3",("Typical deliverables","Livrables types","Entregables habituales"))}{ticks(s["dlv"])}</div></div></article>'''
inner("services",("Services for every stage of a digital product","Des services pour chaque étape d'un produit numérique","Servicios para cada etapa de un producto digital"),
 ("From a first landing page to a platform with accounts and payments.","De la première page à une plateforme avec comptes et paiements.","Desde una primera página hasta una plataforma con cuentas y pagos."),
 f'<section class="sec"><div class="wrap">{rows}<div class="note">{el("p",DISCLAIMER)}</div></div></section>',
 ("Web development, SaaS, AI automation, e-commerce, marketplaces, payments, cloud, APIs, modernization and maintenance.","Développement web, SaaS, IA, e-commerce, marketplaces, paiements, cloud, API, modernisation et maintenance.","Desarrollo web, SaaS, IA, comercio electrónico, marketplaces, pagos, nube, API, modernización y mantenimiento."),
 ld=[{"@context":"https://schema.org","@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"item":{"@type":"Service","name":s["name"][0],"description":s["desc"][0],"url":f'{BASE}/services#{s["slug"]}',"provider":{"@type":"Organization","name":"Studio INDPNS"}}} for i,s in enumerate(S)]}])

# ================= SOLUTIONS =================
SOL = [
 (("Startups","Startups","Startups"),("An idea with limited time and budget, and no technical team yet.","Une idée, un temps et un budget limités, pas encore d'équipe technique.","Una idea, tiempo y presupuesto limitados y sin equipo técnico."),("Cut the idea to a testable first version and build it on maintainable foundations.","Réduire l'idée à une première version testable sur des bases maintenables.","Reducir la idea a una primera versión comprobable sobre bases mantenibles."),("Real feedback sooner and less money spent on guesses.","Des retours réels plus tôt, moins d'argent misé sur des suppositions.","Opiniones reales antes y menos dinero gastado en suposiciones.")),
 (("Small and medium businesses","Petites et moyennes entreprises","Pequeñas y medianas empresas"),("Orders, bookings and records scattered across messages and spreadsheets.","Commandes, réservations et données dispersées entre messages et tableurs.","Pedidos, reservas y datos repartidos entre mensajes y hojas de cálculo."),("Digitise the most costly process first, with a simple tool your staff can use.","Digitaliser d'abord le processus le plus coûteux avec un outil simple.","Digitalizar primero el proceso más caro con una herramienta sencilla."),("Fewer errors, faster replies and a clearer view of activity.","Moins d'erreurs, des réponses plus rapides, une activité plus lisible.","Menos errores, respuestas más rápidas y una visión más clara.")),
 (("E-commerce businesses","Commerces en ligne","Negocios de comercio electrónico"),("A slow store, a confusing checkout or manual order handling.","Une boutique lente, un paiement confus ou des commandes traitées à la main.","Tienda lenta, pago confuso o pedidos gestionados a mano."),("Streamline catalog and checkout, connect payments and automate follow-up.","Simplifier catalogue et paiement, connecter les encaissements, automatiser le suivi.","Simplificar catálogo y pago, conectar cobros y automatizar el seguimiento."),("A smoother purchase and less administrative work.","Un achat plus fluide et moins d'administratif.","Una compra más fluida y menos administración.")),
 (("Digital entrepreneurs","Entrepreneurs du numérique","Emprendedores digitales"),("Products or expertise to sell, but no platform of your own.","Des produits ou une expertise à vendre, sans plateforme à vous.","Productos o conocimientos que vender, sin plataforma propia."),("Build a focused site, store or subscription space with low running costs.","Créer un site, une boutique ou un espace abonné à faibles coûts.","Crear un sitio, tienda o zona de suscripción de bajo coste."),("A channel you control, ready to grow with demand.","Un canal que vous maîtrisez et qui peut grandir.","Un canal que usted controla y que puede crecer.")),
 (("Technology companies","Entreprises technologiques","Empresas tecnológicas"),("A backlog your team cannot absorb, or integrations that keep slipping.","Un backlog que l'équipe n'absorbe pas, des intégrations qui glissent.","Trabajo pendiente que el equipo no absorbe e integraciones que se retrasan."),("Take on a scoped module, API or integration with documented interfaces.","Prendre en charge un module, une API ou une intégration cadrée et documentée.","Asumir un módulo, API o integración definida y documentada."),("Progress on the roadmap without losing control of the codebase.","Une feuille de route qui avance sans perdre la maîtrise du code.","Avance en la hoja de ruta sin perder el control del código.")),
 (("Financial technology businesses","Entreprises fintech","Empresas fintech"),("Payment flows where statuses, errors and traceability matter.","Des flux de paiement où statuts, erreurs et traçabilité comptent.","Flujos de pago donde importan estados, errores y trazabilidad."),("Integrate established providers and design reliable records and access rules. Regulatory obligations remain assessed with your advisers.","Intégrer des prestataires reconnus, fiabiliser les enregistrements et les droits. Les obligations réglementaires sont évaluées avec vos conseils.","Integrar proveedores reconocidos y diseñar registros y permisos fiables. Las obligaciones regulatorias se evalúan con sus asesores."),("Clearer transaction handling and fewer silent failures.","Un suivi des transactions plus clair et moins d'échecs silencieux.","Gestión de transacciones más clara y menos fallos silenciosos.")),
 (("Professional service companies","Sociétés de services professionnels","Empresas de servicios profesionales"),("Clients struggle to understand the offer, book or send documents.","Les clients peinent à comprendre l'offre, réserver ou transmettre des documents.","A los clientes les cuesta entender la oferta, reservar o enviar documentos."),("Present services clearly and add intake, scheduling or an assistant.","Présenter clairement les services, ajouter formulaires, rendez-vous ou assistant.","Presentar los servicios con claridad y añadir formularios, citas o un asistente."),("Better-qualified inquiries and less back-and-forth.","Des demandes mieux qualifiées et moins d'allers-retours.","Consultas mejor cualificadas y menos idas y venidas.")),
]
rows = "".join(f'''<article class="service"><div>{el("h2",n)}{el("a",("Discuss your case","Parler de votre cas","Comentar su caso"),'class="more" href="/contact"')}</div>
<div>{el("h3",("The problem","Le problème","El problema"))}{el("p",p)}{el("h3",("Our approach","Notre approche","Nuestro enfoque"))}{el("p",a)}{el("h3",("The benefit","Le bénéfice","El beneficio"))}{el("p",b)}</div></article>''' for n,p,a,b in SOL)
inner("solutions",("Solutions shaped around your kind of business","Des solutions adaptées à votre activité","Soluciones adaptadas a su tipo de negocio"),
 ("The problems we address, how we approach them and what you gain.","Les problèmes traités, notre approche et ce que vous y gagnez.","Los problemas que abordamos, cómo y qué gana usted."),
 f'<section class="sec"><div class="wrap">{rows}</div></section>',
 ("Digital solutions for startups, SMEs, online stores, entrepreneurs, tech, fintech and professional service companies.","Solutions numériques pour startups, PME, commerces, entrepreneurs, tech, fintech et services.","Soluciones digitales para startups, pymes, tiendas, emprendedores, tecnológicas, fintech y servicios."))

# ================= PORTFOLIO =================
rows = ""
for p in PR:
    soon = (el("h3",("In preparation","En préparation","En preparación")) + ticks(p["soon"],"ticks soon")) if p["soon"] else ""
    rows += f'''<article class="case" id="{p["slug"]}">{thumb(p)}<div>{el("span",p["status"],'class="status"')}<h2>{p["name"]}</h2>{el("p",p["cat"],'class="cat"')}{el("p",p["desc"])}
<div class="split"><div>{el("h3",("Available now","Disponible","Disponible"))}{ticks(p["live"])}</div><div>{soon}</div></div>
{el("h4",("Expertise demonstrated","Expertise mise en œuvre","Experiencia demostrada"))}{tags(p["tech"])}<div class="actions">{visit(p)}</div></div></article>'''
inner("portfolio",("Products we engineer ourselves","Les produits que nous développons","Productos que desarrollamos nosotros"),
 ("These are INDPNS ecosystem products, not client work. Each one shows its current stage.","Il s'agit de produits de l'écosystème INDPNS, non de projets clients. Chacun indique son stade.","Son productos del ecosistema INDPNS, no trabajos de clientes. Cada uno indica su etapa."),
 f'<section class="sec"><div class="wrap">{rows}<div class="note">{el("p",("Illustrations are representative artwork, not screenshots. Product features evolve; each product website is the reference.","Les illustrations sont des visuels représentatifs, non des captures. Les fonctions évoluent ; le site de chaque produit fait foi.","Las ilustraciones son representativas, no capturas. Las funciones evolucionan; el sitio de cada producto es la referencia."))}</div></div></section>',
 ("Mindus Forge, INDPNS Market, INDPNS Cloud and INDPNS Pay: the products behind our engineering experience.","Mindus Forge, INDPNS Market, Cloud et Pay : les produits derrière notre expérience.","Mindus Forge, INDPNS Market, Cloud y Pay: los productos tras nuestra experiencia."))

# ================= ABOUT =================
AB = [
 (("Our identity","Notre identité","Nuestra identidad"),("Studio INDPNS is an international technology development studio, and the services arm of the INDPNS ecosystem.","Studio INDPNS est un studio international de développement technologique et le pôle services de l'écosystème INDPNS.","Studio INDPNS es un estudio internacional de desarrollo tecnológico y el área de servicios del ecosistema INDPNS.")),
 (("Our mission","Notre mission","Nuestra misión"),("To give businesses useful, maintainable software at a scope and cost that make sense for them.","Offrir aux entreprises des logiciels utiles et maintenables, à une échelle et un coût cohérents.","Ofrecer a las empresas software útil y mantenible, con un alcance y coste razonables.")),
 (("Our vision","Notre vision","Nuestra visión"),("A connected set of tools and services that helps businesses anywhere build and operate online.","Un ensemble d'outils et de services connectés pour créer et opérer en ligne, partout.","Un conjunto conectado de herramientas y servicios para crear y operar en línea desde cualquier lugar.")),
 (("Engineering philosophy","Philosophie d'ingénierie","Filosofía de ingeniería"),("Prefer simple architecture, readable code and decisions that can be explained. Add complexity only when the need is proven.","Privilégier une architecture simple, un code lisible et des choix explicables. N'ajouter de complexité que si le besoin est prouvé.","Preferir arquitectura simple, código legible y decisiones explicables. Añadir complejidad solo si se demuestra necesaria.")),
 (("Innovation and technology","Innovation et technologie","Innovación y tecnología"),("We adopt new tools, including AI, where they improve a real task, and keep people responsible for important decisions.","Nous adoptons les nouveaux outils, dont l'IA, quand ils améliorent une tâche réelle, en gardant l'humain responsable.","Adoptamos nuevas herramientas, incluida la IA, cuando mejoran una tarea real, con personas responsables de lo importante.")),
 (("Quality standards","Exigences de qualité","Estándares de calidad"),("Responsive layouts, accessibility basics, input validation, secrets kept out of public code and testing before release.","Affichage responsive, bases d'accessibilité, validation des saisies, secrets hors du code public et tests avant livraison.","Diseño adaptable, accesibilidad básica, validación de datos, secretos fuera del código público y pruebas previas.")),
 (("Our commitment to clients","Notre engagement","Nuestro compromiso"),("Written scope, visible progress, honest advice about risks and no promise of unlimited work.","Un périmètre écrit, un avancement visible, des conseils francs et aucune promesse de travail illimité.","Alcance escrito, avances visibles, consejo honesto y ninguna promesa de trabajo ilimitado.")),
 (("The INDPNS ecosystem","L'écosystème INDPNS","El ecosistema INDPNS"),("Mindus Forge, INDPNS Market, INDPNS Cloud and INDPNS Pay are developed under the same name and inform the way we work.","Mindus Forge, INDPNS Market, INDPNS Cloud et INDPNS Pay sont développés sous la même marque et nourrissent notre méthode.","Mindus Forge, INDPNS Market, INDPNS Cloud e INDPNS Pay se desarrollan bajo la misma marca y guían nuestra forma de trabajar.")),
]
inner("about",("Engineering with a product mindset","Une ingénierie pensée comme un produit","Ingeniería con mentalidad de producto"),
 ("Who we are, what we aim for and how we hold ourselves to it.","Qui nous sommes, nos objectifs et la façon dont nous les tenons.","Quiénes somos, qué buscamos y cómo lo cumplimos."),
 f'<section class="sec"><div class="wrap"><div class="defs">{"".join(f"<div>{el('h2',a)}{el('p',b)}</div>" for a,b in AB)}</div><div class="actions">{el("a",WORK,"class=\"btn btn-line\" href=\"/portfolio\"")}</div></div></section>',
 ("Studio INDPNS: identity, mission, vision, engineering philosophy and link with the INDPNS ecosystem.","Studio INDPNS : identité, mission, vision, philosophie d'ingénierie et écosystème INDPNS.","Studio INDPNS: identidad, misión, visión, filosofía de ingeniería y ecosistema INDPNS."))

# ================= PROCESS =================
steps = "".join(f'''<div class="step"><span class="num" aria-hidden="true">{i+1}</span><div class="qa"><h2><button type="button" data-acc{" data-open" if i==0 else ""} aria-expanded="true" aria-controls="step{i}">{T(a)}</button></h2>
<div class="panel" id="step{i}">{el("p",b)}{el("h4",("What you receive","Ce que vous recevez","Lo que recibe"))}{el("p",c)}</div></div></div>''' for i,(a,b,c) in enumerate(STEPS))
inform = [
 (("Milestone updates","Points par jalon","Avances por hito"),("At each milestone you receive what was done, what comes next and what we need from you.","À chaque jalon : le travail fait, la suite et ce que nous attendons de vous.","En cada hito: lo hecho, lo siguiente y lo que necesitamos de usted.")),
 (("Reviewable previews","Aperçus à valider","Vistas previas"),("Where the project allows, you can try work in a preview before release.","Quand le projet le permet, vous testez le travail avant sa publication.","Cuando es posible, prueba el trabajo antes de publicarlo.")),
 (("Written decisions","Décisions écrites","Decisiones por escrito"),("Scope changes, their cost and schedule effect are confirmed in writing.","Les changements, leur coût et leur effet sur le calendrier sont confirmés par écrit.","Los cambios, su coste y efecto en plazos se confirman por escrito.")),
]
inner("process",("A clear path from first message to support","Un parcours clair, du premier message au suivi","Un camino claro desde el primer mensaje al soporte"),
 ("Eight steps. Open each one to see what happens and what you receive.","Huit étapes. Ouvrez chacune pour voir son déroulement et ses livrables.","Ocho pasos. Abra cada uno para ver qué ocurre y qué recibe."),
 f'<section class="sec"><div class="wrap grid two"><div>{head_block(("The project lifecycle","Le cycle du projet","El ciclo del proyecto"),("Some small projects combine steps; none skips written agreement.","Les petits projets regroupent parfois des étapes, jamais l'accord écrit.","Los proyectos pequeños pueden combinar pasos, nunca omitir el acuerdo escrito."))}</div><div>{steps}</div></div></section><section class="sec sec-mint"><div class="wrap">{head_block(("How you stay informed","Comment vous restez informé","Cómo se mantiene informado"))}<div class="plans">{"".join(f'<div class="plan">{el("h3",a)}{el("p",b)}</div>' for a,b in inform)}</div></div></section>',
 ("Discovery, assessment, proposal, planning, development, testing, deployment and support.","Découverte, étude, devis, planification, développement, tests, mise en ligne et suivi.","Descubrimiento, evaluación, propuesta, planificación, desarrollo, pruebas, despliegue y soporte."))

# ================= PRICING =================
trs = "".join(f'<tr><th scope="row">{T(n)}{el("small",d)}</th>{el("td",money(p))}</tr>' for n,p,d in PRICES)
scope = [("Requirements review and written scope","Analyse des besoins et périmètre écrit","Análisis de requisitos y alcance escrito"),("Responsive design for mobile and desktop","Design adapté mobile et ordinateur","Diseño para móvil y escritorio"),("Development of the agreed features","Développement des fonctions convenues","Desarrollo de las funciones acordadas"),("Testing before delivery","Tests avant livraison","Pruebas antes de la entrega"),("Deployment and handover notes","Mise en ligne et notes de passation","Publicación y notas de entrega")]
extra = [("Copywriting and translation","Rédaction et traduction","Redacción y traducción"),("Logo and brand identity","Logo et identité visuelle","Logotipo e identidad"),("Extra integrations","Intégrations supplémentaires","Integraciones adicionales"),("Data migration","Migration de données","Migración de datos"),("Paid third-party services and licences","Services tiers payants et licences","Servicios de terceros y licencias")]
maint = [
 (("On request","À la demande","Bajo demanda"),("Individual fixes and changes, each estimated before work.","Corrections ponctuelles, chacune estimée avant intervention.","Correcciones puntuales, estimadas antes de cada trabajo.")),
 (("Scheduled care","Entretien planifié","Cuidado programado"),("Periodic updates and checks with an agreed time allowance.","Mises à jour et contrôles réguliers avec un temps convenu.","Actualizaciones y revisiones periódicas con tiempo acordado.")),
 (("Ongoing evolution","Évolution continue","Evolución continua"),("A planned budget for improvements, prioritised with you.","Un budget d'améliorations priorisées avec vous.","Un presupuesto para mejoras priorizadas con usted.")),
]
inner("pricing",("Indicative starting prices","Tarifs de départ indicatifs","Precios iniciales orientativos"),
 ("A realistic point of departure for your budget. Your quotation follows a review of your needs.","Un repère réaliste pour votre budget. Le devis suit l'étude de vos besoins.","Un punto de partida realista. El presupuesto llega tras estudiar sus necesidades."),
 f'''<section class="sec"><div class="wrap"><table class="table"><caption class="skip">Prices</caption><tbody>{trs}</tbody></table><div class="note">{el("p",DISCLAIMER)}{el("p",("No package includes unlimited development. Delivery dates are agreed after the scope is known.","Aucune offre n'inclut un développement illimité. Les délais sont convenus une fois le périmètre connu.","Ningún paquete incluye desarrollo ilimitado. Los plazos se acuerdan al conocer el alcance."))}</div></div></section>
<section class="sec sec-white"><div class="wrap grid two"><div>{el("h2",("What a project includes","Ce qu'un projet comprend","Qué incluye un proyecto"))}{el("p",("Your quotation lists the exact scope. A typical project covers:","Votre devis détaille le périmètre exact. Un projet type couvre :","Su presupuesto detalla el alcance exacto. Un proyecto habitual cubre:"))}{ticks(scope)}</div>
<div>{el("h2",("Additional services","Services complémentaires","Servicios adicionales"))}{el("p",("Quoted separately when you need them:","Chiffrés à part selon vos besoins :","Se presupuestan aparte si los necesita:"))}{ticks(extra)}</div></div></section>
<section class="sec"><div class="wrap">{head_block(("Maintenance options","Options de maintenance","Opciones de mantenimiento"))}<div class="plans">{"".join(f'<div class="plan">{el("h3",a)}{el("p",b)}{el("a",QUOTE,"class=\"btn btn-line\" href=\"/contact?service=support\"")}</div>' for a,b in maint)}</div></div></section>
<section class="sec sec-mint"><div class="wrap">{head_block(("Custom and enterprise quotations","Devis sur mesure et grands comptes","Presupuestos a medida y empresariales"),("SaaS platforms, marketplaces, payment integrations and multi-system projects are quoted after a technical assessment.","Plateformes SaaS, marketplaces, paiements et projets multi-systèmes sont chiffrés après étude technique.","Plataformas SaaS, marketplaces, pagos y proyectos multisistema se presupuestan tras una evaluación técnica."))}{el("a",QUOTE,'class="btn btn-primary" href="/contact"')}</div></section>''',
 ("Starting estimates for landing pages, websites, e-commerce, web applications and AI automation.","Estimations de départ : pages, sites, e-commerce, applications web et automatisation IA.","Estimaciones iniciales: páginas, sitios, tiendas, aplicaciones web y automatización con IA."))

# ================= FAQ =================
chips = '<ul class="chips">' + "".join("<li>" + el("a", n, f'href="#{s}"') + "</li>" for s,n,_ in F) + "</ul>"
groups = "".join(f'<div class="faq-group" id="{s}">{el("h2",n)}{"".join(qa(f"{s}{i}",q,a) for i,(q,a) in enumerate(items))}</div>' for s,n,items in F)
inner("faq",("Answers before you ask","Les réponses à vos questions","Respuestas a sus preguntas"),
 ("Costs, timelines, ownership, hosting and working with us from abroad.","Coûts, délais, propriété, hébergement et collaboration à distance.","Costes, plazos, propiedad, alojamiento y colaboración a distancia."),
 f'<section class="sec"><div class="wrap">{chips}<div class="prose">{groups}</div></div></section>',
 ("Frequently asked questions about services, pricing, timelines, payments, ownership and maintenance.","Questions fréquentes sur les services, tarifs, délais, paiements, propriété et maintenance.","Preguntas frecuentes sobre servicios, precios, plazos, pagos, propiedad y mantenimiento."),
 ld=[{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q[0],"acceptedAnswer":{"@type":"Answer","text":a[0]}} for _,_,items in F for q,a in items]}])

# ================= CONTACT =================
OPT = ("Please choose","Choisissez","Seleccione")
def field(i, label, control, full=False, hint=None):
    h = el("p", hint, f'class="hint" id="{i}-hint"') if hint else ""
    return f'<div class="field{" full" if full else ""}">{el("label",label,f"for=\"{i}\"")}{control}{h}<p class="err" id="{i}-err"></p></div>'
def inp(i, name, type_="text", req=True, ac=""):
    return f'<input id="{i}" name="{name}" type="{type_}" maxlength="120"{" required" if req else ""}{f" autocomplete=\"{ac}\"" if ac else ""} aria-describedby="{i}-err">'
def select(i, name, options, req=True):
    o = el("option", OPT, 'value=""') + "".join(el("option", t, f'value="{v}"') for v,t in options)
    return f'<select id="{i}" name="{name}"{" required" if req else ""} aria-describedby="{i}-err">{o}</select>'
services_opt = [(s["slug"], s["name"]) for s in S] + [("other",("Something else","Autre","Otro"))]
budget_opt = [("under $300",("Under $300","Moins de 300 $","Menos de $300")),("$300-$1,000",("$300 to $1,000","300 à 1 000 $","$300 a $1.000")),("$1,000-$3,000",("$1,000 to $3,000","1 000 à 3 000 $","$1.000 a $3.000")),("over $3,000",("Over $3,000","Plus de 3 000 $","Más de $3.000")),("not sure",("Not sure yet","Pas encore défini","Aún no lo sé"))]
time_opt = [("as soon as possible",("As soon as possible","Dès que possible","Lo antes posible")),("1-3 months",("Within 1 to 3 months","Sous 1 à 3 mois","En 1 a 3 meses")),("3-6 months",("Within 3 to 6 months","Sous 3 à 6 mois","En 3 a 6 meses")),("flexible",("Flexible","Flexible","Flexible"))]
form = f'''<form id="quote" novalidate>
{field("f-name",("Your name","Votre nom","Su nombre"),inp("f-name","name",ac="name"))}
{field("f-email",("Email","E-mail","Correo electrónico"),inp("f-email","email","email",ac="email"))}
{field("f-country",("Country","Pays","País"),inp("f-country","country",ac="country-name"))}
{field("f-pref",("Preferred contact method","Contact préféré","Medio de contacto preferido"),'<select id="f-pref" name="method_pref" aria-describedby="f-pref-err"><option value="email">Email</option><option value="whatsapp">WhatsApp</option></select>')}
{field("f-phone",("WhatsApp number","Numéro WhatsApp","Número de WhatsApp"),inp("f-phone","phone","tel",False,"tel"),True,("Required only if you prefer WhatsApp. Include the country code.","Requis seulement si vous préférez WhatsApp. Indiquez l'indicatif.","Obligatorio solo si prefiere WhatsApp. Incluya el prefijo."))}
{field("f-service",("Service","Service","Servicio"),select("f-service","service",services_opt),True)}
{field("f-budget",("Estimated budget (USD)","Budget estimé (USD)","Presupuesto estimado (USD)"),select("f-budget","budget",budget_opt))}
{field("f-timeline",("Expected timeline","Calendrier souhaité","Plazo previsto"),select("f-timeline","timeline",time_opt))}
{field("f-desc",("Project description","Description du projet","Descripción del proyecto"),'<textarea id="f-desc" name="description" required maxlength="3000" aria-describedby="f-desc-hint f-desc-err"></textarea>',True,("What do you want to achieve, and for whom? Do not include passwords or card data.","Quel objectif, pour qui ? N'indiquez ni mot de passe ni carte bancaire.","¿Qué quiere lograr y para quién? No incluya contraseñas ni datos de tarjeta."))}
<div class="field full"><div class="consent"><input id="f-consent" name="consent" type="checkbox" required value="yes" aria-describedby="f-consent-err"><label for="f-consent">{T(("I agree that my details are used to answer this request, as described in the","J'accepte que mes données servent à répondre à ma demande, selon la","Acepto que mis datos se usen para responder a esta solicitud, según la"))} <a href="/privacy">{T(LABEL["privacy"])}</a>.</label></div><p class="err" id="f-consent-err"></p></div>
<div class="hp" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div>
<div class="full">{el("button",("Send project request","Envoyer ma demande","Enviar solicitud"),'type="submit" class="btn btn-primary"')}</div>
<div class="full form-status" id="form-status" role="status" tabindex="-1"></div>
</form><noscript><p>The form needs JavaScript. Please enable it to send your request.</p></noscript>'''
inner("contact",("Request a quote","Demander un devis","Solicite un presupuesto"),
 ("Describe your project. The more precise your goal, the more useful our first reply.","Décrivez votre projet. Plus l'objectif est précis, plus notre première réponse sera utile.","Describa su proyecto. Cuanto más preciso el objetivo, más útil será la respuesta."),
 f'''<section class="sec"><div class="wrap grid contact"><div>{el("h2",("Project inquiry","Votre demande","Su solicitud"))}{form}</div>
<aside class="aside">{el("h2",("Other ways to reach us","Autres moyens de contact","Otras formas de contacto"))}
<a class="btn btn-primary" hidden data-whatsapp rel="noopener" target="_blank">WhatsApp</a><a class="btn btn-line" hidden data-email="label">Email</a>
{el("h3",("What happens next","La suite","Qué ocurre después"))}{ticks([("We review your description","Nous étudions votre description","Revisamos su descripción"),("We reply with questions or a next step","Nous répondons avec des questions ou une étape","Respondemos con preguntas o un siguiente paso"),("You receive a written proposal before any work","Vous recevez une proposition écrite avant tout travail","Recibe una propuesta escrita antes de empezar")])}</aside></div></section>''',
 ("Send Studio INDPNS your project: service, budget, timeline and preferred contact method.","Envoyez votre projet à Studio INDPNS : service, budget, calendrier et contact.","Envíe su proyecto a Studio INDPNS: servicio, presupuesto, plazo y contacto."), scripts=("forms",), cta=False)

# ================= RESOURCES =================
READ = ("Read the article","Lire l'article","Leer el artículo")
items = "".join(f'<li>{el("p",topic,"class=\"cat\"")}<h2><a href="/resources/{slug}" data-i18n="{key(title)}">{e(title[0])}</a></h2>{el("p",summ)}</li>' for slug,topic,title,summ,_ in A)
inner("resources",("Guides for better technology decisions","Des guides pour mieux décider","Guías para decidir mejor"),
 ("Short, practical articles on software, digitalization, AI and SaaS.","Des articles courts et concrets sur le logiciel, le numérique, l'IA et le SaaS.","Artículos breves y prácticos sobre software, digitalización, IA y SaaS."),
 f'<section class="sec"><div class="wrap"><ul class="articles">{items}</ul></div></section>',
 ("Technology insights and guides on software development, business digitalization, AI and SaaS.","Analyses et guides sur le développement, la digitalisation, l'IA et le SaaS.","Análisis y guías sobre desarrollo, digitalización, IA y SaaS."))
for slug, topic, title, summ, secs in A:
    content = "".join(el("h2",h) + el("p",p) for h,p in secs)
    write("resources/"+slug, title, summ,
      page_hero(title, summ, [(LABEL["resources"],"/resources"),(topic,None)]) +
      f'<article class="sec"><div class="wrap"><div class="prose">{content}<p>{el("a",("All resources","Toutes les ressources","Todos los recursos"),"href=\"/resources\"")}</p></div></div></article>' + final_cta(),
      cur="resources", ld=[{"@context":"https://schema.org","@type":"Article","headline":title[0],"description":summ[0],"author":{"@type":"Organization","name":"Studio INDPNS"},"mainEntityOfPage":f"{BASE}/resources/{slug}"}])

exec((ROOT / "legal_pages.py").read_text(encoding="utf-8"))
