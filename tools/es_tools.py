"""Spanish versions of the lead tools (added 2026-12-17): roof cost calculator, roof quote checker and insurance claim letter.
Same browser code as the English tools (site.js calc block, assets/tools2.js), which switch their text on <html lang="es">.
Numbers match the English pages (Angi data as reported by NerdWallet). The claim letter is written in English for the insurer,
with a Spanish copy for the homeowner, because U.S. insurers handle claims in English.
build(...) is called from es.build() and returns (path, html, priority) tuples."""
import tools2

NW = '<a href="https://www.nerdwallet.com/home-ownership/home-improvement/learn/roof-replacement-cost" rel="nofollow noopener">NerdWallet</a>'

CALC = "/es/calculadora-costo-de-techo/"
QCHECK = "/es/revisar-cotizacion-de-techo/"
LETTER = "/es/carta-de-reclamo-al-seguro-techo/"

# Which Spanish guides get a promo box for which tool.
PROMOS = {
 "/es/costo-de-techo-nuevo/": CALC, "/es/financiamiento-de-techos/": CALC, "/es/senales-de-que-necesita-techo-nuevo/": CALC,
 "/es/como-elegir-un-techero/": QCHECK, "/es/fraudes-de-techos/": QCHECK, "/es/costo-de-reparacion-de-techo/": QCHECK,
 "/es/reclamo-al-seguro-por-el-techo/": LETTER, "/es/seguro-cubre-techo-nuevo/": LETTER, "/es/danos-de-tormenta-en-el-techo/": LETTER,
 "/es/danos-por-granizo-en-el-techo/": LETTER, "/es/huracanes-y-su-techo/": LETTER,
}
PROMO_TEXT = {
 CALC: ("¿Cuánto costaría su techo?", "Calcule el precio de un techo nuevo en 20 segundos"),
 QCHECK: ("¿Ya tiene una cotización?", "Revise si el precio es justo en 30 segundos"),
 LETTER: ("¿Va a hacer un reclamo?", "Escriba gratis su carta de reclamo al seguro"),
}

def promo(path):
    t = PROMOS.get(path)
    if not t: return ""
    a, b = PROMO_TEXT[t]
    return f'<p class="toolpromo"><b>{a}</b> <a href="{t}">{b} &rarr;</a></p>'

MATS = [("Tejas asfálticas (shingles)", "0,0", "asphalt"), ("Tejas sintéticas (compuestas)", "4,10.8", "synthetic"),
        ("Tejas o tablillas de madera", "5,13.8", "wood"), ("Metal (tejas o paneles)", "5,14.8", "metal"),
        ("Teja de barro o de concreto", "9,18.8", "tile"), ("Pizarra (slate)", "9,28.8", "slate")]

def _mat_opts(keyed):
    return "".join(f'<option value="{v}"{f" data-k={chr(34)}{k}{chr(34)}" if keyed else ""}{" selected" if i == 0 else ""}>{t}</option>'
                   for i, (t, v, k) in enumerate(MATS))

def calc_widget():
    return f"""<div class="card calc" id="calc" data-calc>
<h2>Calcule su techo nuevo</h2><p class="lead">Toma 20 segundos. No se envía nada hasta que usted pida una cotización.</p>
<div class="row"><div><label for="ksz">Tamaño de la casa (pies cuadrados de vivienda)</label><input id="ksz" name="ksz" inputmode="numeric" maxlength="6" placeholder="2000" value="2000"></div>
<div><label for="kst">Pisos</label><select id="kst"><option value="1" selected>1</option><option value="2">2</option><option value="3">3</option></select></div></div>
<label for="kpi">Inclinación del techo</label><select id="kpi">
<option value="1.054">Baja (se puede caminar, unos 4/12)</option><option value="1.118" selected>Media (la más común, unos 6/12)</option>
<option value="1.25" data-steep="1">Empinada (difícil de caminar, unos 9/12)</option><option value="1.414" data-steep="1">Muy empinada (12/12 o más)</option></select>
<label for="kmt">Material del techo</label><select id="kmt">{_mat_opts(False)}</select>
<label for="kar">¿Sabe el área del techo? <span class="opt">(opcional, en pies cuadrados; reemplaza el tamaño de arriba)</span></label><input id="kar" inputmode="numeric" maxlength="6" placeholder="ej. 2400">
<button class="btn full" type="button" data-calc-go>Ver mi estimado</button>
<div class="calc-out" aria-live="polite" hidden>
<p class="calc-range"><span data-lo></span> <span data-to>a</span> <span data-hi></span></p>
<p class="calc-sub">Área estimada del techo: <b data-area></b> pies cuadrados (unos <b data-sq></b> squares de techo)<span data-steepnote hidden>, con $1,000 a $3,000 extra por ser un techo empinado</span>.</p>
<p class="calc-sub">Es un precio de referencia nacional, no una cotización. La mano de obra local, quitar el techo viejo, cambiar madera dañada y los permisos pueden cambiarlo bastante.</p>
<a class="btn full" href="#quote" data-calc-cta>Pida un precio real a un techero local (gratis)</a></div></div>"""

