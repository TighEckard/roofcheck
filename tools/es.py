"""Spanish-language section (/es/) of bedrockroof.com.

Called from build.py as es.pages(build_module). Returns (path, html, priority) tuples. The Spanish quote form posts to the
same lead destinations as the English form (site.js reads <html lang="es"> for Spanish messages and tags the lead
"prefers Spanish"). ALT maps every Spanish page to its English equivalent for hreflang tags on both sides."""
import html, json
from es_guides import ES_GUIDES
from es_cities import ES_LOCAL, ES_LICENSE, ES_STATE, ES_NAME
import es_tools

ALT = {}      # Spanish path -> English path
ALT_EN = {}   # English path -> Spanish path

NAV = [("/es/como-funciona/", "Cómo funciona"), ("/es/guias/", "Guías"), ("/es/techos-comerciales/", "Comercial"), ("/es/techos/", "Buscar techero")]

CLIM = {
 "hurricane": dict(label="costa de huracanes y vientos fuertes",
  risks=["Vientos de huracán y tormentas tropicales que levantan y arrancan tejas", "Lluvia impulsada por el viento que se mete por debajo de los tapajuntas", "Calor y humedad que envejecen más rápido las tejas y la membrana"],
  mats="Muchos dueños de casa aquí eligen tejas arquitectónicas con alta resistencia al viento, teja de concreto o de barro, o metal de costura alzada (standing seam). Pregunte a los techeros por la clasificación de viento, una segunda barrera contra el agua y cómo se sujeta la base del techo.",
  tip="Después de una tormenta con nombre, reporte los daños a su seguro pronto y tenga cuidado con las cuadrillas de fuera que tocan puertas. Algunas aseguradoras preguntan la edad del techo antes de renovar la póliza, así que guarde los papeles de la instalación.",
  when="La mejor época suele ser el invierno y la primavera, antes de la temporada de huracanes (del 1 de junio al 30 de noviembre). Llueve menos y los techeros tienen más disponibilidad que justo después de una tormenta.",
  ins="Muchas pólizas en zonas de huracanes tienen un deducible de huracán que es un porcentaje del valor asegurado de la casa (por ejemplo, del 2% al 5%), en lugar de una cantidad fija. El seguro suele cubrir los daños por viento de una tormenta, pero no el desgaste por los años."),
 "hail": dict(label="zona de granizo y tormentas fuertes",
  risks=["Granizo que golpea y agrieta las tejas, a veces sin una gotera visible", "Tormentas de primavera y verano con vientos fuertes en línea recta", "Grandes cambios de temperatura que fatigan los materiales del techo"],
  mats="Las tejas resistentes a impactos (Clase 4) y los techos de metal son populares aquí. Algunas aseguradoras dan descuentos en la prima por techos resistentes a impactos, así que pregúntele a su agente.",
  tip="El daño por granizo no siempre se ve desde el suelo. Si una tormenta pasó por su vecindario, una inspección con fotos le muestra qué hay antes de llamar al seguro.",
  when="La temporada de granizo va más o menos de marzo a junio, así que muchos dueños de casa esperan a que pase para cambiar el techo. El otoño suele ser una buena época, con clima estable y menos prisa.",
  ins="La mayoría de las pólizas cubren el granizo, menos el deducible. En zonas con mucho granizo, algunas pólizas tienen un deducible especial de viento y granizo que es un porcentaje del valor de la casa. Reporte el daño pronto, porque las pólizas tienen plazos."),
 "desert": dict(label="calor y sol del desierto",
  risks=["Rayos UV y calor intensos que resecan y agrietan las tejas y la membrana", "Tormentas de monzón con viento repentino y lluvias fuertes", "Techos planos y de poca pendiente que necesitan recubrimiento periódico"],
  mats="Son comunes la teja de concreto y de barro, los recubrimientos reflectantes (cool roof), los techos de espuma en las partes planas y las tejas de colores claros. En los techos de teja, la membrana de abajo suele desgastarse antes que las tejas.",
  tip="Pregunte si un techo de teja necesita cambiarse completo o solo cambiar la membrana y volver a colocar las tejas buenas (lift and relay), que suele costar menos.",
  when="El otoño, el invierno y la primavera son las mejores épocas. En pleno verano el calor extremo hace el trabajo más lento y muchas cuadrillas solo trabajan temprano en la mañana.",
  ins="El seguro suele cubrir los daños repentinos del viento y la lluvia de un monzón, pero no el desgaste del sol y el calor con los años. Tome fotos después de cada tormenta fuerte."),
 "wildfire": dict(label="Oeste seco con riesgo de incendios",
  risks=["Brasas de incendios forestales que pueden prender techos y canaletas", "Temporadas secas largas seguidas de lluvias fuertes en invierno", "Sol y calor que envejecen los materiales del techo"],
  mats="Los techos con clasificación contra fuego Clase A, como la teja, el metal o las tejas asfálticas certificadas, son comunes, y en algunas zonas son obligatorios. Las ventilaciones resistentes a brasas y las canaletas limpias también ayudan.",
  tip="Pregunte a los techeros por los requisitos locales de resistencia al fuego y si su zona exige permiso para cambiar el techo (casi todas lo exigen).",
  when="De finales de la primavera al otoño, en la temporada seca, para terminar antes de las lluvias del invierno.",
  ins="El seguro de casa normalmente cubre los daños por incendio. En zonas de alto riesgo algunas aseguradoras han dejado de renovar pólizas; si le cancelaron la suya, el California FAIR Plan es la opción de último recurso en California. Un techo resistente al fuego puede ayudar."),
 "snow": dict(label="nieve y ciclos de congelamiento",
  risks=["Presas de hielo que empujan el agua por debajo de las tejas en los aleros", "Mucho peso de nieve en techos viejos o de poca pendiente", "Ciclos de congelamiento y deshielo que agrietan tapajuntas y selladores"],
  mats="Lo normal son las tejas asfálticas con una barrera contra hielo y agua en los aleros, y los techos de metal botan bien la nieve. El aislamiento y la ventilación del ático importan tanto como las tejas.",
  tip="Muchos techeros se llenan de trabajo a finales del verano y en el otoño, así que pida cotizaciones con tiempo si quiere terminar antes del invierno.",
  when="De finales de la primavera a principios del otoño. Reserve con tiempo, porque los techeros se llenan antes del invierno.",
  ins="Muchas pólizas cubren daños repentinos por el peso de la nieve o el hielo, y a veces el daño de agua de una presa de hielo, pero no el desgaste. Revise su póliza."),
 "rain": dict(label="Noroeste lluvioso",
  risks=["Temporadas lluviosas largas que encuentran cualquier punto débil en los tapajuntas", "Musgo y algas que levantan las tejas y retienen humedad", "Tormentas de viento que tiran ramas sobre los techos"],
  mats="Son comunes las tejas asfálticas arquitectónicas y el metal. Las tejas resistentes al musgo, la buena ventilación y los tapajuntas bien sellados importan mucho aquí.",
  tip="Los meses secos del verano son los de más trabajo para los techeros, así que pida la inspección con tiempo.",
  when="Los meses secos del verano son los mejores, pero también los de más demanda.",
  ins="El seguro suele cubrir los daños repentinos de una tormenta o un árbol caído, pero no el musgo ni el desgaste."),
 "humid": dict(label="Sureste caluroso y húmedo",
  risks=["Tormentas eléctricas de verano y algún sistema tropical", "Humedad que alimenta las algas y la humedad en el ático", "Calor que acorta la vida de las tejas"],
  mats="Las tejas arquitectónicas resistentes a algas son la opción más común, y los techos de metal son cada vez más populares. Una buena ventilación del ático ayuda a que las tejas duren más con el calor.",
  tip="Las manchas negras casi siempre son algas, no daño, pero las tejas curvadas, faltantes o que sueltan gránulos merecen una inspección.",
  when="La primavera y el otoño suelen ser las mejores épocas, con menos tormentas y menos calor.",
  ins="El seguro suele cubrir los daños repentinos de una tormenta, pero no el desgaste ni las algas."),
}

