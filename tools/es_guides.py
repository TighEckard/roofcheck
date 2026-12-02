"""Spanish-language guides for /es/. Written in neutral U.S. Spanish (usted), adapted from the English guides rather
than translated word for word. Numbers match the English pages (Angi data as reported by NerdWallet / Angi survey).
Each entry: path, English equivalent, title, h1, description, intro, body HTML, FAQ, photo key, commercial flag."""

ES_GUIDES = [
dict(path="/es/costo-de-techo-nuevo/", en="/roof-replacement-cost/", photo="tearoff",
 title="¿Cuánto cuesta un techo nuevo? Precios 2026 | Bedrock Roof",
 h1="¿Cuánto cuesta cambiar el techo de una casa?",
 desc="Cuánto cuesta un techo nuevo en EE. UU.: unos $9,500 en promedio, casi siempre entre $5,800 y $46,000. Qué sube el precio y cómo comparar cotizaciones.",
 intro="Precios promedio en Estados Unidos, lo que hace subir o bajar la cifra y cómo comparar cotizaciones para no pagar de más.",
 body="""<div class="callout quick"><b>Respuesta rápida:</b> Cambiar el techo de una casa en EE. UU. cuesta en promedio unos <b>$9,500</b>, y la mayoría de los trabajos están entre <b>$5,800 y $46,000</b>. Eso equivale a unos $4 a $11 por pie cuadrado. Fuente: datos de Angi publicados por NerdWallet.</div>
<p>Son cifras nacionales de referencia. El precio de su techo depende de su tamaño, del material y de su zona, y la única forma de saberlo con certeza es una cotización por escrito después de una inspección.</p>
<h2>Qué determina el precio</h2>
<ul><li><b>Tamaño del techo.</b> Los techeros cobran por "square" (cuadro de 100 pies cuadrados de techo). La superficie del techo casi siempre es mayor que la de la casa, por los aleros y la inclinación.</li>
<li><b>Material.</b> Las tejas asfálticas (<i>shingles</i>) son las más económicas. El metal, la teja de barro o de concreto, la madera y la pizarra cuestan más, pero pueden durar más años.</li>
<li><b>Inclinación y complejidad.</b> Los techos muy empinados, de varios niveles o con chimeneas, tragaluces y limahoyas llevan más mano de obra. Según NerdWallet, una pendiente fuerte puede sumar entre $1,000 y $3,000.</li>
<li><b>Quitar el techo viejo y reparar la base.</b> Retirar capas viejas y cambiar madera podrida (<i>decking</i>) aumenta el costo. Pregunte antes de firmar cuánto cobran por cada hoja de madera que haya que cambiar.</li>
<li><b>Mano de obra y ubicación.</b> La mano de obra suele ser más de la mitad del total, y sube en ciudades caras y después de grandes tormentas, cuando todos los techeros están ocupados.</li>
<li><b>Permisos y garantía.</b> En la mayoría de las ciudades se necesita permiso. Las garantías extendidas del fabricante son opcionales.</li></ul>
<h2>Materiales más comunes</h2>
<table><thead><tr><th>Material</th><th>Costo</th><th>A tener en cuenta</th></tr></thead><tbody>
<tr><td>Teja asfáltica (shingle)</td><td>$</td><td>La más común en EE. UU. y la más económica.</td></tr>
<tr><td>Metal</td><td>$$</td><td>Dura mucho y bota bien la lluvia y la nieve. Cuesta más al principio.</td></tr>
<tr><td>Teja de barro o de concreto</td><td>$$$</td><td>Muy usada en climas cálidos (Florida, Texas, Arizona, California). Es pesada, así que la estructura debe soportarla.</td></tr>
<tr><td>Pizarra</td><td>$$$$</td><td>De lujo y muy duradera. Necesita un instalador especializado.</td></tr></tbody></table>
<h2>Cómo comparar cotizaciones</h2>
<ul><li>Pida por lo menos dos o tres cotizaciones por escrito para un techo completo.</li>
<li>Asegúrese de que todas incluyan lo mismo: quitar el techo viejo, membrana (<i>underlayment</i>), tapajuntas (<i>flashing</i>), ventilación, borde de goteo, limpieza y retiro de escombros.</li>
<li>Pregunte cómo cobran el cambio de madera dañada (por hoja es lo más común).</li>
<li>Compare las garantías: la del fabricante sobre el material y la del contratista sobre la mano de obra.</li>
<li>Desconfíe de una cotización muy por debajo de las demás. Puede que esté dejando cosas fuera.</li></ul>
<h2>¿El seguro puede pagarlo?</h2>
<p>El seguro de la casa puede cubrir daños por un evento repentino como granizo o viento fuerte, pero normalmente no cubre el desgaste por los años. Todo depende de su póliza y de la decisión de la aseguradora. Un techero puede documentar los daños, pero nadie le puede garantizar que el reclamo será aprobado. Vea <a href="/es/reclamo-al-seguro-por-el-techo/">cómo hacer un reclamo al seguro</a>.</p>""",
 faq=[("¿Cuál es el costo promedio de un techo nuevo?", "Según datos de Angi publicados por NerdWallet, el promedio nacional ronda los $9,500, y la mayoría de los trabajos cuestan entre $5,800 y $46,000 según el tamaño, el material y la zona."),
      ("¿Cuánto cuesta el techo por pie cuadrado?", "Entre $4 y $11 por pie cuadrado para un cambio de techo típico con tejas asfálticas. Materiales como la pizarra o la teja de barro cuestan más."),
      ("¿Por qué las cotizaciones son tan diferentes?", "Cambian según el material, cuántas capas hay que quitar, si hay que cambiar madera, el trabajo de ventilación y tapajuntas, la garantía y los gastos del contratista. Pida a cada techero que detalle todo para comparar lo mismo."),
      ("¿Puedo conseguir una cotización gratis en español?", "Sí. Llene el formulario de esta página y un techero local independiente se comunicará con usted. Indique que prefiere hablar en español y haremos lo posible por enviarle uno que lo hable.")]),

dict(path="/es/costo-de-reparacion-de-techo/", en="/roof-repair-cost/", photo="crew2",
 title="¿Cuánto cuesta reparar un techo? Precios por tipo de daño | Bedrock Roof",
 h1="¿Cuánto cuesta reparar un techo?",
 desc="La mayoría de las reparaciones de techo en EE. UU. cuestan entre $393 y $1,934 (unos $1,155 en promedio). Precios por tipo de reparación y cuándo conviene cambiarlo.",
 intro="Precios típicos de las reparaciones más comunes y cómo distinguir una cotización justa de alguien que solo quiere venderle un techo nuevo.",
 body="""<div class="callout quick"><b>Respuesta rápida:</b> La mayoría de las reparaciones de techo en EE. UU. cuestan entre <b>$393 y $1,934</b>, con un promedio de unos <b>$1,155</b>. Arreglos pequeños, como una bota de ventilación o un hueco, pueden costar unos cientos de dólares; los daños por granizo o un techo hundido pueden llegar a miles. Fuente: encuesta de Angi a más de 30,000 clientes.</div>
<h2>Costo por tipo de reparación</h2>
<table><thead><tr><th>Reparación</th><th>Costo típico</th></tr></thead><tbody>
<tr><td>Ventilación</td><td>$75 a $250</td></tr><tr><td>Parchar un hueco</td><td>$100 a $1,000</td></tr>
<tr><td>Tapajuntas (flashing)</td><td>$200 a $500</td></tr><tr><td>Cumbrera (ridge cap)</td><td>$200 a $750</td></tr>
<tr><td>Gotera en tragaluz</td><td>$300 a $800</td></tr><tr><td>Gotera en el techo</td><td>$360 a $1,550</td></tr>
<tr><td>Daños por granizo</td><td>$700 a $4,000</td></tr><tr><td>Plafón y fascia (soffit y fascia)</td><td>$600 a $6,000</td></tr>
<tr><td>Techo hundido</td><td>$1,500 a $1,700</td></tr></tbody></table><p class="small">Fuente: Angi.</p>
<h2>Otros costos</h2>
<ul><li><b>Inspección:</b> de $75 a $600 cuando no es gratis.</li><li><b>Servicio de emergencia o fuera de horario:</b> a menudo $100 a $300 o más.</li><li><b>Mano de obra:</b> unos $45 a $75 por hora.</li></ul>
<h2>¿Reparar o cambiar el techo?</h2>
<p>Reparar suele tener sentido cuando el daño está en una sola zona y al techo le quedan años de vida. Cambiarlo empieza a convenir cuando las reparaciones se acumulan, el daño está repartido por todo el techo o el techo ya llegó al final de su vida útil. Si una sola reparación costaría una buena parte de un techo nuevo, pida también una cotización de reemplazo. Vea <a href="/es/costo-de-techo-nuevo/">cuánto cuesta un techo nuevo</a>.</p>
<h2>Cómo conseguir un precio justo</h2>
<ul><li>Pida fotos del daño y el trabajo detallado por escrito antes de empezar.</li>
<li>Pregunte si el precio incluye tejas y tapajuntas nuevos, no solo sellador.</li>
<li>Si el daño fue por una tormenta, pida al techero que lo documente antes de llamar a su seguro.</li>
<li>Tenga cuidado con quien "encuentra" daños que no se ven en las fotos. Vea <a href="/es/fraudes-de-techos/">fraudes comunes con techos</a>.</li></ul>""",
 faq=[("¿Cuánto cuesta arreglar una gotera en el techo?", "Según Angi, la mayoría de las reparaciones de goteras cuestan entre $360 y $1,550, dependiendo de la causa, de qué tan fácil sea llegar y de cuánto daño de agua haya debajo."),
      ("¿Vale la pena reparar un techo viejo?", "Si el daño es pequeño y el resto del techo está bien, una reparación puede darle varios años más. Si el techo ya está al final de su vida o los problemas vuelven una y otra vez, suele convenir más invertir en uno nuevo."),
      ("¿El seguro paga las reparaciones del techo?", "Puede pagarlas si el daño vino de un evento repentino cubierto, como granizo, viento o un árbol caído, menos su deducible. El desgaste por los años normalmente no está cubierto."),
      ("¿Puedo conseguir un presupuesto de reparación gratis?", "Muchos techeros inspeccionan y cotizan gratis. Puede pedir una inspección gratuita con un techero local en esta página.")]),

dict(path="/es/reclamo-al-seguro-por-el-techo/", en="/roof-insurance-claim/", photo="roofsky",
 title="Cómo hacer un reclamo al seguro por el techo, paso a paso | Bedrock Roof",
 h1="Cómo hacer un reclamo al seguro por daños en el techo",
 desc="Guía paso a paso para reclamar al seguro por daños en el techo: fotos, deducible, visita del ajustador, comparar estimados y cobrar la depreciación recuperable.",
 intro="Un reclamo sale mejor cuando conoce los pasos y guarda buenos registros. Este es el proceso, desde la tormenta hasta el pago final.",
 body="""<div class="callout"><b>Importante:</b> Esto es información general, no asesoría legal ni de seguros. Su póliza y su aseguradora deciden qué se cubre.</div>
<div class="callout quick"><b>Respuesta rápida:</b> Tome fotos con fecha de los daños, evite más daños con una lona si es seguro hacerlo, revise el deducible y los plazos de su póliza, reporte el reclamo pronto, reciba al ajustador junto con su propio techero si puede, y compare el estimado del seguro con el de un techero antes de aprobar el trabajo.</div>
<h2>Paso 1: Primero la seguridad, después las fotos</h2><p>No se suba a un techo mojado o dañado. Desde el suelo, fotografíe tejas faltantes, canaletas y ventilaciones abolladas, escombros y manchas de agua dentro de la casa. Anote la fecha de la tormenta. Guarde noticias locales o reportes del Servicio Meteorológico sobre granizo o vientos fuertes ese día.</p>
<h2>Paso 2: Evite más daños</h2><p>Casi todas las pólizas esperan que usted tome medidas razonables para que el daño no empeore, como cubrir una abertura con lona o poner cubetas para las goteras. Guarde los recibos: la aseguradora puede reembolsar reparaciones temporales razonables.</p>
<h2>Paso 3: Lea su póliza</h2><ul>
<li><b>Deducible:</b> ¿Es una cantidad fija o un porcentaje del valor asegurado de la casa? Muchos deducibles de huracán y de viento y granizo son porcentajes, por ejemplo el 2% del valor de la vivienda.</li>
<li><b>Cómo pagan el techo:</b> ¿Su póliza paga el costo de reemplazo (RCV) o el valor real en efectivo (ACV)? Algunas pólizas pagan según la edad del techo.</li>
<li><b>Plazos:</b> Anote cuánto tiempo tiene para reportar el daño y para terminar las reparaciones.</li></ul>
<h2>Paso 4: Pida una inspección profesional</h2><p>Un techero puede decirle si el daño es por la tormenta y si la reparación probablemente supera su deducible. Pida el resultado por escrito y con fotos. Desconfíe de quien lo presione para firmar un contrato antes de que el seguro decida.</p>
<h2>Paso 5: Presente el reclamo</h2><p>Repórtelo por teléfono, por la aplicación o en la página web de su aseguradora. Dé la fecha del daño, describa lo que pasó y comparta las fotos. Anote el número de reclamo y el nombre del ajustador. Puede pedir que lo atiendan en español; muchas aseguradoras tienen personal o intérpretes.</p>
<h2>Paso 6: La visita del ajustador</h2><p>La aseguradora envía un ajustador (<i>adjuster</i>) a revisar el techo. Ayuda mucho que su techero esté presente para señalar los daños. Pida una copia del estimado del ajustador.</p>
<h2>Paso 7: Compare estimados y resuelva diferencias</h2><p>Compare línea por línea el estimado del seguro con el de su techero. Lo que más se olvida: borde de goteo, tejas de arranque, barrera contra hielo y agua, permisos y mejoras que exige el código. Si falta algo, envíe documentación y pida un suplemento o una nueva inspección. Si sigue sin estar de acuerdo, revise la cláusula de tasación (<i>appraisal</i>) de su póliza o comuníquese con el departamento de seguros de su estado.</p>
<h2>Paso 8: Haga el trabajo y cobre el resto</h2><p>Con cobertura de costo de reemplazo, las aseguradoras suelen pagar primero el valor depreciado y liberan el resto (la "depreciación recuperable") cuando usted demuestra que el trabajo está terminado. Guarde la factura final, el permiso y las fotos.</p>
<h2>Errores que debe evitar</h2><ul><li>Esperar meses para reportar el daño.</li><li>Ceder los derechos de su reclamo sin leer lo que firma.</li><li>Aceptar que alguien "le perdone" el deducible: eso es fraude.</li><li>Pagar un depósito grande antes de que el reclamo esté aprobado.</li></ul>""",
 faq=[("¿Llamo primero al seguro o a un techero?", "Si el daño es evidente, repórtelo pronto a su aseguradora, porque las pólizas tienen plazos. Muchos dueños de casa también piden una inspección a un techero primero para saber si vale la pena reclamar, sobre todo si el daño podría estar cerca del deducible."),
      ("¿Qué diferencia hay entre ACV y RCV?", "El valor real en efectivo (ACV) paga lo que valía el techo al momento del daño, después de la depreciación. El costo de reemplazo (RCV) paga un techo nuevo similar, casi siempre en dos pagos: primero el valor depreciado y el resto cuando termina el trabajo."),
      ("¿Qué hago si no estoy de acuerdo con el ajustador?", "Pida el estimado por escrito, envíe el estimado y las fotos de su techero y solicite una nueva inspección. Muchas pólizas tienen una cláusula de tasación para disputas sobre el monto, y también puede comunicarse con el departamento de seguros de su estado."),
      ("¿Un techero puede pagar mi deducible?", "No. En muchos estados es ilegal que un contratista ofrezca pagar o perdonar su deducible, y es un fraude contra la aseguradora. Usted debe pagar su deducible.")]),

dict(path="/es/seguro-cubre-techo-nuevo/", en="/insurance-roof-replacement/", photo="home2",
 title="¿El seguro de casa cubre un techo nuevo? | Bedrock Roof",
 h1="¿El seguro de casa paga un techo nuevo?",
 desc="Cuándo el seguro de casa paga el cambio del techo (granizo, viento, árboles caídos) y cuándo no (desgaste, techo viejo). Deducibles, ACV vs. RCV y cómo prepararse.",
 intro="El seguro de la vivienda puede pagar un techo nuevo, pero solo en ciertos casos. Esto es lo que normalmente se cubre y lo que no.",
 body="""<div class="callout quick"><b>Respuesta rápida:</b> El seguro de casa suele pagar un techo nuevo cuando el daño viene de un evento repentino cubierto, como <b>granizo, viento, un huracán o un árbol caído</b>, y el daño es lo bastante grande. Normalmente <b>no</b> paga por el desgaste de los años, falta de mantenimiento o un techo que simplemente llegó al final de su vida. Usted paga el deducible.</div>
<h2>Lo que normalmente sí se cubre</h2><ul><li>Daños por granizo que rompen o golpean las tejas.</li><li>Viento que levanta o arranca tejas.</li><li>Huracanes y tormentas tropicales (a veces con un deducible especial).</li><li>Un árbol o una rama que cae sobre el techo durante una tormenta.</li><li>Incendio.</li></ul>
<h2>Lo que normalmente no se cubre</h2><ul><li>Desgaste por la edad, tejas que se curvan o pierden gránulos con los años.</li><li>Goteras lentas que se dejaron pasar por meses.</li><li>Daños por falta de mantenimiento, como canaletas tapadas.</li><li>Daños por una mala instalación.</li></ul>
<h2>El deducible y la edad del techo</h2><p>Revise si su deducible es fijo (por ejemplo, $1,000) o un porcentaje del valor asegurado de la casa. En estados con huracanes y granizo, como Florida y Texas, son comunes los deducibles del 1% al 5%. En una casa asegurada por $300,000, un deducible del 2% son $6,000 que usted paga antes de que el seguro pague.</p>
<p>Muchas aseguradoras pagan menos por techos viejos. Algunas pólizas pagan solo el valor real en efectivo (ACV), que descuenta la depreciación, o usan una tabla según la edad del techo. Si tiene una póliza de costo de reemplazo (RCV), normalmente recibe un primer pago y el resto cuando termina el trabajo.</p>
<h2>Cómo aumentar las probabilidades de que le aprueben</h2><ul><li>Reporte el daño pronto, con la fecha de la tormenta.</li><li>Tome fotos antes de limpiar o reparar.</li><li>Pida a un techero un informe por escrito con fotos y un estimado detallado.</li><li>Esté presente cuando venga el ajustador y, si puede, que su techero también esté.</li></ul>
<p>Siga los pasos de nuestra guía <a href="/es/reclamo-al-seguro-por-el-techo/">cómo hacer un reclamo al seguro por el techo</a>.</p>""",
 faq=[("¿Cuántos años debe tener el techo para que el seguro lo cambie?", "No hay una edad mínima. Lo que importa es que el daño venga de un evento cubierto, como granizo o viento. Pero en techos viejos muchas aseguradoras pagan menos por la depreciación, y algunas no renuevan pólizas en casas con techos muy viejos."),
      ("¿El seguro cubre un techo que gotea?", "Si la gotera es por un daño repentino cubierto, como una tormenta, suele cubrirse la reparación y a veces el daño de agua adentro. Si la gotera es por desgaste o se dejó pasar mucho tiempo, normalmente no."),
      ("¿Me suben la prima si reclamo por el techo?", "Puede pasar, sobre todo si tiene varios reclamos. Pero un reclamo por una tormenta que afectó a todo el vecindario suele pesar menos que uno por daños que solo usted tuvo. Pregunte a su agente.")]),

dict(path="/es/danos-de-tormenta-en-el-techo/", en="/storm-damage/", photo="roofsky",
 title="Daños de tormenta en el techo: qué hacer primero | Bedrock Roof",
 h1="Qué hacer si una tormenta dañó su techo",
 desc="Qué hacer después de una tormenta que dañó su techo: seguridad, fotos, lona temporal, seguro y cómo evitar a los 'storm chasers' que tocan puertas.",
 intro="Después de una tormenta fuerte, lo que haga en las primeras horas y días puede ahorrarle dinero y problemas. Siga este orden.",
 body="""<div class="callout quick"><b>Respuesta rápida:</b> Primero asegúrese de que todos estén a salvo y aléjese de cables caídos. Luego tome fotos desde el suelo, cubra cualquier abertura con una lona si es seguro, reporte el daño a su seguro y pida una inspección a un techero local con licencia. No firme nada con alguien que toca su puerta justo después de la tormenta.</div>
<h2>1. La seguridad es primero</h2><p>No se suba al techo, sobre todo si está mojado o hay tejas sueltas. Manténgase lejos de cables eléctricos caídos y llame a la compañía de luz si ve alguno. Si hay agua entrando cerca de la electricidad, apague la corriente en esa zona.</p>
<h2>2. Documente todo</h2><p>Desde el suelo y por dentro de la casa, tome fotos y videos con fecha: tejas que faltan, canaletas abolladas, ramas sobre el techo, manchas de agua en techos y paredes. Anote la fecha y la hora de la tormenta.</p>
<h2>3. Evite que el daño empeore</h2><p>Si hay un hueco o faltan tejas, una lona (<i>tarp</i>) bien sujeta mantiene fuera el agua hasta la reparación definitiva. Es mejor que lo haga un techero. Guarde los recibos, porque el seguro suele reembolsar reparaciones temporales razonables.</p>
<h2>4. Llame a su seguro</h2><p>Reporte el daño pronto. Pregunte por su deducible (en muchas zonas de huracanes y granizo es un porcentaje del valor de la casa) y por los plazos. Vea <a href="/es/reclamo-al-seguro-por-el-techo/">cómo hacer un reclamo paso a paso</a>.</p>
<h2>5. Cuidado con los "storm chasers"</h2><p>Después de una tormenta grande llegan cuadrillas de fuera del estado que tocan puertas ofreciendo techos "gratis". Algunos hacen buen trabajo, pero otros cobran un depósito y desaparecen, o dejan trabajos sin garantía. Señales de alerta:</p>
<ul><li>Le piden firmar algo ese mismo día "para apartar su lugar".</li><li>Ofrecen pagar o "perdonar" su deducible.</li><li>Piden un depósito grande en efectivo.</li><li>No tienen dirección local, licencia ni seguro que pueda verificar.</li></ul>
<p>Más detalles en <a href="/es/fraudes-de-techos/">fraudes comunes con techos</a>.</p>
<h2>6. Pida una inspección profesional</h2><p>Un techero local puede revisar el techo de cerca, tomar fotos y escribirle un estimado para su aseguradora. Muchos daños por granizo y viento no se ven desde el suelo.</p>""",
 faq=[("¿Cuánto tiempo tengo para reclamar daños de tormenta?", "Depende de la póliza y del estado. Muchas pólizas piden reportar el daño \"pronto\" y algunas fijan uno o dos años como límite. Revise su póliza y no espere."),
      ("¿Cómo sé si el viento dañó mi techo?", "Busque tejas faltantes o dobladas, pedazos de teja en el jardín, tapajuntas sueltos y manchas de agua adentro. Las tejas levantadas por el viento a veces se ven bien desde el suelo, así que una inspección es la mejor forma de saberlo."),
      ("¿Puedo pedir una inspección gratis después de una tormenta?", "Sí. Llene el formulario y elija \"Daño por tormenta\". Un techero local independiente se comunicará con usted para revisar el techo sin costo.")]),

dict(path="/es/danos-por-granizo-en-el-techo/", en="/hail-damage-roof/", photo="roofsky",
 title="Daños por granizo en el techo: cómo detectarlos | Bedrock Roof",
 h1="Cómo saber si el granizo dañó su techo",
 desc="Cómo reconocer daños por granizo en el techo, qué tamaño de granizo rompe las tejas, qué revisar desde el suelo y cómo reclamar al seguro.",
 intro="El granizo puede golpear y romper las tejas sin que haya una gotera de inmediato. Esto es lo que debe buscar y qué hacer.",
 body="""<div class="callout quick"><b>Respuesta rápida:</b> El granizo de una pulgada o más (del tamaño de una moneda de 25 centavos) puede golpear y agrietar las tejas asfálticas. Busque abolladuras en canaletas, ventilaciones y autos, gránulos de teja acumulados en las bajantes y marcas oscuras en las tejas. Como mucho daño no se ve desde el suelo, pida una inspección y repórtelo a su seguro pronto.</div>
<h2>Qué revisar desde el suelo</h2><ul>
<li>Abolladuras en canaletas, bajantes, ventilaciones de metal y aires acondicionados.</li>
<li>Muchos gránulos (como arena gruesa) saliendo de las bajantes.</li>
<li>Pedazos de teja en el suelo.</li>
<li>Daños en autos, cercas o muebles de patio: si ellos tienen golpes, el techo probablemente también.</li></ul>
<h2>Cómo se ve el daño en el techo</h2><p>En las tejas asfálticas, el granizo deja manchas oscuras donde se cayeron los gránulos, golpes blandos al tacto y grietas. Con el tiempo, el sol daña esas zonas expuestas y aparecen las goteras, a veces meses después. En techos de metal deja abolladuras; en teja de barro o concreto, piezas rotas o despostilladas.</p>
<h2>¿Qué tamaño de granizo daña un techo?</h2><table><thead><tr><th>Tamaño</th><th>Comparación</th><th>Riesgo</th></tr></thead><tbody>
<tr><td>Menos de 3/4"</td><td>Chícharo o canica</td><td>Daño raro en techos en buen estado</td></tr>
<tr><td>1"</td><td>Moneda de 25 centavos</td><td>Puede dañar tejas asfálticas</td></tr>
<tr><td>1.75"</td><td>Pelota de golf</td><td>Daño probable</td></tr>
<tr><td>2.5" o más</td><td>Pelota de tenis</td><td>Daño grave, hasta en tejas resistentes</td></tr></tbody></table>
<h2>Qué hacer después del granizo</h2><ol><li>Tome fotos con fecha de todo lo dañado.</li><li>Pida una inspección a un techero local con licencia.</li><li>Reporte el reclamo a su seguro; muchas pólizas tienen un plazo.</li><li>No firme con cuadrillas que tocan puertas antes de verificar su licencia y seguro.</li></ol>
<p>Si cambia el techo, considere tejas resistentes a impactos (Clase 4). En algunos estados, como Texas, varias aseguradoras dan descuentos por ellas. Vea <a href="/es/reclamo-al-seguro-por-el-techo/">cómo hacer un reclamo al seguro</a>.</p>""",
 faq=[("¿El seguro cubre los daños por granizo?", "La mayoría de las pólizas de casa cubren el granizo, menos el deducible. En zonas con mucho granizo, algunas pólizas tienen un deducible especial de viento y granizo que es un porcentaje del valor de la casa."),
      ("¿Puede el granizo dañar el techo sin que haya goteras?", "Sí, es muy común. Los golpes rompen la capa protectora de la teja y las goteras pueden aparecer meses después, cuando ya pasó el plazo para reclamar. Por eso conviene una inspección poco después de la tormenta."),
      ("¿Qué son las tejas Clase 4?", "Son tejas probadas para resistir impactos fuertes (norma UL 2218). Aguantan mucho mejor el granizo y algunas aseguradoras ofrecen descuentos en la prima por tenerlas.")]),

dict(path="/es/huracanes-y-su-techo/", en="/hurricane-roof-preparation/", photo="home2",
 title="Cómo preparar el techo para un huracán | Bedrock Roof",
 h1="Cómo preparar su techo para la temporada de huracanes",
 desc="Cómo preparar el techo antes de un huracán: revisión, tapajuntas, canaletas, ramas, fotos para el seguro y qué hacer después de la tormenta.",
 intro="La temporada de huracanes en el Atlántico va del 1 de junio al 30 de noviembre. Lo que haga antes puede evitar que una tormenta se convierta en un techo nuevo.",
 body="""<div class="callout quick"><b>Respuesta rápida:</b> Antes de la temporada, pida una inspección del techo, arregle tejas sueltas y tapajuntas, limpie canaletas, corte ramas que cuelgan sobre la casa y tome fotos del techo para su seguro. Tenga a mano lonas y el número de su aseguradora. Después de la tormenta, documente los daños y cubra las aberturas antes de que llueva otra vez.</div>
<h2>Antes de la temporada (abril y mayo)</h2><ul>
<li><b>Inspección del techo.</b> Un techero puede encontrar tejas levantadas, tapajuntas sueltos y madera blanda antes de que el viento los arranque.</li>
<li><b>Fotos de "antes".</b> Fotografíe el techo, el ático y las paredes. Con eso es más fácil demostrar al seguro qué causó la tormenta.</li>
<li><b>Árboles.</b> Corte las ramas que cuelgan sobre el techo. Las ramas caídas son una de las causas más comunes de daños.</li>
<li><b>Canaletas.</b> Límpielas para que el agua de las lluvias fuertes no se meta debajo de las tejas.</li>
<li><b>Revise su póliza.</b> Muchos estados de la costa tienen un deducible de huracán que es un porcentaje del valor de la casa. Sepa cuánto es antes de que llegue la tormenta.</li></ul>
<h2>Si va a cambiar el techo</h2><p>En zonas de huracanes, pregunte por tejas con alta resistencia al viento, una segunda barrera contra el agua debajo de las tejas y clavos o refuerzos que sujeten bien la base del techo al armazón. En Florida, una inspección de mitigación de viento (<i>wind mitigation</i>) puede bajar el precio del seguro. En los condados de Miami-Dade y Broward, los materiales deben tener aprobación especial para la Zona de Huracanes de Alta Velocidad (HVHZ).</p>
<h2>Cuando se acerca la tormenta</h2><ul><li>Guarde muebles de patio, macetas y todo lo que el viento pueda lanzar contra el techo.</li><li>Tenga lonas, cuerdas y bolsas de basura grandes para cubrir objetos dentro de la casa.</li><li>Guarde la póliza y los números de su aseguradora en el teléfono.</li></ul>
<h2>Después del huracán</h2><p>Cuando sea seguro salir, tome fotos de todo, cubra las aberturas con lona y reporte el daño a su seguro. Desconfíe de quien toque su puerta pidiendo un depósito o que firme ese mismo día. Lea <a href="/es/danos-de-tormenta-en-el-techo/">qué hacer si una tormenta dañó su techo</a>.</p>""",
 faq=[("¿Qué tipo de techo resiste mejor los huracanes?", "Los techos de metal con costura alzada (standing seam), la teja de concreto bien instalada y las tejas asfálticas arquitectónicas con alta clasificación de viento resisten bien. La instalación y cómo se sujeta la base del techo importan tanto como el material."),
      ("¿Qué es el deducible de huracán?", "Es un deducible especial que se aplica a daños causados por un huracán con nombre. Suele ser un porcentaje del valor asegurado de la casa, por ejemplo del 2% al 5%, en lugar de una cantidad fija."),
      ("¿Qué es una inspección de mitigación de viento?", "Es una revisión, común en Florida, que documenta cómo está construido el techo para resistir el viento. Con ese informe, las aseguradoras de Florida deben ofrecer descuentos si la casa tiene las características que reducen el riesgo.")]),

dict(path="/es/goteras-en-el-techo/", en="/roof-leak/", photo="kitchen",
 title="Goteras en el techo: qué hacer ahora mismo | Bedrock Roof",
 h1="¿Tiene una gotera en el techo? Qué hacer ahora mismo",
 desc="Qué hacer si el techo gotea: contener el agua, encontrar la causa, cuánto cuesta arreglar una gotera ($360 a $1,550 según Angi) y si lo cubre el seguro.",
 intro="Una gotera pequeña puede pudrir la madera, dañar el aislamiento y causar moho si se deja pasar. Estos son los pasos para controlarla.",
 body="""<div class="callout quick"><b>Respuesta rápida:</b> Ponga cubetas y mueva lo que se pueda mojar, haga un hoyito en una burbuja de agua del techo interior para que drene, tome fotos y llame a un techero. La mayoría de las reparaciones de goteras cuestan entre <b>$360 y $1,550</b>, según Angi.</div>
<h2>Lo que debe hacer de inmediato</h2><ol>
<li><b>Contenga el agua.</b> Ponga cubetas o toallas y aleje muebles y aparatos electrónicos.</li>
<li><b>Revise la electricidad.</b> Si el agua está cerca de lámparas o enchufes, apague el interruptor de esa zona.</li>
<li><b>Libere el agua acumulada.</b> Si el techo interior tiene una burbuja de agua, un hoyito con un desarmador deja salir el agua de forma controlada y evita que se caiga un pedazo grande.</li>
<li><b>Tome fotos</b> del daño adentro y, desde el suelo, del techo.</li>
<li><b>Llame a un techero.</b> Si está lloviendo mucho, pida que cubran la zona con lona hasta poder repararla.</li></ol>
<h2>Las causas más comunes</h2><ul>
<li>Tapajuntas (<i>flashing</i>) dañados alrededor de chimeneas, tragaluces y paredes.</li>
<li>Botas de goma agrietadas alrededor de los tubos de ventilación (de las goteras pequeñas más comunes).</li>
<li>Tejas faltantes o rotas después de viento o granizo.</li>
<li>Canaletas tapadas que hacen que el agua se regrese debajo de las tejas.</li>
<li>En climas fríos, presas de hielo en los aleros.</li>
<li>En techos planos, agua estancada y uniones abiertas en la membrana.</li></ul>
<h2>¿Lo cubre el seguro?</h2><p>Si la gotera viene de un daño repentino, como una tormenta o un árbol caído, el seguro suele cubrir la reparación y a veces el daño de agua adentro, menos el deducible. Las goteras por desgaste o por falta de mantenimiento normalmente no se cubren. Vea <a href="/es/seguro-cubre-techo-nuevo/">qué cubre el seguro</a>.</p>
<h2>¿Reparar o cambiar?</h2><p>Una gotera aislada en un techo en buen estado casi siempre se repara. Si hay varias goteras, el techo es viejo o la madera está blanda en varias partes, pida también un precio de techo nuevo. Vea <a href="/es/costo-de-reparacion-de-techo/">cuánto cuesta reparar un techo</a>.</p>""",
 faq=[("¿Puedo arreglar una gotera yo mismo?", "Puede contener el agua y poner una lona desde una escalera segura, pero subir al techo es peligroso. La reparación definitiva de tapajuntas o tejas la debe hacer un techero, sobre todo si quiere reclamar al seguro."),
      ("¿Por qué gotea mi techo solo cuando llueve fuerte?", "Suele ser agua impulsada por el viento que entra por tapajuntas débiles o tejas levantadas, o canaletas que se desbordan. Un techero puede encontrar el punto exacto."),
      ("¿Qué tan rápido debo arreglar una gotera?", "Lo antes posible. En pocos días el agua puede dañar el aislamiento y el techo interior, y en una o dos semanas puede aparecer moho.")]),

dict(path="/es/fraudes-de-techos/", en="/roofing-scams/", photo="crew1",
 title="Fraudes de techos: señales de alerta | Bedrock Roof",
 h1="Fraudes con techos: cómo reconocerlos y protegerse",
 desc="Los fraudes de techos más comunes después de tormentas: depósitos grandes, 'perdonar' el deducible, contratos firmados en la puerta. Cómo protegerse.",
 intro="La mayoría de los techeros son honestos, pero después de una tormenta llegan estafadores. Estas son las trampas más comunes.",
 body="""<div class="callout quick"><b>Respuesta rápida:</b> Desconfíe de quien toca su puerta justo después de una tormenta, pide un depósito grande en efectivo, ofrece pagar su deducible, lo presiona para firmar ese mismo día o no puede mostrar una licencia, un seguro y una dirección local. Pida siempre un contrato por escrito y verifique al contratista antes de pagar.</div>
<h2>Las estafas más comunes</h2><ul>
<li><b>El "storm chaser".</b> Cuadrillas que siguen las tormentas de estado en estado, cobran un depósito y desaparecen, o hacen un trabajo rápido sin garantía que nadie va a respaldar.</li>
<li><b>"Le cubrimos el deducible".</b> Ofrecer pagar o perdonar su deducible es un fraude contra la aseguradora, y en estados como Texas y Florida es ilegal. Si un contratista lo ofrece, ¿qué otras reglas no respeta?</li>
<li><b>Daños inventados.</b> Alguien sube al techo sin que usted lo vea y "encuentra" daños, o incluso los causa. Pida siempre fotos y, si puede, una segunda opinión.</li>
<li><b>Firmar "solo para la inspección".</b> Algunos papeles que le piden firmar en la puerta son en realidad contratos o una cesión de beneficios (<i>assignment of benefits</i>) que le quita el control de su reclamo.</li>
<li><b>Depósito grande por adelantado.</b> Un depósito razonable cubre materiales. Pagar todo o casi todo antes de empezar es un riesgo.</li>
<li><b>El precio que cambia.</b> Una cotización muy baja que después crece con "sorpresas". Pida que todo esté detallado por escrito.</li></ul>
<h2>Cómo protegerse</h2><ul>
<li>Verifique la licencia del contratista en su estado (en Texas no hay licencia estatal, así que pida referencias locales y prueba de seguro).</li>
<li>Pida su certificado de seguro de responsabilidad civil y de compensación laboral.</li>
<li>Busque reseñas y una dirección física local.</li>
<li>No firme nada el mismo día bajo presión. Tiene derecho a pensarlo.</li>
<li>En muchos estados tiene un plazo para cancelar contratos firmados en su casa; pregunte cuál aplica.</li>
<li>Pague con cheque o tarjeta, nunca todo en efectivo, y pida recibos.</li></ul>
<p>Lea también <a href="/es/como-elegir-un-techero/">cómo elegir un buen techero</a>.</p>""",
 faq=[("¿Es normal que un techero pida depósito?", "Sí, muchos piden un depósito para comprar materiales, a menudo entre el 10% y un tercio del total. Desconfíe si le piden todo o casi todo por adelantado, o solo en efectivo."),
      ("¿Qué hago si ya firmé con alguien que me parece sospechoso?", "Lea el contrato para ver si tiene un plazo para cancelar, que en muchos estados es de tres días hábiles para contratos firmados en su casa. Cancele por escrito y guarde una copia. Si cree que fue víctima de fraude, avise a su aseguradora y a la oficina del fiscal general de su estado."),
      ("¿Cómo sé si un techero es de confianza?", "Que tenga licencia (donde se exige), seguro, dirección local, reseñas reales y que le dé un contrato detallado por escrito sin presionarlo.")]),

dict(path="/es/como-elegir-un-techero/", en="/choosing-a-roofer/", photo="crew3",
 title="Cómo elegir un buen techero: 7 preguntas | Bedrock Roof",
 h1="Cómo elegir un buen techero (y qué preguntarle)",
 desc="Cómo elegir una compañía de techos confiable: licencia, seguro, garantías, contrato por escrito y las preguntas que debe hacerle a cualquier techero.",
 intro="Un techo bien instalado puede durar décadas; uno mal instalado le dará problemas en pocos años. Así se elige bien.",
 body="""<div class="callout quick"><b>Respuesta rápida:</b> Elija un techero con licencia (donde su estado la exige), seguro de responsabilidad civil y de compensación laboral, dirección local y buenas reseñas. Pida al menos dos cotizaciones por escrito con el mismo alcance, compare garantías y nunca pague todo por adelantado.</div>
<h2>7 preguntas para cualquier techero</h2><ol>
<li><b>¿Tiene licencia y cuál es el número?</b> Verifíquelo en la página del estado o de su ciudad.</li>
<li><b>¿Tiene seguro?</b> Pida el certificado de responsabilidad civil y de compensación laboral (<i>workers' comp</i>). Si un trabajador se lastima en su casa y no hay seguro, el problema puede ser suyo.</li>
<li><b>¿Quién hará el trabajo?</b> ¿Sus propios empleados o subcontratistas? ¿Quién estará a cargo en la obra?</li>
<li><b>¿Qué incluye la cotización?</b> Quitar el techo viejo, membrana, tapajuntas, ventilación, borde de goteo, permisos, limpieza y retiro de escombros.</li>
<li><b>¿Cómo cobran la madera dañada?</b> Casi siempre es por hoja. Pida el precio por escrito.</li>
<li><b>¿Qué garantías dan?</b> La del fabricante cubre el material; la del contratista cubre la instalación. Pida ambas por escrito.</li>
<li><b>¿Quién saca el permiso?</b> Debe hacerlo el contratista, a su nombre, antes de empezar.</li></ol>
<h2>Señales de que es un buen contratista</h2><ul><li>Le da una cotización detallada y le explica las opciones sin presionarlo.</li><li>Tiene referencias recientes en su zona.</li><li>Pide un depósito razonable, no todo el dinero por adelantado.</li><li>Le da un contrato con fechas, materiales, precio y forma de pago.</li></ul>
<h2>Si prefiere hablar en español</h2><p>Muchos techeros y cuadrillas en EE. UU. hablan español. Al pedir su cotización, indique que prefiere hablar en español. Aun así, lea con cuidado el contrato; si está solo en inglés, pida que le expliquen cada parte o que se lo den traducido antes de firmar.</p>
<p>Lea también <a href="/es/fraudes-de-techos/">fraudes comunes con techos</a>.</p>""",
 faq=[("¿Cuántas cotizaciones debo pedir?", "Por lo menos dos o tres para un techo completo. Para una reparación pequeña, una cotización de un techero confiable puede ser suficiente."),
      ("¿Debo elegir la cotización más barata?", "No necesariamente. Compare qué incluye cada una, los materiales, la garantía y la reputación del contratista. Una cotización mucho más baja que las demás suele dejar cosas fuera."),
      ("¿Qué pasa si el techero no tiene seguro?", "Si un trabajador se lastima o daña su propiedad, usted podría tener que responder. Pida siempre el certificado de seguro y verifique que esté vigente.")]),

dict(path="/es/senales-de-que-necesita-techo-nuevo/", en="/signs-you-need-a-new-roof/", photo="shingles",
 title="9 señales de que necesita un techo nuevo | Bedrock Roof",
 h1="9 señales de que su techo necesita cambiarse",
 desc="Señales de que necesita un techo nuevo: edad, tejas curvadas o faltantes, gránulos en las canaletas, goteras, techo hundido y luz en el ático.",
 intro="Algunos problemas se arreglan con una reparación. Otros indican que el techo llegó al final de su vida. Así se distinguen.",
 body="""<div class="callout quick"><b>Respuesta rápida:</b> Piense en cambiar el techo si tiene más de 20 años (tejas asfálticas), si las tejas están curvadas, agrietadas o faltan en varias partes, si hay muchos gránulos en las canaletas, goteras repetidas, partes hundidas o luz entrando al ático.</div>
<h2>Las señales</h2><ol>
<li><b>La edad.</b> Las tejas asfálticas suelen durar de 15 a 30 años, según el clima y la calidad. El metal y la teja duran mucho más.</li>
<li><b>Tejas curvadas o abombadas.</b> Señal de desgaste por calor o mala ventilación del ático.</li>
<li><b>Tejas faltantes o agrietadas</b> en varias zonas, no solo en una.</li>
<li><b>Gránulos en las canaletas.</b> Cuando la teja pierde su capa de gránulos, el sol la desgasta más rápido.</li>
<li><b>Goteras que vuelven</b> aunque ya se repararon.</li>
<li><b>Manchas de agua</b> en los techos interiores o en el ático.</li>
<li><b>Partes hundidas.</b> Puede indicar madera podrida o problemas de estructura. Llame pronto a un techero.</li>
<li><b>Luz que entra al ático</b> a través de las tablas del techo.</li>
<li><b>Musgo o algas en exceso.</b> Las manchas negras suelen ser algas y no siempre son graves, pero el musgo retiene humedad y levanta las tejas.</li></ol>
<h2>¿Reparar o cambiar?</h2><p>Si el problema está en una sola zona y el techo es relativamente nuevo, una reparación suele bastar. Si hay varias señales a la vez o el techo ya es viejo, pida un precio de techo nuevo para comparar. Vea <a href="/es/costo-de-techo-nuevo/">cuánto cuesta un techo nuevo</a>.</p>
<h2>¿Vende su casa o renueva el seguro?</h2><p>Un techo viejo puede complicar la venta de una casa y, en estados como Florida, algunas aseguradoras no renuevan o cobran más por techos de cierta edad. Una inspección le dice cuántos años de vida le quedan.</p>""",
 faq=[("¿Cuántos años dura un techo de tejas asfálticas?", "Normalmente de 15 a 30 años. En climas muy calientes o con mucho granizo puede durar menos; con buena ventilación y mantenimiento, más."),
      ("¿Las manchas negras en el techo son daño?", "Casi siempre son algas. No dañan el techo de inmediato, pero se ven mal. Las tejas resistentes a algas las evitan. El musgo, en cambio, sí puede levantar las tejas."),
      ("¿Puedo poner tejas nuevas encima de las viejas?", "Algunos códigos permiten una segunda capa, pero no se puede revisar la madera de abajo, el techo pesa más y algunas garantías no lo cubren. La mayoría de los techeros recomienda quitar el techo viejo.")]),

dict(path="/es/financiamiento-de-techos/", en="/roof-financing/", photo="couple",
 title="Financiamiento para techo nuevo: opciones y consejos | Bedrock Roof",
 h1="Cómo pagar un techo nuevo: opciones de financiamiento",
 desc="Opciones para financiar un techo nuevo: planes del contratista, préstamos personales, línea de crédito con garantía hipotecaria (HELOC) y programas locales. Qué revisar.",
 intro="Un techo nuevo es un gasto grande. Estas son las formas más comunes de pagarlo y lo que debe revisar antes de firmar.",
 body="""<div class="callout quick"><b>Respuesta rápida:</b> Las opciones más comunes son el financiamiento que ofrece el contratista (a través de un banco o financiera), un préstamo personal, una línea de crédito con garantía hipotecaria (HELOC) o un préstamo sobre el valor de la casa. Compare siempre la tasa (APR), el plazo y el costo total por escrito.</div>
<h2>Opciones para pagar el techo</h2><ul>
<li><b>Financiamiento del contratista.</b> Muchas compañías de techos ofrecen planes de pago a través de financieras. Es rápido, pero lea las condiciones: algunas promociones de "0% de interés" cobran todo el interés acumulado si no paga el total a tiempo.</li>
<li><b>Préstamo personal.</b> No usa su casa como garantía. La tasa depende de su crédito.</li>
<li><b>HELOC o préstamo sobre el valor de la casa.</b> Suelen tener tasas más bajas porque la casa es la garantía, pero si no paga, arriesga su casa.</li>
<li><b>Tarjeta de crédito.</b> Útil para reparaciones pequeñas; para un techo completo, el interés suele ser muy alto.</li>
<li><b>Programas locales.</b> Algunas ciudades, condados y estados tienen ayudas o préstamos para reparaciones de vivienda, sobre todo para personas mayores o de bajos ingresos. Pregunte en la oficina de vivienda de su ciudad.</li></ul>
<h2>Qué revisar antes de firmar</h2><ul><li>La tasa anual (APR) y si es fija o variable.</li><li>El plazo y el pago mensual.</li><li>El costo total, sumando todos los pagos.</li><li>Cargos por pagar antes de tiempo.</li><li>Las reglas de cualquier promoción.</li></ul>
<h2>Si el seguro paga parte</h2><p>Si el daño es por una tormenta cubierta, el seguro puede pagar buena parte del techo menos su deducible. Vea <a href="/es/seguro-cubre-techo-nuevo/">cuándo el seguro paga un techo nuevo</a>.</p>""",
 faq=[("¿Puedo financiar un techo con mal crédito?", "A veces sí, a través de algunas financieras o programas locales, pero la tasa suele ser más alta. Compare varias ofertas y lea el costo total antes de firmar."),
      ("¿Los techeros ofrecen planes de pago?", "Muchos sí, a través de financieras. Pregunte por la tasa, el plazo y el costo total, y compárelo con su banco o cooperativa de crédito."),
      ("¿Existe ayuda del gobierno para cambiar el techo?", "Algunos programas locales y estatales ayudan con reparaciones de vivienda, sobre todo a personas mayores o de bajos ingresos. Consulte con la oficina de vivienda de su ciudad o condado.")]),

dict(path="/es/techos-comerciales/", en="/commercial-roofing/", photo="metal", com=True,
 title="Techos comerciales: reparación y cambio | Bedrock Roof",
 h1="Techos comerciales: reparación, recubrimientos y reemplazo",
 desc="Techos comerciales y planos (TPO, EPDM, PVC, metal, betún modificado): opciones, recubrimientos vs. reemplazo, mantenimiento y cotizaciones gratis.",
 intro="Para dueños de negocios, bodegas, edificios de apartamentos e iglesias. Lo que debe saber sobre techos planos y comerciales.",
 body="""<div class="callout quick"><b>Respuesta rápida:</b> La mayoría de los edificios comerciales tienen techos planos o de poca pendiente con membranas como TPO, EPDM (hule), PVC o betún modificado, o techos de metal. Según el estado del techo, puede convenir una reparación, un recubrimiento (<i>coating</i>) que alarga su vida, o un reemplazo completo.</div>
<h2>Tipos de techos comerciales</h2><table><thead><tr><th>Sistema</th><th>A tener en cuenta</th></tr></thead><tbody>
<tr><td>TPO</td><td>Membrana blanca que refleja el sol. Muy común en edificios nuevos y bodegas.</td></tr>
<tr><td>EPDM (hule)</td><td>Membrana de caucho, generalmente negra. Duradera y fácil de reparar.</td></tr>
<tr><td>PVC</td><td>Resiste químicos y grasa; buena opción para restaurantes.</td></tr>
<tr><td>Betún modificado</td><td>Capas asfálticas; común en edificios más viejos y techos con mucho tránsito.</td></tr>
<tr><td>Metal</td><td>Muy usado en bodegas, naves industriales e iglesias. Dura décadas.</td></tr>
<tr><td>Espuma (SPF)</td><td>Espuma aislante rociada con recubrimiento; común en Arizona y Texas.</td></tr></tbody></table>
<h2>¿Recubrir o reemplazar?</h2><p>Un recubrimiento de silicona o acrílico puede alargar varios años la vida de un techo que todavía está seco por dentro y en buen estado general. Si el aislamiento está mojado, hay mucha agua estancada o la membrana está muy dañada, normalmente conviene reemplazarlo. Un techero comercial puede hacer pruebas de humedad para saberlo.</p>
<h2>Mantenimiento</h2><ul><li>Inspecciones dos veces al año y después de tormentas fuertes.</li><li>Mantener limpios los desagües y canales.</li><li>Revisar uniones, bordes y alrededor de los equipos de aire acondicionado.</li><li>Arreglar los charcos que duran más de 48 horas.</li></ul>
<h2>Para administradores, HOA y dueños de varios edificios</h2><p>Podemos ponerlo en contacto con techeros comerciales independientes para una reparación, un plan de mantenimiento o un reemplazo completo. Elija "Comercial" o "Apartamentos / HOA" en el formulario.</p>""",
 faq=[("¿Cuánto dura un techo comercial?", "Depende del sistema y del mantenimiento: muchas membranas de TPO y EPDM duran de 15 a 30 años, y los techos de metal pueden durar más de 40."),
      ("¿El agua estancada en un techo plano es un problema?", "Un poco de agua que se seca en uno o dos días es normal. Si dura más de 48 horas, acelera el desgaste y puede causar goteras; un techero puede mejorar el desagüe."),
      ("¿Atienden edificios de apartamentos e iglesias?", "Sí. Conectamos a dueños y administradores de bodegas, oficinas, locales comerciales, apartamentos, HOA, iglesias y escuelas con techeros comerciales.")]),

dict(path="/es/inspeccion-de-techo-gratis/", en="/free-roof-inspection/", photo="crew2",
 title="Inspección de techo gratis | Bedrock Roof",
 h1="Pida una inspección de techo gratis",
 desc="Pida una inspección de techo gratis con un techero local independiente: qué revisan, cuánto dura, cuándo pedirla y qué hacer con el resultado.",
 intro="Una inspección le dice en qué estado está su techo, cuántos años le quedan y si tiene daños de tormenta que el seguro podría pagar.",
 body="""<div class="callout quick"><b>Respuesta rápida:</b> Una inspección de techo revisa las tejas o la membrana, los tapajuntas, la ventilación, las canaletas y el ático. A través de Bedrock Roof es gratis y no lo obliga a nada: un techero local independiente se comunica con usted para hacer la cita.</div>
<h2>Qué revisa el techero</h2><ul><li>Tejas faltantes, curvadas, agrietadas o golpeadas por granizo.</li><li>Tapajuntas alrededor de chimeneas, tragaluces y paredes.</li><li>Botas de los tubos de ventilación.</li><li>Canaletas y bajantes.</li><li>El ático: manchas de agua, ventilación, aislamiento y madera blanda.</li><li>En techos planos: uniones, desagües y agua estancada.</li></ul>
<h2>Cuándo pedir una inspección</h2><ul><li>Después de una tormenta fuerte, granizo o huracán.</li><li>Si ve manchas de agua o una gotera.</li><li>Antes de comprar o vender una casa.</li><li>Si su aseguradora le pide información sobre el techo para renovar la póliza.</li><li>Cada dos o tres años en un techo de más de 15 años.</li></ul>
<h2>Qué recibe</h2><p>Lo ideal es que el techero le explique lo que encontró con fotos y, si hace falta trabajo, le dé una cotización por escrito. Usted decide si contrata o no, sin compromiso. Si el daño es por una tormenta, el informe con fotos le sirve para su reclamo al seguro.</p>
<h2>Cómo funciona</h2><ol><li>Llene el formulario con su código postal, nombre y teléfono.</li><li>Un techero local independiente lo llama o le envía un mensaje para hacer la cita.</li><li>Recibe el resultado y, si hace falta, una cotización por escrito.</li></ol>""",
 faq=[("¿De verdad es gratis la inspección?", "Sí. Usted no le paga nada a Bedrock Roof y los techeros de nuestra red ofrecen la inspección sin costo. Usted decide después si contrata algún trabajo."),
      ("¿Cuánto dura una inspección de techo?", "Normalmente entre 30 minutos y una hora, según el tamaño del techo y si hay que revisar el ático."),
      ("¿Tengo que estar en casa?", "Es mejor que esté, sobre todo si el techero necesita entrar al ático o a ver manchas adentro, y para que le explique lo que encontró.")]),
]