def qcheck_widget(b):
    import json
    cfg = json.dumps({"zr": tools2._zr()}, separators=(",", ":"))
    return f"""<div class="card calc tool2" id="tool" data-tool="qcheck">
<link rel="stylesheet" href="/assets/tools.css?v={b._TCSS}">
<h2>Revise su cotización de techo</h2><p class="lead">Toma 30 segundos. Lo que escriba no se envía a ningún lado, a menos que usted pida un techero.</p>
<label for="qp">Precio total de la cotización ($)</label><input id="qp" inputmode="decimal" maxlength="9" placeholder="ej. 14500">
<div class="row"><div><label for="qs">Tamaño del techo</label><input id="qs" inputmode="numeric" maxlength="6" placeholder="ej. 2400"></div>
<div><label for="qu">El tamaño está en</label><select id="qu"><option value="sqft" selected>pies cuadrados (techo)</option><option value="sq">squares</option><option value="house">pies cuadrados (casa)</option></select></div></div>
<p class="fine qs-help">Casi todas las cotizaciones dan el tamaño en &ldquo;squares&rdquo; (1 square = 100 pies cuadrados). ¿No lo sabe? Elija &ldquo;pies cuadrados (casa)&rdquo; y escriba el tamaño de su casa.</p>
<div class="row qst" hidden><div><label for="qt">Pisos</label><select id="qt"><option value="1" selected>1</option><option value="2">2</option><option value="3">3</option></select></div><div></div></div>
<label for="qm">Material que dice la cotización</label><select id="qm">{_mat_opts(True)}</select>
<div class="row"><div><label for="qj">Tipo de trabajo</label><select id="qj"><option value="tear" selected>Quitar el techo viejo y poner uno nuevo</option><option value="over">Una capa nueva encima del techo viejo</option></select></div>
<div><label for="qz">Código postal (ZIP) <span class="opt">(para precios locales)</span></label><input id="qz" inputmode="numeric" maxlength="5" placeholder="ej. 75201"></div></div>
<label class="chk"><input type="checkbox" id="qx"> Techo empinado (no se puede caminar encima)</label>
<button class="btn full" type="button" data-q-go>Revisar mi cotización</button>
<div class="q-out" aria-live="polite"></div>
<script type="application/json" class="t2-data">{cfg}</script>
<script src="/assets/tools2.js?v={b._T2JS}" defer></script></div>"""

# (key, Spanish label, English text for the letter)
CAUSES = [("hail", "Granizo", "Hail"), ("wind", "Viento fuerte", "High wind"), ("hurricane", "Un huracán o tormenta tropical", "A hurricane or tropical storm"),
          ("tree", "Un árbol o una rama que cayó", "A fallen tree or limb"), ("ice", "Hielo, nieve o una presa de hielo", "Ice, snow or an ice dam"),
          ("other", "Otro evento repentino", "Another sudden event")]
SEEN = [("Tejas faltantes, rotas o dobladas", "Missing, torn or creased shingles"), ("Abolladuras en canaletas, ventilaciones o tapajuntas", "Dents on gutters, vents or flashing"),
        ("Gránulos de las tejas en las canaletas", "Granules washed into the gutters"), ("Una gotera o mancha de agua adentro", "A leak or water stain inside"),
        ("Daños en el revestimiento, mosquiteros o ventanas", "Damaged siding, screens or windows"), ("Escombros o un árbol sobre el techo", "Debris or a tree on the roof")]