def hail_es(x):
    for lim, name in [(4.0, "tamaño de una toronja"), (2.75, "tamaño de una pelota de béisbol"), (2.5, "tamaño de una pelota de tenis"), (2.0, "tamaño de un huevo"),
                      (1.75, "tamaño de una pelota de golf"), (1.5, "tamaño de una pelota de ping-pong"), (1.0, "tamaño de una moneda de 25 centavos")]:
        if x >= lim: return name
    return "más chico que una moneda de 25 centavos"

FORM = """<form class="qform qsteps" novalidate data-form data-clarity-mask="true">
<h2>{h}</h2><p class="lead">Gratis y sin compromiso. Toma unos 30 segundos.</p>
<input type="hidden" name="lang" value="es">
<div class="s1">
<fieldset class="need"><legend>¿Qué necesita?</legend>
<label><input type="radio" name="need" value="replacement" checked><span>Techo nuevo</span></label>
<label><input type="radio" name="need" value="repair"><span>Reparación o gotera</span></label>
<label><input type="radio" name="need" value="storm"><span>Daño por tormenta</span></label>
<label><input type="radio" name="need" value="inspection"><span>Inspección</span></label></fieldset>
<label for="{p}a">Código postal (ZIP) de la propiedad</label><input id="{p}a" name="a" required inputmode="numeric" maxlength="5" autocomplete="postal-code" placeholder="12345">
<p class="err e1" role="alert" hidden></p>
<button class="btn full nx" type="button" data-next>Siguiente: mi cotización gratis &rarr;</button>
</div>
<div class="s2">
<p class="back"><button type="button" class="lnk" data-back>&larr; Atrás</button> <span data-sum></span></p>
<p class="est" data-est hidden></p>
<fieldset class="need prop"><legend>Tipo de propiedad</legend>
<label><input type="radio" name="prop" value="home" checked><span>Casa</span></label>
<label><input type="radio" name="prop" value="commercial"><span>Comercial</span></label>
<label><input type="radio" name="prop" value="multifamily"><span>Apartamentos / HOA</span></label></fieldset>
<label for="{p}n">Nombre completo</label><input id="{p}n" name="n" required maxlength="40" autocomplete="name" placeholder="María García">
{contact}
<label for="{p}m">¿Algo que deba saber el techero? <span class="opt">(opcional)</span></label><input id="{p}m" name="m" maxlength="45" autocomplete="off" placeholder="ej. gotera en la cocina, techo de 20 años">
<p class="err" role="alert" hidden></p>
<button class="btn full" type="submit">Quiero mi cotización gratis</button>
<p class="fine">Al tocar &ldquo;Quiero mi cotización gratis&rdquo; usted acepta que Bedrock Roof comparta su solicitud con un contratista de techos independiente que atiende su código postal, y que Bedrock Roof y ese contratista {consent} El consentimiento no es condición para ninguna compra. Pueden aplicarse tarifas de mensajes y datos. Responda STOP para no recibir más mensajes. Vea nuestra <a href="/privacy/" hreflang="en">política de privacidad</a> (en inglés).</p>
</div>
<ul class="trust"><li>100% gratis</li><li>Sin compromiso</li><li>Un solo techero local, no una lluvia de llamadas</li></ul>
</form>
<div class="okbox" hidden><h2>Gracias, recibimos su solicitud.</h2><p>Un techero local debería comunicarse pronto por llamada, mensaje de texto o correo. Le avisamos que usted prefiere hablar en español. Si no encontramos un techero en su zona, se lo diremos.</p><p><a href="/es/como-elegir-un-techero/">Mientras tanto: 7 preguntas para cualquier techero &rarr;</a></p></div>"""

# Phone or email (growth experiment 2026-12-24); see CONTACT_SWAPS in build.py.
CONTACT = ('<label for="{p}p">Teléfono celular <span class="opt">(o solo escriba su correo abajo)</span></label><input id="{p}p" name="p" type="tel" inputmode="tel" maxlength="20" autocomplete="tel" placeholder="(555) 555-5555">\n'
           '<label for="{p}e">Correo electrónico <span class="opt">(opcional si dio su teléfono)</span></label><input id="{p}e" name="e" type="email" inputmode="email" maxlength="80" autocomplete="email" placeholder="usted@ejemplo.com">')