def letter_widget(b):
    c = "".join(f'<option value="{k}" data-en="{en}">{es}</option>' for k, es, en in CAUSES)
    s = "".join(f'<label class="chk"><input type="checkbox" name="ls" value="{en}" data-es="{es}"> {es}</label>' for es, en in SEEN)
    return f"""<div class="card calc tool2" id="tool" data-tool="letter">
<link rel="stylesheet" href="/assets/tools.css?v={b._TCSS}">
<h2>Escriba su carta de reclamo</h2><p class="lead">Llene lo que sepa y deje el resto en blanco. Todo se queda en su teléfono o computadora.</p>
<div class="row"><div><label for="ln">Su nombre</label><input id="ln" maxlength="80" autocomplete="name"></div>
<div><label for="li">Compañía de seguros</label><input id="li" maxlength="80" placeholder="ej. State Farm"></div></div>
<label for="la">Dirección de la propiedad</label><input id="la" maxlength="140" autocomplete="street-address">
<div class="row"><div><label for="lp">Número de póliza</label><input id="lp" maxlength="40"></div>
<div><label for="ld">Fecha de la tormenta o del daño</label><input id="ld" type="date"></div></div>
<label for="lc">¿Qué causó el daño?</label><select id="lc">{c}</select>
<fieldset class="lseen"><legend>¿Qué ha notado? <span class="opt">(marque lo que aplique)</span></legend>{s}</fieldset>
<label for="lt">Reparaciones temporales que hizo <span class="opt">(opcional; escríbalo en inglés si puede, ej. &ldquo;tarped the back slope on 12/3&rdquo;)</span></label><input id="lt" maxlength="160">
<div class="row"><div><label for="lph">Su teléfono</label><input id="lph" maxlength="20" autocomplete="tel" inputmode="tel"></div>
<div><label for="le">Su correo electrónico</label><input id="le" maxlength="80" autocomplete="email" inputmode="email"></div></div>
<button class="btn full" type="button" data-l-go>Escribir mi carta</button>
<div class="l-out" aria-live="polite"></div>
<script src="/assets/tools2.js?v={b._T2JS}" defer></script></div>"""

CALC_BODY = f"""<div class="callout quick"><b>Respuesta rápida:</b> Un techo nuevo en EE. UU. cuesta en promedio unos <b>$9,500</b>, y la mayoría de los trabajos están entre <b>$5,800 y $46,000</b>, o más o menos <b>$4 a $11 por pie cuadrado</b> de techo con materiales comunes. Use la calculadora para ajustar esa cifra a su casa. <span class="src">Fuente: datos de Angi publicados por {NW}.</span></div>
WIDGET
<h2>Cómo funciona la calculadora</h2>
<ol><li><b>Área del techo.</b> Dividimos los pies cuadrados de su casa entre el número de pisos para sacar la huella, sumamos un 10% por los aleros y multiplicamos por un factor según la inclinación (1.05 para un techo bajo de 4/12 hasta 1.41 para uno de 12/12). Si usted escribe el área del techo, usamos esa.</li>
<li><b>Precio base.</b> El área del techo por <b>$4 a $11 por pie cuadrado</b>, el rango nacional instalado para un techo de tejas asfálticas según datos de Angi publicados por NerdWallet.</li>
<li><b>Material.</b> Para otros materiales sumamos la diferencia de precio por pie cuadrado contra las tejas asfálticas, de la misma fuente: sintéticas $5&ndash;$12, madera $6&ndash;$15, metal $6&ndash;$16, teja de barro o concreto $10&ndash;$20 y pizarra $10&ndash;$30 por pie cuadrado.</li>
<li><b>Techos empinados.</b> Un techo con mucha inclinación puede sumar unos <b>$1,000 a $3,000</b>, según la misma fuente.</li></ol>
<p>Los resultados se redondean a los $100 más cercanos. No incluyen garantías extendidas (unos $500 a $5,000), el permiso (muchas veces hasta $500) ni el cambio de madera podrida, que un techero solo puede cotizar después de una inspección.</p>
<h2>Costo típico según el tamaño del techo</h2>
<table><thead><tr><th>Área del techo</th><th>Precio típico instalado</th></tr></thead><tbody>
<tr><td>1,000 pies cuadrados</td><td>$4,000 a $11,000</td></tr><tr><td>1,500 pies cuadrados</td><td>$6,000 a $16,500</td></tr>
<tr><td>2,000 pies cuadrados</td><td>$8,000 a $22,000</td></tr><tr><td>2,500 pies cuadrados</td><td>$10,000 a $27,500</td></tr>
<tr><td>3,000 pies cuadrados</td><td>$12,000 a $33,000</td></tr></tbody></table>
<p class="src">Fuente: {NW}, materiales comunes.</p>
<h2>¿Cuánto cuesta el techo de una casa de 2,000 pies cuadrados?</h2>
<p>Una casa de un piso y 2,000 pies cuadrados suele tener unos 2,460 pies cuadrados de techo (la huella más un 10% de aleros, con una inclinación común de 6/12). Con tejas asfálticas eso es más o menos <b>$9,800 a $27,100</b>. Si la casa es de dos pisos, el techo mide la mitad, unos 1,230 pies cuadrados, y cuesta más o menos <b>$4,900 a $13,500</b>. El metal, la teja y la pizarra cuestan más.</p>
<h2>Qué debe incluir una buena cotización</h2>
<p>La calculadora le da una idea. El precio real es el de una cotización por escrito después de que alguien revise o mida su techo. Una buena cotización dice:</p>
<ul><li>El área del techo en squares (1 square = 100 pies cuadrados) y el producto exacto de tejas o paneles</li>
<li>Si incluye quitar las capas viejas y llevarse los escombros</li>
<li>La membrana (underlayment), la barrera contra hielo y agua, el borde de goteo y los tapajuntas</li>
<li>El precio por hoja si hay que cambiar madera podrida (decking)</li>
<li>El permiso, la limpieza y las garantías del fabricante y de la mano de obra</li></ul>
<p>¿Ya tiene una cotización? Use el <a href="{QCHECK}">revisor de cotizaciones</a> para ver si el precio es justo en su estado. Más consejos en <a href="/es/costo-de-techo-nuevo/">cuánto cuesta un techo nuevo</a> y <a href="/es/como-elegir-un-techero/">cómo elegir un techero</a>.</p>
<h2>Por qué su cotización puede ser distinta</h2>
<ul><li><b>Mano de obra local.</b> Muchas veces es más de la mitad del precio, y sube en las ciudades caras y justo después de una tormenta grande.</li>
<li><b>Quitar el techo viejo.</b> Cada capa vieja suma trabajo y costo de basura.</li>
<li><b>Madera.</b> La madera blanda o podrida se cambia por hoja cuando se quita el techo viejo. Pida ese precio por escrito.</li>
<li><b>Forma del techo.</b> Los valles, buhardillas, chimeneas y tragaluces suman trabajo de tapajuntas.</li>
<li><b>Seguro.</b> Si el granizo o el viento dañó el techo, su póliza puede pagar parte. Vea <a href="/es/seguro-cubre-techo-nuevo/">¿el seguro paga un techo nuevo?</a></li></ul>
<h2>¿Techo comercial o plano?</h2><p>Los techos comerciales se cotizan de otra forma (tipo de membrana, aislamiento, desagües y equipos en el techo). Vea nuestra guía de <a href="/es/techos-comerciales/">techos comerciales</a> o pida abajo una inspección comercial gratis.</p>"""

CALC_FAQ = [
 ("¿Cuánto cuesta un techo nuevo en promedio?", "Unos $9,500 en EE. UU., y la mayoría de los trabajos cuestan entre $5,800 y $46,000, según datos de Angi publicados por NerdWallet. El precio depende del tamaño, la inclinación, el material y la mano de obra en su zona."),
 ("¿Cuánto cuesta un techo por pie cuadrado?", "Más o menos $4 a $11 por pie cuadrado instalado con tejas asfálticas, o $400 a $1,100 por square (100 pies cuadrados). El metal cuesta unos $6 a $16 por pie cuadrado y la teja o pizarra más."),
 ("¿Cómo calculo cuántos pies cuadrados tiene mi techo?", "Divida los pies cuadrados de su casa entre el número de pisos, súmele un 10% por los aleros y multiplíquelo por el factor de inclinación (1.12 para un techo común). La calculadora hace esta cuenta por usted."),
 ("¿La calculadora me da el precio exacto?", "No. Es una referencia nacional. El precio real sale de una cotización por escrito después de una inspección, porque depende de su techo, su zona y si hay madera dañada."),
 ("¿Puedo pedir la cotización en español?", "Sí. Cuando llena el formulario en español, le avisamos al techero que usted prefiere hablar en español. Muchos techeros lo hablan, aunque no podemos garantizarlo en todos los casos."),
]