CONSENT = 'se comuniquen con usted sobre su techo por correo electrónico o, si da un número de teléfono, por llamada o mensaje de texto a ese número, incluso por medios automatizados.'
CONTACT_SWAPS = [(CONTACT, '<label for="{p}p">Teléfono celular <span class="opt">(el techero le llama o le escribe para hacer una cita)</span></label><input id="{p}p" name="p" required type="tel" inputmode="tel" maxlength="20" autocomplete="tel" placeholder="(555) 555-5555">'),
    (CONSENT, 'le llamen o le envíen mensajes de texto al número que escribió sobre su techo, incluso por medios automatizados.'),
    ('comunicarse pronto por llamada, mensaje de texto o correo.', 'comunicarse pronto, normalmente por llamada o mensaje de texto.')]
FORM = FORM.replace("{contact}", CONTACT).replace("{consent}", CONSENT)

def form(h="Pida su cotización gratis de techo", p="e", prop="home"):
    f = FORM.format(h=h, p=p)
    if prop != "home":
        f = f.replace('value="home" checked', 'value="home"').replace(f'value="{prop}"', f'value="{prop}" checked')
    return '<div class="card" id="quote">' + f + '</div>'

def cta(t="¿Listo para su cotización?", s="Cuéntenos sobre su techo y un techero local se comunicará con usted. Gratis y sin compromiso."):
    return f'<section class="cta"><div class="wrap"><h2>{t}</h2><p>{s}</p><a class="btn lg" href="/es/cotizacion/">Cotización gratis</a></div></section>'

def faq_block(items, h="Preguntas frecuentes"):
    out = "".join(f'<details><summary>{q}</summary><div>{a}</div></details>' for q, a in items)
    return f'<section class="faq wrap narrow"><h2>{h}</h2>{out}</section>'