QCHECK_BODY = f"""<div class="callout quick"><b>Respuesta rápida:</b> Un precio justo para cambiar un techo común de tejas asfálticas es de unos <b>$4 a $11 por pie cuadrado</b> de techo (<b>$400 a $1,100 por square</b>), o unos <b>$9,500</b> para una casa promedio, ajustado según la mano de obra en su zona. El metal, la teja y la pizarra cuestan más. Escriba los datos de su cotización abajo para ver dónde queda en su estado. <span class="src">Rangos de precio: datos de Angi publicados por {NW}.</span></div>
WIDGET
<h2>Cómo saber si una cotización de techo es justa</h2>
<p>El precio por sí solo no dice mucho. Dos cotizaciones para la misma casa pueden variar miles de dólares porque no incluyen el mismo trabajo. Antes de comparar precios, revise que cada cotización diga claramente:</p>
<ul><li><b>El tamaño del techo en squares</b> y cuánto material extra piden por desperdicio (normalmente del 10% al 15%).</li>
<li><b>Quitar el techo viejo:</b> cuántas capas se quitan y si incluye llevarse los escombros.</li>
<li><b>Madera (decking):</b> el precio por hoja si hay que cambiar madera podrida. Es el cobro sorpresa más común.</li>
<li><b>Membrana, barrera contra hielo y agua, borde de goteo y tapajuntas:</b> si son nuevos o se reusan, y de qué marca.</li>
<li><b>Ventilación:</b> ventilación de cumbrera o de caja, y si van a corregir la ventilación del ático.</li>
<li><b>Tejas y garantía:</b> el producto exacto, el nivel de garantía del fabricante y los años de garantía de la mano de obra del techero.</li>
<li><b>Permiso, limpieza y forma de pago.</b> Tenga cuidado con los depósitos grandes.</li></ul>
<h2>Señales de alerta en una cotización de techo</h2>
<ul><li>Un solo precio total sin detalles.</li><li>Presión para firmar hoy, o un &ldquo;descuento&rdquo; que se vence esta noche.</li>
<li>Que le pidan el pago completo por adelantado.</li><li>Sin número de licencia, sin comprobante de seguro o sin dirección local.</li>
<li>Una oferta de &ldquo;cubrirle el deducible&rdquo; en un trabajo del seguro, algo que es ilegal en muchos estados.</li></ul>
<p>Más: <a href="/es/como-elegir-un-techero/">cómo elegir un techero</a>, <a href="/es/fraudes-de-techos/">fraudes de techos</a> y <a href="/es/costo-de-techo-nuevo/">cuánto cuesta un techo nuevo</a>.</p>
<h2>Cómo funciona el revisor</h2>
<p>Calculamos el área del techo (con los squares, los pies cuadrados, o el tamaño de su casa dividido entre los pisos, más un 10% por los aleros y una inclinación común), la multiplicamos por el rango nacional instalado para su material y ajustamos ese rango según los costos típicos de su estado. Los techos empinados suman unos $1,000 a $3,000. Una capa nueva encima del techo viejo suele costar del 15% al 20% menos que quitarlo todo. El resultado es una regla general, no un avalúo: la demanda después de una tormenta grande, el acceso, el cambio de madera y los productos de mejor calidad pueden subir una cotización justa.</p>
<h2>Pida una segunda cotización para comparar</h2>
<p>La forma más segura de saber si una cotización es justa es tener una segunda cotización por escrito por el mismo trabajo. <a href="#quote">Pídala gratis</a> y enviaremos su solicitud a un solo techero independiente que atiende su código postal, avisándole que usted prefiere español. Sin compromiso, y no repartimos su número a una lista de compañías.</p>"""

QCHECK_FAQ = [
 ("¿Cuánto debe costar un techo nuevo por square?", "Para un techo común de tejas asfálticas, unos $400 a $1,100 por square (100 pies cuadrados) instalado, incluyendo quitar el techo viejo y la mano de obra. El metal suele costar $600 a $1,600 por square, y la teja o la pizarra más."),
 ("¿Cuántas cotizaciones debo pedir para un techo nuevo?", "Dos o tres cotizaciones por escrito por el mismo trabajo suelen ser suficientes para ver qué es un precio justo en su zona."),
 ("¿Por qué mi cotización de techo es tan cara?", "Las razones más comunes son un techo empinado o complicado, varias capas viejas que quitar, cambio de madera, tejas de mejor calidad o garantías extendidas, y mucha demanda después de una tormenta. Pídale al techero que detalle la cotización."),
 ("¿La cotización más barata es la mejor?", "No siempre. Una cotización muy baja puede dejar fuera quitar el techo viejo, la membrana, los tapajuntas, la ventilación o el permiso, o venir de una cuadrilla sin seguro. Compare lo que incluye cada una, no solo el total."),
 ("¿Puedo negociar una cotización de techo?", "Muchas veces, sí. Puede preguntar por otra línea de tejas, hacer el trabajo en una temporada más tranquila o pedir que igualen otra cotización por escrito por el mismo trabajo."),
]

LETTER_BODY = """<p class="note"><i>Información general, no es asesoría legal ni de seguros. Su póliza decide qué está cubierto y cómo reportar un reclamo.</i></p>
<div class="callout quick"><b>Respuesta rápida:</b> Una carta de reclamo por daños en el techo le dice a su aseguradora qué pasó, cuándo y dónde, le pide abrir un reclamo y mandar un ajustador, y le deja a usted un registro por escrito con fecha. Casi todas las aseguradoras también dejan empezar el reclamo por teléfono o en su app; mandar además una carta o un correo deja constancia. Use el generador de abajo: le da la carta en inglés, que es como la tramitan las aseguradoras, y una copia en español para que sepa exactamente qué dice.</div>
WIDGET
<h2>Antes de enviarla</h2>
<ol><li><b>Si puede, pida primero una inspección del techo.</b> Las fotos fechadas y el reporte por escrito de un techero son las pruebas que buscan los ajustadores, y le dicen si el daño es mayor que su deducible. Una <a href="#quote">inspección de techo gratis</a> es la forma más fácil de conseguirlas.</li>
<li><b>Tome fotos de todo desde el suelo:</b> tejas en el patio, abolladuras en canaletas, bajantes, ventilaciones y la unidad del aire acondicionado, y cualquier mancha adentro. No se suba al techo.</li>
<li><b>Evite más daños</b> con una lona y guarde los recibos. Casi todas las pólizas lo esperan, y muchas lo reembolsan.</li>
<li><b>Revise su deducible.</b> Los deducibles de viento, granizo y huracán muchas veces son un porcentaje del valor asegurado de su casa.</li>
<li><b>Cuide el plazo.</b> Muchas pólizas y algunos estados limitan el tiempo para reclamar después de una tormenta, a menudo de uno a dos años. Repórtelo pronto.</li></ol>
<h2>¿Puedo pedir un ajustador que hable español?</h2>
<p>Sí, puede pedirlo, y la carta ya lo pide. Muchas aseguradoras grandes tienen personal o intérpretes en español; si no, pida un intérprete por teléfono. Lo que no cambia es que los documentos del reclamo casi siempre llegan en inglés, así que pida que le expliquen cualquier cosa que no entienda antes de firmar.</p>
<h2>Después de enviarla</h2>
<p>Anote el número de reclamo y el nombre del ajustador. Pida estar en casa para la inspección y, si puede, que su techero también esté. Compare línea por línea el estimado del ajustador con el de su techero. Vea nuestra guía de <a href="/es/reclamo-al-seguro-por-el-techo/">cómo hacer un reclamo al seguro por el techo</a> y <a href="/es/seguro-cubre-techo-nuevo/">cuándo el seguro paga un techo nuevo</a>.</p>"""

LETTER_FAQ = [
 ("¿Necesito mandar una carta para hacer un reclamo por el techo?", "Normalmente no. Casi todas las aseguradoras dejan empezar el reclamo por teléfono, por internet o en una app. Una carta o un correo agrega un registro por escrito, con fecha, de cuándo reportó el daño y qué pidió."),
 ("¿Por qué la carta está en inglés?", "Porque casi todas las aseguradoras en EE. UU. tramitan los reclamos en inglés, y una carta en inglés evita demoras. El generador también le muestra la carta en español para que sepa exactamente qué dice, y la carta pide un ajustador que hable español."),
 ("¿Qué debe decir una carta de reclamo por daños en el techo?", "Su nombre, número de póliza, dirección de la propiedad, la fecha y la causa del daño, lo que ha notado, cualquier reparación temporal, la petición de abrir el reclamo y mandar un ajustador, y cómo comunicarse con usted."),
 ("¿Llamo primero al techero o al seguro?", "Muchos dueños de casa piden primero una inspección gratis, para saber si el daño es real y mayor que el deducible antes de reclamar. De cualquier forma, las fotos y el estimado de un techero ayudan al reclamo."),
 ("¿Cuánto tiempo tengo para reclamar daños en el techo?", "Depende de su póliza y de su estado. Muchos ponen un límite de uno a dos años después de la tormenta, y las pólizas piden aviso pronto. Revise su póliza y reporte el daño cuanto antes."),
]