def build(b):
    """b is the build module. Returns list of (path, html, priority)."""
    SITE, BRAND, EMAIL, P, LOGO = b.SITE, b.BRAND, b.EMAIL, b.P, b.LOGO
    pic, img = b.pic, b.img
    out = []

    def page(path, title, desc, body, schema=None, crumbs=None, og_img=P["hero"], en=None):
        url = SITE + path
        if en: ALT[path] = en; ALT_EN[en] = path
        graph = [b.ORG, {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": BRAND, "publisher": {"@id": SITE + "/#org"}},
                 {"@type": "WebPage", "@id": url, "url": url, "name": title, "description": desc, "inLanguage": "es-US", "isPartOf": {"@id": SITE + "/#site"}}]
        if crumbs:
            graph.append({"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate([("Inicio", "/es/")] + crumbs)]})
        graph += schema or []
        nav = "".join(f'<a href="{u}"{" aria-current=page" if u == path else ""}>{n}</a>' for u, n in NAV)
        robots = '<meta name="robots" content="noindex,nofollow">' if b.PREVIEW else '<meta name="robots" content="index,follow,max-image-preview:large">'
        alt = (f'<link rel="alternate" hreflang="es" href="{url}"><link rel="alternate" hreflang="en" href="{SITE}{en}">'
               f'<link rel="alternate" hreflang="x-default" href="{SITE}{en}">') if en else ""
        lang = f'<a class="lang" href="{en}" hreflang="en" lang="en">English</a>' if en else ""
        tel = f'<a class="tel" href="tel:{b.PHONE}">Llame al {b.fmt_phone(b.PHONE)}</a>' if b.PHONE else ""
        return f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(b.short_title(title))}</title>
<meta name="description" content="{html.escape(desc)}">
{robots}
<link rel="canonical" href="{url}">{alt}
<meta property="og:type" content="website"><meta property="og:site_name" content="{BRAND}"><meta property="og:locale" content="es_US">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{img(og_img, 1200, 630)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://images.unsplash.com">
<link rel="stylesheet" href="/assets/site.css?v={b.CSS_V}"><script>document.documentElement.className+=" js"</script>{b.GA_TAG}
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": graph}, separators=(",", ":"), ensure_ascii=False)}</script>
</head><body>
<header class="top"><div class="wrap bar"><a class="logo" href="/es/">{LOGO}<span>Bedrock<b>Roof</b></span></a>
<nav class="nav" aria-label="Principal">{nav}</nav>{lang}{tel}<a class="btn sm" href="/es/cotizacion/">Cotizar gratis</a></div></header>
<main>{body}</main>
<footer class="foot"><div class="wrap fgrid">
<div><a class="logo" href="/es/">{LOGO}<span>Bedrock<b>Roof</b></span></a>
<p>Un servicio gratuito de referencias que conecta a dueños de casa en todo Estados Unidos con contratistas de techos locales e independientes.</p>
<p class="disc"><b>Bedrock Roof no es un contratista de techos</b> y no realiza, garantiza ni respalda ningún trabajo de techos. Los contratistas son negocios independientes y pueden pagarnos por las referencias. Verifique siempre la licencia, el seguro y las referencias de un contratista antes de firmar.</p></div>
<div><h2 class="fh">Dueños de casa</h2><a href="/es/cotizacion/">Cotización gratis</a><a href="/es/inspeccion-de-techo-gratis/">Inspección de techo gratis</a><a href="/es/como-funciona/">Cómo funciona</a><a href="/es/techos/">Techeros por ciudad</a><a href="/es/techos-comerciales/">Techos comerciales</a></div>
<div><h2 class="fh">Guías</h2><a href="/es/calculadora-costo-de-techo/">Calculadora de costo</a><a href="/es/revisar-cotizacion-de-techo/">¿Es justa su cotización?</a><a href="/es/carta-de-reclamo-al-seguro-techo/">Carta de reclamo al seguro</a><a href="/es/costo-de-techo-nuevo/">Costo de un techo nuevo</a><a href="/es/costo-de-reparacion-de-techo/">Costo de reparación</a><a href="/es/reclamo-al-seguro-por-el-techo/">Reclamo al seguro</a><a href="/es/danos-de-tormenta-en-el-techo/">Daños de tormenta</a><a href="/es/danos-por-granizo-en-el-techo/">Daños por granizo</a><a href="/es/goteras-en-el-techo/">Goteras</a><a href="/es/fraudes-de-techos/">Fraudes de techos</a><a href="/es/guias/">Todas las guías</a></div>
<div><h2 class="fh">Empresa</h2><a href="/about/" hreflang="en">Sobre nosotros (inglés)</a><a href="/privacy/" hreflang="en">Privacidad (inglés)</a><a href="/terms/" hreflang="en">Términos (inglés)</a><a href="/" hreflang="en" lang="en">English site</a><a href="mailto:{EMAIL}">{EMAIL}</a></div>
</div><div class="wrap legal">&copy; 2026 {BRAND}. Fotos de <a href="https://unsplash.com" rel="nofollow">Unsplash</a>, solo como ilustración.</div></footer>
<a class="mbar" href="/es/cotizacion/" data-mbar>Cotización gratis de techo</a>
<script src="/assets/site.js?v={b.JS_V}" defer></script>
</body></html>
"""

    SVC = dict(b.SVC, name="Referencias gratuitas de techeros", description="Conectamos a dueños de casa y de edificios con techeros locales independientes para inspecciones y cotizaciones gratis.")

    # ---------------------------------------------------------------- cities
    recs = {(r["n"], r["st"]): r for r in b.RECS}
    cities = [(k, recs[k]) for k in ES_LOCAL if k in recs]
    def cpath(c, st): return f"/es/techos/{b.slug(c)}-{st.lower()}/"
    def nm(c): return ES_NAME.get(c, c)
    city_keys = {k for k, _ in cities}

    def hail_html(c, st):
        if not b.HAIL: return ""
        d = b.HAIL["cities"].get(b._hk(c, st))
        if not d or not d["h1"]: return ""
        yrs = f'{b.HAIL["first"]} a {b.HAIL["last"]}'; rad = b.HAIL["radius_mi"]; n = nm(c)
        txt = (f"Entre {yrs}, el Centro de Predicción de Tormentas de NOAA registró <b>{d['h1']} reportes de granizo de una pulgada o más</b> a menos de {rad} millas de {n}"
               + (f", incluidos <b>{d['h2']} de 2 pulgadas o más</b>" if d["h2"] else "")
               + f". El más grande fue de {d['hmax']:.2f} pulgadas ({hail_es(d['hmax'])}). Hubo granizo fuerte en {d['yrs']} de esos {b.HAIL['last'] - b.HAIL['first'] + 1} años.")
        if d["w"]: txt += f" La misma base de datos tiene {d['w']} reportes de vientos dañinos (58 mph o más) en la zona."
        return (f'<h2>Historial de granizo y viento cerca de {n}</h2><p>{txt} El granizo de una pulgada o más puede golpear y agrietar las tejas asfálticas sin daño visible desde el suelo, así que vale la pena una inspección después de una granizada. Vea <a href="/es/danos-por-granizo-en-el-techo/">cómo detectar daños por granizo</a>.</p>'
                f'<p class="small">Fuente: <a href="{b.HAIL_SRC}" rel="nofollow noopener">base de datos de NOAA Storm Prediction Center</a>. Son reportes enviados al Servicio Meteorológico Nacional.</p>')

    def city_page(k, r):
        c, st = k; n = nm(c); clim = r["clim"]; cl = CLIM[clim]; sname = ES_STATE[st]
        path = cpath(c, st); en = b.city_path(c, st)
        cty = r.get("county") if r.get("county_ok", True) else None
        risks = "".join(f"<li>{x}.</li>" for x in cl["risks"])
        rp = "; ".join(x[0].lower() + x[1:] for x in cl["risks"][:2])
        rows = [("Estado", sname)] + ([("Condado", cty)] if cty else []) + ([("Población", f"Unos {r['pop']:,}")] if r.get("pop") else []) + [("Clima para los techos", cl["label"][0].upper() + cl["label"][1:])]
        table = '<table class="snap"><tbody>' + "".join(f"<tr><th>{a}</th><td>{v}</td></tr>" for a, v in rows) + "</tbody></table>"
        lic = ES_LICENSE[st]
        near = [x for x in r["nearby"] if (x[0], x[1]) in city_keys][:6]
        same = [kk for kk, _ in cities if kk[1] == st and kk != k and kk not in {(x[0], x[1]) for x in near}][:10]
        near_html = "".join(f'<a href="{cpath(x[0], x[1])}">{nm(x[0])}</a> <span class="mi">({x[2]} mi)</span>' for x in near)
        same_html = "".join(f'<a href="{cpath(a, s)}">{nm(a)}</a>' for a, s in same)
        guides = [("/es/danos-por-granizo-en-el-techo/", "Daños por granizo") if clim == "hail" else ("/es/huracanes-y-su-techo/", "Huracanes y su techo") if clim == "hurricane" else ("/es/senales-de-que-necesita-techo-nuevo/", "Señales de que necesita techo nuevo"),
                  ("/es/costo-de-techo-nuevo/", "Costo de un techo nuevo"), ("/es/reclamo-al-seguro-por-el-techo/", "Reclamo al seguro"), ("/es/como-elegir-un-techero/", "Cómo elegir un techero"), ("/es/fraudes-de-techos/", "Fraudes de techos")]
        fq = [
         (f"¿Cuánto cuesta un techo nuevo en {n}?", f"A nivel nacional, datos de Angi publicados por NerdWallet ponen el promedio cerca de $9,500, y la mayoría de los trabajos cuestan entre $5,800 y $46,000. En {n} el precio depende del tamaño, la inclinación, el material y la mano de obra local, así que pida una cotización por escrito."),
         (f"¿Cuánto cuesta reparar un techo en {n}?", f"La mayoría de las reparaciones de techo en EE. UU. cuestan entre $393 y $1,934, unos $1,155 en promedio (encuesta de Angi). Un techero que atiende {n} puede darle un precio por escrito después de una inspección gratis."),
         (f"¿El seguro paga los daños del techo en {n}?", cl["ins"] + " La decisión siempre es de su aseguradora."),
         (f"¿Hay techeros que hablen español en {n}?", f"Muchos techeros y cuadrillas que trabajan en {n} hablan español. Cuando usted llena este formulario en español, le avisamos al techero que prefiere hablar en español. No podemos garantizarlo en todos los casos, pero hacemos lo posible."),
         (f"¿Cómo verifico la licencia de un techero en {sname}?", lic),
         (f"¿Necesito permiso para cambiar el techo en {n}?", f"Depende de la casa. En Nueva Jersey, cambiar la cubierta del techo de una casa independiente de una o dos familias no necesita permiso de construcción, según el código estatal (N.J.A.C. 5:23-2.7). Cambiar la madera del techo, o trabajar en casas adosadas, edificios de apartamentos o comercios, no entra en esa regla. Confirme con el departamento de construcción de {n} antes de empezar." if st == "NJ" else f"Casi siempre, sí. Su techero debe sacarlo en el departamento de construcción de {n}{f' o del condado de {cty}' if cty else ''} y mostrárselo antes de empezar."),
         (f"¿Atienden techos comerciales en {n}?", f"Sí. Conectamos a dueños y administradores de negocios, bodegas, apartamentos y HOA en {n} con techeros comerciales para techos planos (TPO, EPDM, PVC, betún modificado), metal y recubrimientos."),
        ]
        body = f"""<section class="phero city">{pic(P[b.CLIMATES[clim]['photo']], f'Casa en el área de {n}', 1600, 0.45, 'bg', lazy=False, sizes='100vw')}<div class="wrap hgrid"><div class="hcopy">
<p class="kick light"><a href="/es/techos/">Techeros por ciudad</a> &rsaquo; {sname} &rsaquo; {n}</p><h1>Techeros en {n}, {st}: cotización gratis de techo</h1>
<p class="sub">Pida una inspección y una cotización por escrito gratis a un contratista de techos independiente que atiende {n}, para casas y edificios comerciales. Gratis y sin compromiso. Puede pedir que lo atiendan en español.</p>
<ul class="ticks"><li>Inspección y cotización por escrito gratis</li><li>Sin compromiso de contratar</li><li>Un solo techero local, no una lluvia de llamadas</li></ul></div>
{form(f'Cotización gratis de techo en {n}', 'c')}</div></section>
<div class="wrap narrow prose">
<div class="callout quick"><b>Respuesta rápida:</b> En {n} los principales riesgos para los techos son: {rp}. {lic.split('. ')[0].rstrip('.')}. Compare al menos dos cotizaciones por escrito antes de contratar.</div>
<h2>Techos en {n}: lo que debe saber</h2><p>{ES_LOCAL[k]}</p>
<h3>Datos de {n}</h3>{table}
<h2>Qué desgasta los techos en {n}</h2><ul>{risks}</ul>
{hail_html(c, st)}
<h2>Cuánto cuesta un techo en {n}</h2><p>Un techo nuevo cuesta en promedio unos $9,500 en EE. UU., y la mayoría de los trabajos están entre $5,800 y $46,000; la mayoría de las reparaciones cuestan entre $393 y $1,934 (datos de Angi). En {n} el precio final depende del tamaño y la inclinación del techo, el material, si hay que cambiar madera dañada y la demanda después de una tormenta. Vea <a href="/es/costo-de-techo-nuevo/">cuánto cuesta un techo nuevo</a> y <a href="/es/costo-de-reparacion-de-techo/">cuánto cuesta reparar un techo</a>.</p>
<h2>Mejores materiales para techos en {n}</h2><p>{cl['mats']}</p>
<h2>Mejor época para cambiar el techo en {n}</h2><p>{cl['when']}</p>
<div class="callout"><b>Consejo local:</b> {cl['tip']}</div>
<h2>Seguro y daños de tormenta en {n}</h2><p>{cl['ins']} Un techero puede documentar los daños con fotos y un estimado por escrito para su aseguradora, pero nadie puede garantizarle que el reclamo será aprobado. No ceda su reclamo ni pague un depósito grande a alguien que toca su puerta. Vea <a href="/es/reclamo-al-seguro-por-el-techo/">cómo hacer un reclamo al seguro</a>.</p>
<h2 id="licencia">Cómo verificar la licencia de un techero en {sname}</h2><p>{lic} Nuestra guía <a href="/es/como-elegir-un-techero/">cómo elegir un techero</a> tiene el resto de la lista.</p>
<h2>Techos comerciales en {n}</h2><p>¿Tiene o administra un negocio, una bodega, un edificio de apartamentos o una HOA en {n}? También lo conectamos con techeros comerciales independientes para techos planos y de poca pendiente (TPO, EPDM, PVC, betún modificado), techos de metal y recubrimientos, desde una reparación hasta un reemplazo completo. Elija "Comercial" o "Apartamentos / HOA" en el formulario o lea nuestra guía de <a href="/es/techos-comerciales/">techos comerciales</a>.</p>
<p class="small">Bedrock Roof es un servicio gratuito de referencias, no un contratista de techos. Los techeros pueden pagarnos por las referencias. <a href="/es/como-funciona/">Cómo funciona</a>. <a href="{en}" hreflang="en" lang="en">Read this page in English</a>.</p>
<h2>Guías útiles</h2><p class="links">{''.join(f'<a href="{u}">{t}</a>' for u, t in guides)}</p>
{f'<h2>Techeros en ciudades cercanas</h2><p class="links">{near_html}</p>' if near_html else ''}
{f'<h2>Más ciudades de {sname}</h2><p class="links">{same_html}</p>' if same_html else ''}
<p class="small">Fuentes: GeoNames (población), U.S. Census (condado), NOAA (granizo). Actualizado <time datetime="@@MOD@@">@@MOD@@</time>.</p></div>
{faq_block(fq, f'Preguntas sobre techos en {n}')}{cta(f'Pida su cotización gratis de techo en {n}')}"""
        city = {"@type": "City", "name": f"{c}, {b.STATES[st][0]}", "containedInPlace": {"@type": "State", "name": b.STATES[st][0]}}
        if r.get("lat"): city["geo"] = {"@type": "GeoCoordinates", "latitude": round(r["lat"], 4), "longitude": round(r["lon"], 4)}
        sch = [dict(SVC, name=f"Referencias gratuitas de techeros en {n}, {st}", areaServed=city, availableLanguage=["es", "en"]), b.faq_schema(fq)]
        title = f"Techeros en {n}, {st}: Cotización Gratis de Techo"
        desc = f"¿Techo nuevo o reparación en {n}, {st}? Inspección y cotización por escrito gratis de un techero local, sin compromiso. Atención en español."
        return path, page(path, title, desc, body, sch, [("Techeros por ciudad", "/es/techos/"), (n, path)], og_img=P[b.CLIMATES[clim]["photo"]], en=en)

    city_pages = [city_page(k, r) for k, r in cities]

    # ---------------------------------------------------------------- guides
    def guide_page(g):
        path, h1 = g["path"], g["h1"]
        com = g.get("com", False)
        sch = [{"@type": "Article", "headline": h1, "description": g["desc"], "inLanguage": "es-US", "datePublished": "@@PUB@@", "dateModified": "@@MOD@@",
                "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"}, "mainEntityOfPage": SITE + path, "image": img(P[g["photo"]], 1200, 630)},
               b.faq_schema(g["faq"])]
        others = "".join(f'<a href="{x["path"]}">{x["h1"]}</a>' for x in ES_GUIDES if x["path"] != path)
        bar = ('<div class="ctabar"><p>' + ("¿Quiere un precio real para su edificio?" if com else "¿Quiere un precio real para su techo?") +
               ' Un techero local puede revisarlo y darle una cotización por escrito gratis.</p><a class="btn" href="#quote">Cotización gratis</a></div>')
        body = g["body"]
        if body.lstrip().startswith('<div class="callout'):
            i = body.index("</div>") + 6; body = body[:i] + bar + es_tools.promo(path) + body[i:]
        else:
            body = bar + es_tools.promo(path) + body
        bd = f"""<section class="phero"><div class="wrap narrow"><p class="kick">{"Techos comerciales" if com else "Guía para dueños de casa"}</p><h1>{h1}</h1><p class="sub">{g['intro']}</p><p class="meta">Actualizado <time datetime="@@MOD@@">@@MOD@@</time> &middot; Por el equipo de {BRAND} &middot; <a href="{g['en']}" hreflang="en" lang="en">English</a></p></div></section>
<div class="wrap narrow prose"><figure class="lead-img">{pic(P[g['photo']], h1, 1200, 0.5, lazy=False, sizes="(min-width:760px) 720px, 100vw")}</figure>{body}</div>
<div class="wrap narrow inform">{form("Hable con un techero comercial" if com else "Pida su cotización gratis a un techero local", "a", "commercial" if com else "home")}</div>
<div class="wrap narrow prose"><h2>Más guías en español</h2><p class="links">{others}</p></div>
{faq_block(g['faq'])}{cta()}"""
        return path, page(path, g["title"], g["desc"], bd, sch, [("Guías", "/es/guias/"), (h1, path)], og_img=P[g["photo"]], en=g["en"])

    guide_pages = [guide_page(g) for g in ES_GUIDES]

    # ---------------------------------------------------------------- hub pages
    top = ["Los Angeles", "Houston", "San Antonio", "Chicago", "Phoenix", "Dallas", "El Paso", "Miami", "San Diego", "Austin", "Fort Worth", "Albuquerque", "Tucson", "Las Vegas", "Denver", "Orlando", "Tampa", "McAllen"]
    chips = "".join(f'<a class="chip" href="{cpath(c, st)}">{nm(c)}, {st}</a>' for (c, st), _ in cities if c in top)
    HOME_FAQ = [
     ("¿Bedrock Roof es gratis?", "Sí. Usted nunca le paga nada a Bedrock Roof. Los contratistas de techos pueden pagarnos por las referencias, y así el servicio es gratis para usted."),
     ("¿Bedrock Roof es una compañía de techos?", "No. Somos un servicio de referencias. No instalamos ni reparamos techos. Lo conectamos con un contratista de techos local e independiente, y cualquier trabajo es entre usted y ese contratista."),
     ("¿El techero va a hablar español?", "Cuando usted llena el formulario en español, le avisamos al techero que prefiere hablar en español. Muchos techeros y cuadrillas en EE. UU. lo hablan, aunque no podemos garantizarlo en todos los casos."),
     ("¿Tengo que dar mi número de Seguro Social o información de pago?", "No. Solo pedimos su nombre, teléfono y código postal para que un techero se comunique con usted. Nunca le pediremos su número de Seguro Social ni datos de su tarjeta."),
     ("¿Atienden toda la ciudad o solo algunas zonas?", "Atendemos solicitudes en todo Estados Unidos. Si no encontramos un techero que atienda su código postal, se lo diremos."),
     ("¿También atienden edificios comerciales?", "Sí. Conectamos a dueños y administradores de negocios, bodegas, apartamentos, HOA e iglesias con techeros comerciales."),
    ]
    home = f"""<section class="hero">{pic(P['hero'], 'Casa con un techo nuevo de tejas asfálticas', 1600, 0.5625, 'bg', lazy=False, sizes='100vw')}
<div class="wrap hgrid"><div class="hcopy"><p class="kick light">Cotizaciones de techo gratis en todo EE. UU.</p>
<h1>¿Necesita un techo nuevo o una reparación? Cotización gratis de un techero local.</h1>
<p class="sub">Cuéntenos qué pasa con su techo. Lo conectamos con un contratista de techos independiente cerca de usted para una inspección gratis y una cotización por escrito, y le avisamos que prefiere hablar en español.</p>
<ul class="ticks"><li>Gratis para dueños de casa</li><li>Sin compromiso de contratar</li><li>Un solo techero local, no una lluvia de llamadas</li></ul></div>
{form()}</div></section>
<section class="band"><div class="wrap three">
<div><h3>Techo nuevo</h3><p>¿Tejas viejas, curvadas o faltantes? Pida una cotización por escrito para quitar el techo viejo y poner uno nuevo.</p></div>
<div><h3>Reparaciones y goteras</h3><p>¿Manchas de agua en el techo o una gotera en el ático? Que un techero lo revise antes de que se extienda.</p></div>
<div><h3>Daños por tormenta</h3><p>¿Granizo, viento o huracán? Un techero puede revisar y documentar los daños para su reclamo al seguro.</p></div></div>
<div class="wrap"><p class="center"><b>¿Tiene o administra un negocio, apartamentos o una HOA?</b> También lo conectamos con techeros comerciales. <a href="/es/techos-comerciales/">Techos comerciales &rarr;</a></p></div></section>
<section class="how wrap"><p class="kick">Cómo funciona</p><h2>Tres pasos sencillos</h2><div class="steps">
<div class="step"><b>1</b><h3>Cuéntenos sobre su techo</h3><p>Elija lo que necesita y escriba su nombre, teléfono y código postal.</p></div>
<div class="step"><b>2</b><h3>Un techero local lo contacta</h3><p>Un contratista independiente de su zona le llama o le escribe para hacer una cita de inspección gratis.</p></div>
<div class="step"><b>3</b><h3>Reciba una cotización por escrito</h3><p>Compárela, haga preguntas y decida con calma. Sin presión ni compromiso.</p></div>
</div><p class="center"><a href="/es/como-funciona/">Más sobre cómo funciona &rarr;</a></p></section>
<section class="wrap narrow"><p class="kick">Por qué usar Bedrock Roof</p><h2>Respuestas claras, sin rodeos</h2>
<div class="feat"><div><h3>Honestos sobre cómo trabajamos</h3><p>Somos un servicio de referencias, no un contratista, y lo decimos en cada página. Los techeros pueden pagarnos por las referencias. Usted nunca paga.</p></div>
<div><h3>No repartimos su número</h3><p>Buscamos compartir su solicitud con un solo techero que atiende su código postal, no con una docena.</p></div>
<div><h3>Sepa qué revisar</h3><p>Nuestras guías gratis en español le enseñan a verificar la licencia y el seguro, leer una cotización y reconocer señales de alerta.</p></div></div></section>
<section class="cities wrap"><p class="kick">Techeros cerca de usted</p><h2>Ciudades populares</h2><p class="chips">{chips}</p><p><a href="/es/techos/">Todas las ciudades &rarr;</a></p></section>
<section class="wrap narrow"><p class="kick">Herramientas gratis</p><h2>Calcule, compare y reclame</h2><div class="feat">
<div><h3><a href="/es/calculadora-costo-de-techo/">Calculadora de costo de techo</a></h3><p>Vea en 20 segundos cuánto podría costar un techo nuevo según el tamaño de su casa y el material.</p></div>
<div><h3><a href="/es/revisar-cotizacion-de-techo/">¿Es justa su cotización?</a></h3><p>Escriba el precio de su cotización y vea si es justa, alta o baja para su estado.</p></div>
<div><h3><a href="/es/carta-de-reclamo-al-seguro-techo/">Carta de reclamo al seguro</a></h3><p>Llene unos datos y reciba su carta de reclamo por daños en el techo, lista para enviar.</p></div></div></section>
<section class="guides wrap"><p class="kick">Guías gratis en español</p><h2>Infórmese antes de contratar</h2><div class="gcards">
<a class="gcard" href="/es/costo-de-techo-nuevo/">{pic(P['tearoff'], 'Quitando tejas viejas', 720, 0.6)}<h3>¿Cuánto cuesta un techo nuevo?</h3><p>Precios promedio en EE. UU. y cómo comparar cotizaciones.</p></a>
<a class="gcard" href="/es/reclamo-al-seguro-por-el-techo/">{pic(P['roofsky'], 'Techo bajo un cielo azul', 720, 0.6)}<h3>Reclamo al seguro paso a paso</h3><p>Fotos, deducible, ajustador y cómo cobrar todo lo que le corresponde.</p></a>
<a class="gcard" href="/es/como-elegir-un-techero/">{pic(P['crew3'], 'Cuadrilla de techeros en una casa', 720, 0.6)}<h3>Cómo elegir un techero</h3><p>Licencia, seguro, garantías y las preguntas que debe hacer.</p></a>
</div><p class="center"><a href="/es/guias/">Todas las guías en español &rarr;</a></p></section>
{faq_block(HOME_FAQ)}{cta()}"""
    out.append(("/es/", page("/es/", "Cotización Gratis de Techo con Techeros Locales | Bedrock Roof",
        "¿Techo nuevo, reparación o daños por tormenta? Pida gratis una inspección y cotización a un techero local en cualquier parte de EE. UU. Atención en español.",
        home, [SVC, b.faq_schema(HOME_FAQ)], en="/"), "0.9"))

    # Same layout and answers as QUOTE_FAQ in build.py (no solar line: the Spanish form has no solar option).
    quote_faq = [
     ("¿Quién se comunicará conmigo?", "Un techero independiente que atiende su código postal, por llamada, mensaje de texto o correo. Bedrock Roof también puede comunicarse con usted sobre su solicitud. Si no encontramos un techero en su zona, se lo diremos."),
     ("¿Cuántas compañías reciben mi número?", "Tratamos de enviarlo a un solo techero local, no a una lista larga. No vendemos su información a listas de mercadeo."),
     ("¿Tiene algún costo?", "No. La inspección y la cotización son gratis, y usted nunca le paga a Bedrock Roof. Los techeros pueden pagarnos por las referencias."),
     ("¿Puedo decir que no?", "Sí. No tiene que contratar a nadie. Para que no lo contactemos más, ni nosotros ni el techero, responda STOP a un mensaje de texto o dígale a quien le llame que ya no le interesa."),
    ]
    # Spanish runs longer: keep the heading and the "next" button on one line on phones.
    es_css = "<style>@media(max-width:760px){.phero.short h1{font-size:clamp(18px,5.35vw,28px)}.qform [data-next]{font-size:clamp(14px,4vw,17px);padding-left:8px;padding-right:8px}}</style>"
    quotes = f"""{b.QUOTE_CSS}{es_css}
<section class="phero short"><div class="wrap narrow"><h1>Pida su cotización gratis de techo</h1><p class="sub">Díganos qué necesita y un techero local se comunicará con usted.</p></div></section>
<div class="wrap qwrap"><div>{form('Cuéntenos sobre su techo', 'g').replace('Toma unos 30 segundos.', 'Toma alrededor de un minuto.')}
<section class="qfaq"><h2>Antes de enviar</h2>{"".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in quote_faq)}</section></div>
<aside class="side"><h3>Qué pasa después</h3><ol><li>Enviamos su solicitud a un techero independiente que atiende su código postal y le avisamos que prefiere español.</li><li>El techero le llama o le escribe para hacer una cita de inspección gratis.</li><li>Recibe una cotización por escrito y decide con calma.</li></ol>
<p class="small">Bedrock Roof es un servicio de referencias, no un contratista de techos. <a href="/es/como-funciona/">Cómo funciona</a>.</p>{pic(P['crew1'], 'Techeros instalando tejas', 720, 0.66)}</aside></div>"""
    out.append(("/es/cotizacion/", page("/es/cotizacion/", "Pida su Cotización Gratis de Techo | Bedrock Roof",
        "Pida gratis una inspección y una cotización por escrito a un techero local independiente. Sin compromiso. Atención en español.",
        quotes, [SVC], [("Cotización gratis", "/es/cotizacion/")], en="/get-quotes/"), "0.8"))

    how = f"""<section class="phero"><div class="wrap narrow"><p class="kick">Cómo funciona</p><h1>Cómo funciona Bedrock Roof</h1><p class="sub">Una forma gratis y sencilla de que un techero revise su techo. Esto es exactamente lo que pasa y cómo ganamos dinero.</p></div></section>
<div class="wrap narrow prose">
<h2>1. Usted envía una solicitud</h2><p>Elija lo que necesita (techo nuevo, reparación, daño por tormenta o inspección) y escriba su nombre, celular y código postal. Una nota corta ayuda a que el techero llegue preparado.</p>
<h2>2. Buscamos un techero local</h2><p>Enviamos su solicitud a un contratista de techos independiente que atiende su código postal. Buscamos enviarla a un solo techero para que su teléfono no suene sin parar, y le avisamos que usted prefiere hablar en español. Si no encontramos a nadie en su zona, se lo diremos.</p>
<h2>3. El techero se comunica con usted</h2><p>El techero le llama o le escribe para hacer una cita de inspección gratis. Revisa el techo, contesta sus preguntas y le da una cotización por escrito.</p>
<h2>4. Usted decide</h2><p>No hay compromiso. Compare la cotización con otras, verifique la licencia y el seguro del contratista (<a href="/es/como-elegir-un-techero/">así se hace</a>) y contrate solo si le conviene. Cualquier contrato es entre usted y el techero.</p>
<h2>¿Cómo gana dinero Bedrock Roof?</h2><p>Los contratistas de techos pueden pagarnos por las referencias. Usted nunca nos paga nada. No somos un contratista y no hacemos, garantizamos ni respaldamos trabajos de techos.</p>
<h2>¿Qué hacemos con sus datos?</h2><p>Usamos su nombre, teléfono y código postal para enviar su solicitud a un techero que atiende su zona. No vendemos su información a una lista de compañías. Lea nuestra <a href="/privacy/" hreflang="en">política de privacidad</a> (en inglés).</p>
</div>{cta()}"""
    out.append(("/es/como-funciona/", page("/es/como-funciona/", "Cómo Funciona Bedrock Roof | Referencias Gratis de Techeros",
        "Cómo Bedrock Roof conecta a dueños de casa con techeros locales independientes para inspecciones y cotizaciones gratis, y cómo ganamos dinero.",
        how, None, [("Cómo funciona", "/es/como-funciona/")], en="/how-it-works/"), "0.6"))

    gl = "".join(f'<li><a href="{g["path"]}">{g["h1"]}</a>: {g["desc"]}</li>' for g in ES_GUIDES)
    guias = f"""<section class="phero"><div class="wrap narrow"><p class="kick">Guías</p><h1>Guías de techos en español</h1><p class="sub">Guías gratis y claras para dueños de casa: costos, seguro, tormentas, goteras y cómo elegir un techero.</p></div></section>
<div class="wrap narrow prose"><h2>Herramientas gratis</h2><ul>{"".join(f'<li><a href="{u}">{t}</a></li>' for u, t in es_tools.LINKS)}</ul><h2>Guías</h2><ul>{gl}</ul><p>¿Busca un techero en su ciudad? Vea <a href="/es/techos/">techeros por ciudad</a>. ¿Prefiere leer en inglés? Tenemos <a href="/guides/" hreflang="en" lang="en">más de 100 guías en inglés</a>.</p></div>{cta()}"""
    out.append(("/es/guias/", page("/es/guias/", "Guías de Techos en Español | Bedrock Roof",
        "Guías gratis en español sobre techos: cuánto cuesta un techo nuevo, reclamos al seguro, daños por granizo y tormentas, goteras y cómo elegir un techero.",
        guias, None, [("Guías", "/es/guias/")], en="/guides/"), "0.6"))

    by_st = {}
    for (c, st), _ in cities: by_st.setdefault(st, []).append(c)
    idx = "".join(f'<h2>{ES_STATE[st]}</h2><p class="links">' + "".join(f'<a href="{cpath(c, st)}">{nm(c)}</a>' for c in sorted(cs, key=lambda x: nm(x))) + "</p>"
                  for st, cs in sorted(by_st.items(), key=lambda kv: ES_STATE[kv[0]]))
    cidx = f"""<section class="phero"><div class="wrap narrow"><p class="kick">Techeros por ciudad</p><h1>Techeros en su ciudad, con atención en español</h1><p class="sub">Elija su ciudad para ver los riesgos locales para su techo, cómo verificar la licencia de un techero en su estado y pedir una cotización gratis.</p></div></section>
<div class="wrap narrow prose">{idx}<p>¿No ve su ciudad? Atendemos solicitudes en todo Estados Unidos: <a href="/es/cotizacion/">pida su cotización gratis</a> o busque su ciudad en la <a href="/roofers/" hreflang="en" lang="en">lista completa (en inglés)</a>.</p></div>{cta()}"""
    out.append(("/es/techos/", page("/es/techos/", "Techeros por Ciudad: Cotización Gratis en Español | Bedrock Roof",
        "Encuentre techeros en Los Ángeles, Houston, San Antonio, Chicago, Phoenix, Miami y más ciudades. Cotización de techo gratis, sin compromiso, en español.",
        cidx, None, [("Techeros por ciudad", "/es/techos/")], en="/roofers/"), "0.7"))

    out += es_tools.build(b, page, form, faq_block, cta)
    out += [(p, d, "0.6") for p, d in guide_pages]
    out += [(p, d, "0.6") for p, d in city_pages]
    return out


def alt_links(path, doc):
    """Add hreflang tags and an 'Español' header link to English pages that have a Spanish version."""
    es = ALT_EN.get(path)
    if not es or 'hreflang="es"' in doc: return doc
    site = "https://bedrockroof.com"
    tags = (f'<link rel="alternate" hreflang="en" href="{site}{path}"><link rel="alternate" hreflang="es" href="{site}{es}">'
            f'<link rel="alternate" hreflang="x-default" href="{site}{path}">')
    doc = doc.replace(f'<link rel="canonical" href="{site}{path}">', f'<link rel="canonical" href="{site}{path}">{tags}', 1)
    doc = doc.replace('<a class="btn sm" href="/get-quotes/">', f'<a class="lang" href="{es}" hreflang="es" lang="es">Español</a><a class="btn sm" href="/get-quotes/">', 1)
    return doc