TOOLS = [
 # path, English twin, title, h1, desc, intro, crumb, photo, body, faq, widget, need preset, kicker
 (CALC, "/roof-cost-calculator/", "Calculadora de Costo de Techo Nuevo 2026: Estimado Gratis | Bedrock Roof",
  "Calculadora de costo de techo nuevo",
  "Calcule gratis cuánto cuesta un techo nuevo según el tamaño de su casa, la inclinación y el material ($4 a $11 por pie cuadrado), y pida una cotización gratis en español.",
  "Escriba el tamaño de su casa, la inclinación del techo y el material para ver un rango de precio, y luego pida el precio real a un techero local.",
  "Calculadora de costo", "home2", CALC_BODY, CALC_FAQ, lambda b: calc_widget(), "replacement"),
 (QCHECK, "/roof-quote-checker/", "¿Es Justa Mi Cotización de Techo? Revisor Gratis | Bedrock Roof",
  "¿Es justa su cotización de techo? Revísela gratis",
  "Escriba el precio, el tamaño y el material de su cotización de techo para ver si es justa, alta o baja en su estado, y qué debe incluir una buena cotización.",
  "Escriba el precio, el tamaño del techo y el material de su cotización para ver si es justa en su estado, y qué debe incluir una buena cotización de techo.",
  "Revisar cotización", "home5", QCHECK_BODY, QCHECK_FAQ, qcheck_widget, "replacement"),
 (LETTER, "/roof-insurance-claim-letter/", "Carta de Reclamo al Seguro por Daños en el Techo: Gratis | Bedrock Roof",
  "Carta de reclamo al seguro por daños en el techo: generador gratis",
  "Generador gratis de carta de reclamo al seguro por daños en el techo: llene su póliza, la fecha de la tormenta y los daños, y reciba la carta lista en inglés con copia en español.",
  "Llene los datos de su póliza, la fecha de la tormenta y lo que ha notado, y reciba una carta de reclamo lista para mandar a su aseguradora, con una copia en español.",
  "Carta de reclamo", "roofsky", LETTER_BODY, LETTER_FAQ, letter_widget, "storm"),
]

LINKS = [(CALC, "Calculadora de costo de techo"), (QCHECK, "¿Es justa su cotización?"), (LETTER, "Carta de reclamo al seguro")]


def build(b, page, form, faq_block, cta):
    SITE, P, img, pic = b.SITE, b.P, b.img, b.pic
    out = []
    for path, en, title, h1, desc, intro, crumb, photo, body, fq, wf, need in TOOLS:
        others = "".join(f'<a href="{u}">{t}</a>' for u, t in LINKS if u != path)
        f = form("Pida su cotización gratis a un techero local", "a")
        if need != "replacement":
            f = f.replace('name="need" value="replacement" checked', 'name="need" value="replacement"').replace(f'name="need" value="{need}"', f'name="need" value="{need}" checked')
        bd = f"""<section class="phero"><div class="wrap narrow"><p class="kick">Herramienta gratis</p><h1>{h1}</h1><p class="sub">{intro}</p><p class="meta">Actualizado <time datetime="@@MOD@@">@@MOD@@</time> &middot; Por el equipo de Bedrock Roof &middot; <a href="{en}" hreflang="en" lang="en">English</a></p></div></section>
<div class="wrap narrow prose">{body.replace("WIDGET", wf(b))}</div>
<div class="wrap narrow inform">{f}</div>
<div class="wrap narrow prose"><h2>Más herramientas gratis en español</h2><p class="links">{others}<a href="/es/guias/">Guías de techos</a></p></div>
{faq_block(fq)}{cta()}"""
        sch = [{"@type": "WebApplication", "name": h1, "url": SITE + path, "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
                "inLanguage": "es-US", "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@id": SITE + "/#org"}},
               b.faq_schema(fq)]
        out.append((path, page(path, title, desc, bd, sch, [("Guías", "/es/guias/"), (crumb, path)], og_img=P[photo], en=en), "0.7"))
    return out
