"""SEO fase 6 (09-12-2026): 26 fichas Tixol más con contenido ampliado (intro, usos,
pasos, datos y preguntas frecuentes) en src/data/fichas-ampliadas.json.

Fuente: Fichas técnicas/plantilla/contenido/<ficha>.json (versión revisada). Se deja
FUERA todo lo marcado como duda en revision/<ficha>.json. Lo más delicado:
- Flexistop y Flexistop Eco: nada de agua potable (no hay certificado), ni la
  proporción de mezcla, ni la «vida útil de 10 años», ni la clase A5.
- Óptima 3F y Agua Mate 3F: el certificado alimentario SÍ existe (2025).
- Nada de reclamos biocidas ni de salud.
Fichas descartadas por datos contradictorios o incompletos: Ecosil Fondo (ficha
copiada de la pintura), Aceite de Tung (copiada de otro aceite), Hidro Finish PU 2C,
Pintura Barrier (clase de transpirabilidad), Thermo Corcho Natural (datos
térmicos), Crema PU Floor (mezcla), HidroMat Eco (igual que la P900), Aceite de
Teca (¿al agua o al disolvente?), Cal en pasta Enlucir (falta el uso como enlucido).

Además corrige el «certificado de potabilidad» de Flexistop y Flexistop Eco en
products.json (texto visible y descripción para Google).

Uso: python3 -I scripts/seo-fase6.py src/data/fichas-ampliadas.json src/data/products.json
Falla si alguna ficha ya está ampliada (no se pisa nada).
"""
import json, sys

F = {}

F["tixol-ecosil-pintura-al-silicato"] = {
 "intro": "Tixol Ecosil Pintura al Silicato es una pintura mineral para fachadas de silicato potásico y ligantes acrílicos, conforme a la norma DIN 18363 (pintura de silicato en dispersión). Se integra con el soporte mineral en lugar de formar una capa, por eso no desconcha, es muy transpirable y dura mucho. Es la pintura indicada para restaurar edificios antiguos y centros históricos. No lleva biocidas.",
 "usos": ["Fachadas de piedra, cemento y revocos de cal.", "Restauración de edificios antiguos de muros gruesos y centros históricos.", "Superficies ya pintadas, sin puente de unión.", "Interior y exterior."],
 "pasos": ["Esperar a que el mortero de cemento nuevo haya fraguado (30 días como mínimo) y eliminar eflorescencias y restos mal adheridos.", "Para que la pintura «petrifique» y sea totalmente transpirable, aplicarla sobre soporte mineral sin pinturas antiguas; matizar las superficies brillantes.", "Proteger vidrio, aluminio, piedra pulida y madera: el silicato los ataca.", "En soportes muy absorbentes, dar una mano de Tixol Ecosil Fondo al Silicato y, 24 horas después, 2-3 manos de pintura.", "Diluir con un 10-20 % de agua a brocha o rodillo y esperar al menos 12 horas entre manos. No aplicar por debajo de 8 °C, con humedad relativa superior al 80 % ni en paredes al sol."],
 "datos": [["Naturaleza", "Silicato potásico y ligantes acrílicos"], ["Norma", "DIN 18363, apartado 2.4.1"], ["Acabado", "Mate absoluto, tonos pastel"], ["Rendimiento", "6-8 m²/l por mano"], ["Seco al tacto", "2 horas"], ["Repintado", "Mínimo 12 horas"], ["COV", "0 g/l"]],
 "faq": [
  {"q": "¿Qué ventaja tiene la pintura al silicato frente a la acrílica?", "a": "Se integra con el soporte mineral en lugar de formar una película: no desconcha, deja transpirar la pared y se ensucia poco. Por eso dura mucho más en fachadas."},
  {"q": "¿Se puede pintar al silicato sobre una fachada ya pintada?", "a": "Sí, Ecosil adhiere sobre superficies pintadas bien adheridas. Para que sea totalmente transpirable hay que aplicarla sobre soporte mineral, sin pinturas antiguas."},
  {"q": "¿Qué hay que proteger antes de pintar?", "a": "El vidrio, el aluminio, la piedra pulida y la madera, porque el silicato los ataca y deja marcas."}]}

F["tixol-nature-protect"] = {
 "intro": "Tixol Nature Protect es un sellador hidrofugante acrílico-polisiloxano para proteger los acabados de cal y arcilla Nature Wall y Nature Arcilla sin cambiar su aspecto. Penetra en el soporte y lo consolida, repele el agua y evita el manchado superficial, sin crear película: la pared sigue transpirando. Es al agua y no huele.",
 "usos": ["Protección de acabados Tixol Nature Wall y Nature Arcilla.", "Cualquier superficie porosa que necesite una protección natural, sin película.", "Interior y exterior."],
 "pasos": ["Dejar el soporte totalmente seco, sin polvo ni grasa.", "Sobre soportes poco consistentes, aplicar antes Tixol Endurecedor de Fondos o Tixol Ecosil Fondo al Silicato.", "Batir bien: viene listo al uso.", "Aplicar por saturación a rodillo, brocha o pistola, sin sobrecargas ni descuelgues.", "Hacer siempre una prueba previa: en algunos tonos puede avivar ligeramente el color."],
 "datos": [["Composición", "Acrílico-polisiloxano al agua"], ["Aspecto", "Líquido lechoso"], ["Acabado", "Invisible, sin película"], ["Rendimiento", "150-200 g/m² por capa"], ["Limpieza", "Con agua"], ["Almacenamiento", "1 año en envase cerrado"]],
 "faq": [
  {"q": "¿Cambia el aspecto de la cal o la arcilla?", "a": "No crea película y está pensado para no alterar el acabado, aunque en algunos tonos puede avivar un poco el color. Conviene hacer una prueba antes."},
  {"q": "¿Sirve en exterior?", "a": "Sí, protege del agua y del manchado en interior y exterior."},
  {"q": "¿Deja transpirar la pared?", "a": "Sí. Es muy transpirable, que es lo que necesitan los acabados de cal y arcilla."}]}

F["puente-de-union-taking"] = {
 "intro": "Tixol Puente de Unión Taking es una resina acrílica al agua con pegajosidad (tack) que resuelve el agarre de revestimientos, yesos y morteros sobre superficies minerales lisas. Mantiene la pegajosidad durante al menos 48 horas, así que da margen para aplicar la capa siguiente. Es impermeable, flexible y viene listo al uso.",
 "usos": ["Superficies minerales lisas que se van a revestir con yeso, mortero o revestimientos.", "Soportes de difícil anclaje.", "Fondo de adherencia antes de impermeabilizantes y revestimientos acrílicos."],
 "pasos": ["Dejar el soporte seco, duro y limpio, sin polvo, grasa ni humedad.", "Remover hasta que quede homogéneo y aplicar sin diluir con brocha, rodillo o pistola.", "Formar una membrana continua y uniforme.", "Aplicar el revestimiento, yeso o mortero mientras el puente conserva la pegajosidad: hasta 48 horas."],
 "datos": [["Resina", "Acrílica al agua"], ["Color", "Amarillo"], ["Rendimiento", "200 ml/m² (no absorbente) - 400 ml/m² (absorbente)"], ["Seco al tacto", "20-40 minutos a 20 °C"], ["Pegajosidad", "Al menos 48 horas"], ["Envases", "0,75 l, 5 l y 20 l"]],
 "faq": [
  {"q": "¿Cuánto tiempo tengo para aplicar el mortero encima?", "a": "Mantiene la pegajosidad al menos 48 horas: el revestimiento se aplica dentro de ese plazo."},
  {"q": "¿Qué diferencia hay con el Puente Unión Rugoso?", "a": "El Taking agarra por pegajosidad; el Rugoso lleva árido de cuarzo y crea una superficie áspera. Los dos sirven para soportes lisos; el Rugoso es el habitual para revestir azulejo."},
  {"q": "¿Hay que diluirlo?", "a": "No. Se aplica tal cual, después de removerlo."}]}

F["aquaprim"] = {
 "intro": "Tixol Aquaprim es una imprimación al agua muy opacificante que regula la absorción del soporte antes de masillar, pintar, empapelar o colocar revestimientos murales. Se aplica en una sola mano sobre yeso, pladur, pinturas antiguas, madera e incluso soportes alcalinos, y deja la superficie blanca y uniforme para el acabado.",
 "usos": ["Imprimación de techos y paredes de yeso y cartón yeso.", "Pinturas antiguas, madera y soportes alcalinos.", "Antes de papel pintado o revestimientos murales: es compatible con sus colas."],
 "pasos": ["Dejar el soporte limpio, seco y sin polvo.", "Diluir con agua: 5-10 % sobre fondos no porosos y 10-15 % sobre fondos porosos (yeso, madera blanda).", "Aplicar una sola mano con brocha, rodillo o airless.", "Esperar 3-6 horas antes de pintar encima."],
 "datos": [["Resina", "Copolímeros acrílicos"], ["Color y aspecto", "Blanco mate"], ["Rendimiento", "6-9 m²/l"], ["Seco al tacto", "30 minutos"], ["Repintado", "3-6 horas"], ["COV", "< 25 g/l (cat. A/a)"], ["Envase", "15 l"]],
 "faq": [
  {"q": "¿Cuántas manos hay que dar?", "a": "Una sola. Es muy opacificante y deja el soporte cubierto y uniforme."},
  {"q": "¿Sirve antes de empapelar?", "a": "Sí, es compatible con las colas del papel pintado y de los revestimientos murales."},
  {"q": "¿Se puede teñir?", "a": "Sí, con tintes universales, un 5 % como máximo."}]}

F["flexistop"] = {
 "intro": "Tixol Flexistop es una membrana impermeable flexible de dos componentes, cemento de fraguado rápido y emulsión impermeabilizante, para suelos y muros con filtraciones o humedades importantes. Se aplica con brocha, rodillo o llana, en vertical y horizontal, y se puede recubrir a las 2-3 horas. Es de color blanco.",
 "usos": ["Superficies con filtraciones importantes y fisuras capilares.", "Baños que se van a alicatar.", "Piscinas, cisternas subterráneas y fosos de ascensor.", "Tejados invertidos y depósitos de aguas grises."],
 "pasos": ["Alisar y nivelar los soportes irregulares con mortero o masilla de cemento; la superficie debe quedar limpia, dura y seca.", "Mezclar los dos componentes con batidora eléctrica lenta durante 4-5 minutos hasta que queden homogéneos. Preparar solo lo que se vaya a usar en unos 30 minutos.", "Aplicar al menos dos capas, con malla de fibra entre ellas, esperando 2-3 horas entre capas.", "No aplicar con lluvia ni por debajo de 5 °C.", "En superficies que vayan a estar sumergidas, esperar 28 días antes de llenar de agua."],
 "datos": [["Composición", "Cemento y resina en emulsión"], ["Consumo", "2 kg/m² sin malla; 2,5-3 kg/m² con malla"], ["Vida de la mezcla", "45 minutos"], ["Capa siguiente", "A las 2-3 horas"], ["Curado total", "28 días"], ["Color", "Blanco"], ["Envases", "Kits de 21 kg y 7 kg"]],
 "faq": [
  {"q": "¿Se puede alicatar encima?", "a": "Sí. Está pensado para impermeabilizar baños y otras superficies antes de colocar azulejo."},
  {"q": "¿Cuándo se puede llenar una piscina o un depósito?", "a": "Hay que esperar al curado total: 28 días."},
  {"q": "¿Hace falta malla?", "a": "Se recomiendan dos capas con malla de fibra entre ellas. Con malla, el consumo sube a 2,5-3 kg/m²."}]}

F["tixol-flexistop-eco"] = {
 "intro": "Tixol Flexistop Eco es un mortero hidráulico de reparación y membrana impermeabilizante a base de cemento blanco con resinas especiales, fibras y aditivos. Rellena hasta 1 cm por capa y resiste la presión negativa, así que sirve también para impermeabilizar desde dentro muros enterrados y sótanos.",
 "usos": ["Muros enterrados y sótanos, incluso con presión negativa.", "Terrazas antes de embaldosar.", "Reparación e impermeabilización de piscinas.", "Baños antes de alicatar."],
 "pasos": ["El soporte debe ser mineral (piedra, ladrillo, mortero de cemento o de cal), sano y sin pinturas, eflorescencias, polvo ni grasa.", "Humedecer el soporte antes de aplicar.", "Amasar el polvo con un 20-25 % de agua, según la herramienta.", "Aplicar dos manos cruzadas, una vertical y otra horizontal, de al menos 1 kg/m² cada una, dejando al menos 6 horas entre ellas a 20 °C.", "En zonas críticas o con riesgo de fisuras, colocar malla de fibra. Aplicar entre 5 °C y 35 °C, sin sol directo ni viento fuerte."],
 "datos": [["Base", "Cemento blanco con resinas y fibras"], ["Consumo", "2 kg/m² sin malla; 2,5-3 kg/m² con malla"], ["Relleno", "Hasta 1 cm por capa"], ["Adherencia sobre hormigón", "Aprox. 1,6 MPa"], ["Reacción al fuego", "Euroclase A1"], ["Curado total", "28 días"], ["Envases", "Cubos de 15 kg y 5 kg"]],
 "faq": [
  {"q": "¿Sirve para impermeabilizar un sótano desde dentro?", "a": "Sí. Resiste la presión negativa, que es la del agua que empuja desde el terreno hacia el interior."},
  {"q": "¿Qué diferencia hay con Flexistop?", "a": "Flexistop es una membrana bicomponente (polvo y líquido); Flexistop Eco es un mortero en polvo que solo se amasa con agua y además rellena hasta 1 cm por capa."},
  {"q": "¿Cuándo se puede llenar una piscina?", "a": "A los 28 días, con el curado total."}]}

F["convertidor-de-oxido"] = {
 "intro": "Tixol Convertidor de Óxido es un polímero quelante al agua que transforma el óxido del hierro y el acero en una capa inerte, negra y sellada, que frena la oxidación. Se aplica sobre el metal ya lijado y deja la superficie lista para pintar a las 24 horas. No es inflamable y está formulado también para ambiente marino.",
 "usos": ["Mantenimiento industrial y estructuras metálicas.", "Náutica y ambiente marino.", "Acero corten y pavonados decorativos.", "Renovación de rejas, barandillas y cualquier acero oxidado."],
 "pasos": ["Eliminar grasa, pinturas antiguas y el óxido suelto lijando o con medios mecánicos: sobre capas gruesas de óxido no actúa en profundidad.", "En ambiente salino, enjuagar antes con agua dulce.", "Aplicar sin diluir, entre 5 °C y 35 °C, una o dos capas generosas con brocha, rodillo o pistola hasta cubrir todo el metal.", "Dejar 2-3 horas entre capas.", "Pasadas 24 horas, pintar con epoxi, poliuretano o esmalte: el convertidor no sustituye a la pintura."],
 "datos": [["Base", "Polímero quelante al agua"], ["Rendimiento", "100-150 g/m²"], ["Entre capas", "2-3 horas"], ["Repintado", "A las 24 horas"], ["Aspecto", "Blanco lechoso; seca en negro"], ["Inflamabilidad", "No inflamable"], ["Envases", "250 ml, 500 ml y 2,5 l"]],
 "faq": [
  {"q": "¿Qué hace un convertidor de óxido?", "a": "Reacciona con el óxido y lo convierte en una capa estable y negra que frena la corrosión y sirve de base para pintar."},
  {"q": "¿Hay que quitar todo el óxido antes?", "a": "Hay que quitar el óxido suelto y las capas gruesas lijando; el convertidor actúa sobre el óxido que queda bien adherido."},
  {"q": "¿Se puede dejar sin pintar?", "a": "No. A las 24 horas hay que recubrirlo con pintura epoxi, de poliuretano o esmalte."},
  {"q": "¿Sirve en barcos o cerca del mar?", "a": "Sí, está formulado para ambiente marino. Antes hay que lavar con agua dulce para eliminar la sal."}]}

F["tixol-w-barrier"] = {
 "intro": "Tixol W-Barrier es un mortero de cal hidráulica NHL 5 para reparar paredes con humedad capilar. Es muy transpirable (V1) e impermeable al agua líquida (W3): bloquea el agua y deja salir el vapor. Se aplica en espesores de 2 mm a 2 cm y después se termina con una pintura transpirable.",
 "usos": ["Zócalos y paredes con humedad por capilaridad.", "Reparación de soportes minerales: hormigón, cemento, piedra, ladrillo o enlucidos de cal.", "Base para Tixol Pintura de Cal o Tixol Ecosil Pintura al Silicato."],
 "pasos": ["Rascar las partes mal adheridas y eliminar cualquier resto de pintura, yeso u otro revestimiento no mineral.", "Amasar con un 25 % de agua y batir hasta que quede homogéneo.", "Aplicar con llana o espátula, de 2 mm a 2 cm, entre 5 °C y 35 °C, sin lluvia prevista ni sol directo.", "Dar la segunda mano con la primera seca.", "A las 24 horas, recubrir solo con revestimientos transpirables."],
 "datos": [["Base", "Cal hidráulica NHL 5"], ["Transpirabilidad", "V1 (alta)"], ["Absorción de agua", "W3 (baja)"], ["Rendimiento", "1,5 kg/m² por mm de espesor"], ["Espesor", "De 2 mm a 2 cm"], ["Repintado", "24 horas"], ["Envases", "Cubos de 15 kg y 5 kg"]],
 "faq": [
  {"q": "¿Elimina la humedad por capilaridad?", "a": "Ayuda a evacuarla y protege la pared, pero no elimina su causa: si la humedad sube del terreno, conviene tratar también el origen."},
  {"q": "¿Con qué se puede pintar encima?", "a": "Solo con revestimientos transpirables, como Tixol Pintura de Cal o Ecosil Pintura al Silicato. Mientras sale la humedad pueden verse manchas de efecto mojado."},
  {"q": "¿Sirve para un muro enterrado o una zona sumergida?", "a": "No. No es una membrana impermeable para muros enterrados ni para zonas con agua permanente."}]}

F["tisolver"] = {
 "intro": "Tixol Tisolver es una pintura antimanchas al disolvente, de secado rápido y sin olor, que sirve a la vez de aislante y de acabado extramate. Tapa las manchas más difíciles (nicotina, hollín, humedad seca, grasa, taninos de madera o rotulador) y deja un blanco que no amarillea. Es de interior.",
 "usos": ["Techos y paredes con manchas de humo, nicotina u hollín.", "Manchas de humedad ya secas, grasa, óxido y rotulador.", "Renovación rápida en hoteles, cocinas, restaurantes, hospitales y locales.", "Tapado de grafitis en interior."],
 "pasos": ["Rascar las partículas sueltas y barrer: como aislante, la preparación es mínima.", "Sobre manchas de aceite mineral, lavar antes con agua jabonosa.", "En superficies harinosas, imprimar antes con Tixol Endurecedor de Fondos.", "Aplicar fresco sobre fresco; en manchas muy severas, dejar secar entre manos.", "No aplicar por debajo de 5 °C ni con humedad relativa superior al 65 %. Si se recubre con pintura al agua, esperar 24 horas."],
 "datos": [["Ligante", "Resinas acrílicas al disolvente"], ["Acabado", "Extramate (< 1 % a 85°), blanco"], ["Rendimiento", "10-12 m²/l"], ["Seco al tacto", "20 minutos a 20 °C"], ["Frote húmedo", "> 5000 ciclos (DIN 53778)"], ["Dilución", "Disolvente sin olor Tixol, 5-10 % máx."], ["Envases", "4 l y 12 l"]],
 "faq": [
  {"q": "¿Sirve de pintura de acabado?", "a": "Sí. Es aislante y acabado a la vez, con un blanco extramate que no amarillea."},
  {"q": "¿Huele?", "a": "Es al disolvente, pero formulada sin olor, para poder pintar locales que se usan enseguida."},
  {"q": "¿Se puede pintar encima con pintura plástica?", "a": "Sí, esperando 24 horas."}]}

F["tixol-esmalte-acrilico-multisuperficie"] = {
 "intro": "Tixol Esmalte Acrílico PU Multisuperficie es un esmalte al agua de resina híbrida acrílica-poliuretano que sirve de fondo y acabado con gran adherencia sobre azulejo, madera, cemento, aluminio, galvanizado y metales no ferrosos. Es la forma de renovar una cocina o un baño pintando los azulejos. Apenas huele, no amarillea y existe en mate y satinado.",
 "usos": ["Pintar azulejos de cocinas y baños.", "Puertas y ventanas de madera o metálicas, interior y exterior.", "Paredes y techos de yeso, pladur, hormigón o mortero.", "Galvanizado, aluminio y plásticos duros."],
 "pasos": ["Dejar el soporte seco y limpio. Sobre aluminio, galvanizado y plásticos duros, lavar o desengrasar bien.", "Con soportes especiales, hacer antes una prueba de adherencia.", "Aplicar a rodillo, brocha o airless; en la primera mano sobre soportes absorbentes se puede diluir un 5 % con agua.", "Esperar 4-6 horas entre manos.", "Hasta los 28 días, cuando alcanza la dureza máxima, evitar golpes y limpiezas agresivas."],
 "datos": [["Resina", "Híbrida acrílica-PU al agua"], ["Acabados", "Mate y satinado; bases BL y TR"], ["Rendimiento", "9-11 m²/l (no poroso); 7-9 m²/l (absorbente)"], ["Seco al tacto", "60 minutos"], ["Repintado", "4-6 horas"], ["COV", "< 30 g/l"], ["Envases", "750 ml, 4 l y 12 l"]],
 "faq": [
  {"q": "¿Se pueden pintar los azulejos de la cocina?", "a": "Sí. Este esmalte agarra sobre azulejo; basta con desengrasar bien antes y dar dos manos."},
  {"q": "¿Hace falta imprimación?", "a": "Sobre los soportes habituales sirve de fondo y acabado. Con soportes especiales, conviene probar la adherencia antes."},
  {"q": "¿Cuándo aguanta el uso normal?", "a": "Seca en horas, pero alcanza su dureza máxima a los 28 días: hasta entonces, cuidado con golpes y limpiezas fuertes."}]}

F["oil"] = {
 "intro": "Tixol Oxitec Oil es un aceite inhibidor de óxido que sella y protege los acabados de efecto óxido (Oxitec Hierro, Cobre) y metales como el hierro oxidado, el bronce o el zinc, aislándolos de la humedad. También sirve de imprimación selladora para madera antes de barnizar y como aditivo de pinturas alquídicas o al aceite. Forma una película flexible, mate sedosa, que no se agrieta ni se pela.",
 "usos": ["Protección de acabados Oxitec y de hierro oxidado natural.", "Sector náutico.", "Imprimación selladora de madera antes de pinturas y barnices.", "Aditivo para pinturas alquídicas, al aceite y barnices (5-20 %)."],
 "pasos": ["Dejar la superficie limpia, seca y sin grasa. Sobre metal oxidado, eliminar calamina y descamaciones; sobre madera, decapar cualquier barniz o pintura.", "Aplicar sin diluir, 2-3 manos en fresco, hasta saturar el soporte.", "Sobre madera, retirar el exceso con un trapo y dejar secar 12 horas antes de barnizar.", "No aplicar al sol, por encima de 35 °C ni por debajo de 5 °C.", "Extender al aire los trapos impregnados antes de tirarlos: pueden arder solos al secarse."],
 "datos": [["Tipo", "Aceite inhibidor de óxido"], ["Acabado", "Mate sedoso"], ["Rendimiento", "15-20 m²/l"], ["Limpieza", "Con disolvente"], ["Almacenamiento", "2 años en envase cerrado"], ["Envases", "1 l, 2,5 l y 25 l"]],
 "faq": [
  {"q": "¿Cómo se protege un acabado de óxido decorativo?", "a": "Con 2-3 manos de Oxitec Oil hasta saturar: aísla de la humedad y frena la oxidación sin cambiar el aspecto."},
  {"q": "¿Se puede conseguir brillo?", "a": "Sí, recubriendo con Tixol Marine Aceite de Acabado Oil 2."},
  {"q": "¿Con qué no se puede mezclar?", "a": "No se mezcla ni se recubre con pinturas de dos componentes, clorocaucho o poliuretano."}]}

F["tixol-oxitec-hierro"] = {
 "intro": "Tixol Oxitec Hierro es un revestimiento al agua con cargas metálicas para conseguir acabados de óxido de hierro natural en paredes, muebles y piezas, en interior y exterior. Viene preoxidado y listo al uso, se aplica a llana, rodillo, brocha o pistola, y una vez seco se puede oxidar más con el Activador Líquido o el Activador Gel.",
 "usos": ["Paredes y superficies decorativas con efecto óxido, interior y exterior.", "Superficies porosas imprimadas y superficies sin absorción.", "Metal tratado con imprimación antioxidante."],
 "pasos": ["Dejar el soporte duro, limpio y seco. Sobre metal, eliminar la calamina y aplicar una imprimación antioxidante; sobre superficies porosas, Tixol Primer Universal.", "Diluir con agua según la herramienta: 5 % a llana, 10 % a rodillo, 15 % a pistola.", "Aplicar 2 manos, dejando 6 horas entre ellas a 20 °C. Según la herramienta, el acabado va de liso a rústico.", "Con la superficie seca, lijar suavemente y aplicar el Activador Líquido o Gel para aumentar la oxidación.", "Sellar el acabado. En exterior es imprescindible terminar con un barniz de poliuretano (Tixol PU Finish 2C o Hidro Finish PU 2C)."],
 "datos": [["Base", "Agua, con cargas metálicas"], ["Presentación", "Pasta preoxidada, lista al uso"], ["Consumo", "Llana 700 g/m²; pistola 500 g/m²; rodillo 400 g/m²"], ["Entre manos", "6 horas a 20 °C"], ["Uso", "Interior y exterior"], ["Envases", "1 kg y 5 kg"]],
 "faq": [
  {"q": "¿Cómo se consigue más efecto óxido?", "a": "Con la superficie seca, se lija suavemente y se aplica Tixol Oxitec Activador Líquido o Gel; se puede repetir hasta lograr el tono deseado."},
  {"q": "¿Se puede usar en exterior?", "a": "Sí, pero hay que terminarlo con un barniz de poliuretano. Sin él, la oxidación sigue y puede manchar lo que hay alrededor."},
  {"q": "¿Sobre qué se puede aplicar?", "a": "Sobre superficies porosas imprimadas, sobre soportes sin absorción y sobre metal tratado con antioxidante."}]}

F["hidrofinish"] = {
 "intro": "Tixol Oxitec Hidrofinish es una emulsión acrílica alifática que consolida y protege los acabados Tixol Oxitec. Detiene la oxidación una vez conseguido el tono, hidrofuga y no crea capa, así que el acabado conserva su aspecto natural. No amarillea y resiste la saponificación.",
 "usos": ["Sellado de acabados Oxitec Hierro, Cobre e Inox Fine.", "Protección final de acabados de óxido en interior.", "Sellado del fondo antes de barnices de poliuretano."],
 "pasos": ["Con el acabado totalmente seco, barrer las partículas sueltas.", "Agitar: viene listo al uso.", "Aplicar 2 capas homogéneas con rodillo, brocha o pulverizado, dejando 24 horas entre ellas a 20 °C.", "Hacer una prueba previa: puede cambiar algo el tono y dar un ligero lustre.", "En exterior, terminar con un barniz de poliuretano (Tixol Hidro Finish PU)."],
 "datos": [["Tipo", "Emulsión acrílica alifática"], ["Acabado", "Natural, sin capa"], ["Rendimiento", "150-200 g/m² en dos capas"], ["Entre capas", "24 horas a 20 °C"], ["Temperatura", "Entre 6 °C y 35 °C"], ["Envases", "1 l y 5 l"]],
 "faq": [
  {"q": "¿Para qué sirve en un acabado de óxido?", "a": "Para detener la oxidación cuando ya tienes el tono que quieres y proteger el acabado sin cambiar su aspecto."},
  {"q": "¿Basta en exterior?", "a": "No. En exterior hay que terminar con un barniz de poliuretano."},
  {"q": "¿Cambia el color?", "a": "Puede avivar algo el tono y dar un ligero lustre; conviene probar antes en una zona pequeña."}]}

F["tixol-hidro-finish-pu-1c"] = {
 "intro": "Tixol Hidro Finish PU 1C es un barniz de poliuretano alifático al agua, monocomponente, para proteger suelos continuos, microcementos y acabados decorativos sin cambiar su aspecto. Resiste el rayado y los productos de limpieza domésticos, no amarillea con el sol y está disponible en mate y satinado.",
 "usos": ["Suelos continuos y microcementos.", "Acabados Tixol Oxitec, Nature Floor y Cement Floor.", "Madera, cemento y metales.", "Suelos y paredes, interior y exterior."],
 "pasos": ["Dejar el soporte limpio, duro y con humedad inferior al 4 %.", "Sobre fondos porosos (madera, cemento, microcemento), lijar y sellar con una o dos capas de Tixol Oxitec Hidrofinish: un mal sellado deja zonas con efecto mojado.", "Aplicar listo al uso a rodillo de pelo corto, de microespuma o pistola, en capas muy finas.", "Si se dan dos capas, esperar 4-6 horas entre ellas.", "Aplicar entre 10 °C y 30 °C."],
 "datos": [["Tipo", "Poliuretano alifático al agua, 1 componente"], ["Acabados", "Mate y satinado"], ["Rendimiento", "150 g/m²"], ["Repintado", "4-6 horas"], ["Exterior", "Resistente a los UV, no amarillea"], ["Envases", "1 l, 5 l y 20 l"]],
 "faq": [
  {"q": "¿Cambia el aspecto del microcemento?", "a": "Está formulado para proteger sin desnaturalizar el soporte, siempre que el fondo esté bien sellado antes."},
  {"q": "¿Amarillea al sol?", "a": "No. Es alifático y resiste los rayos UV."},
  {"q": "¿Qué diferencia hay con el de dos componentes?", "a": "El 1C es más sencillo de aplicar; los bicomponentes, como el PU Finish Water Extreme, dan la máxima resistencia en suelos muy transitados."}]}

F["tixol-nature-wall-fino"] = {
 "intro": "Tixol Nature Wall Fino es un mortero de cal hidráulica natural con áridos finos (< 0,5 mm) para enlucidos decorativos en paredes de interior y exterior. Agarra directamente sobre superficies no minerales, como pladur, paneles de corcho o de fibra de madera, lana mineral o pintura, y permite desde texturas rústicas hasta planchados suaves de cal apretada. Se tiñe con la carta Nature Wall.",
 "usos": ["Enlucidos decorativos de cal sobre pladur, pintura o yeso imprimado.", "Acabado sobre SATE y paneles aislantes.", "Restauración de patrimonio, bioconstrucción y passivhaus.", "Interior y exterior."],
 "pasos": ["Dejar el soporte limpio, sin polvo, grasa ni humedad; sobre soportes poco consistentes, aplicar antes Tixol Endurecedor de Fondos.", "Si se pigmenta, disolver el pigmento en el agua de amasado antes de añadir el polvo.", "Mezclar el saco de 25 kg con un 25 % de agua (a llana) o hasta un 30 % (proyectado).", "Humedecer el soporte y aplicar en capas de 1,5 a 3 mm, fresco sobre fresco, entre 5 °C y 35 °C.", "Fratasar o apretar la cal hasta la textura deseada. No regar una vez aplicado."],
 "datos": [["Base", "Cal hidráulica natural y áridos < 0,5 mm"], ["Rendimiento", "1,2-1,7 kg/m² por mm"], ["Espesor recomendado", "1,5-3 mm por capa"], ["Vida de la mezcla", "1 hora a 20 °C"], ["Compresión (28 días)", "6,0 MPa"], ["Reacción al fuego", "Euroclase A1"], ["Envase", "Saco de 25 kg"]],
 "faq": [
  {"q": "¿Se puede poner sobre pladur?", "a": "Sí. Está formulado para agarrar directamente sobre cartón yeso, paneles de corcho o fibra de madera y superficies pintadas."},
  {"q": "¿Qué diferencia hay entre Fino y Extrafino?", "a": "El Fino es de cal hidráulica y admite capas algo más gruesas; el Extrafino es de cal aérea, de 1,5 a 2 mm, para estucos y marmorinos muy finos."},
  {"q": "¿Cómo evito diferencias de color?", "a": "Usando siempre la misma cantidad de agua y el mismo tiempo de amasado en cada mezcla."}]}

F["tixol-nature-wall-extrafino"] = {
 "intro": "Tixol Nature Wall Extrafino es un mortero de cal aérea natural para enlucidos decorativos muy finos: cal apretada, estucos y marmorinos, en capas de 1,5 a 2 mm. Transforma paredes pintadas o de pladur en un acabado mineral, en interior y exterior, y admite cristal reciclado micronizado y los 11 tonos de su carta.",
 "usos": ["Estucos, marmorinos y acabados de cal apretada.", "Transformar paredes pintadas o de pladur en un acabado mineral.", "Restauración de patrimonio y bioconstrucción.", "Interior y exterior."],
 "pasos": ["Dejar el soporte limpio, duro y sin grasa ni humedad; lijar las pinturas poco absorbentes.", "Sobre yeso o cartón yeso, aplicar antes una capa de Tixol Roc Primer.", "Disolver el pigmento en el agua y mezclar el saco de 15 kg con un 33 % de agua.", "Humedecer el soporte y aplicar capas de 1 a 2 mm, fresco sobre fresco, entre 5 °C y 35 °C.", "Para planchar, apretar la cal antes de que pierda toda la humedad. No regar una vez aplicado."],
 "datos": [["Base", "Cal aérea natural"], ["Rendimiento", "1,5 kg/m² por mm"], ["Espesor recomendado", "1,5-2 mm"], ["Agua de amasado", "33 %"], ["Reacción al fuego", "Euroclase A1"], ["COV", "0 %"], ["Envase", "Saco de 15 kg"]],
 "faq": [
  {"q": "¿Sirve para hacer un estuco o marmorino?", "a": "Sí, es su uso principal: acabados muy finos y planchados de cal."},
  {"q": "¿Hay que protegerlo?", "a": "Puede quedar sin protección incluso en exterior, pero para evitar manchas se recomienda Tixol Hidrofugante Invisible, que no cambia su aspecto."},
  {"q": "¿Se puede aplicar sobre una pared pintada?", "a": "Sí, sobre pintura bien adherida y lijada si es poco absorbente. Sobre yeso o pladur hay que imprimar antes con Roc Primer."}]}

F["activador-gel"] = {
 "intro": "Tixol Oxitec Activador Gel es un preparado reactivo para oxidar superficies metálicas en procesos decorativos. Al ser gel no escurre, por eso es el indicado en paredes y superficies verticales. Sirve sobre Tixol Oxitec Hierro y Cobre, directamente sobre acero o sobre cualquier base oxidable, y no es inflamable.",
 "usos": ["Oxidar los acabados Oxitec Hierro y Cobre.", "Efecto óxido directamente sobre acero.", "Paredes y superficies verticales, donde el líquido escurriría."],
 "pasos": ["Sobre acero, desengrasar y dejar el metal brillante con lija, disco de láminas o cepillo; eliminar bien la calamina, que frena el activador.", "Proteger las superficies cercanas: el activador mancha de óxido lo que toca.", "Aplicar una mano con pincel, rodillo o esponja y dejar actuar al menos 2 horas; repetir si hace falta.", "Sellar con Tixol Oxitec Hidrofinish.", "En exterior, terminar con dos manos de Tixol Hidro Finish PU, con al menos 4 horas entre ellas. Sobre Oxitec, seguir su ficha."],
 "datos": [["Presentación", "Gel"], ["Rendimiento", "6-8 m²/l"], ["Aplicación", "Brocha, rodillo, pistola o esponja"], ["Tiempo de actuación", "Al menos 2 horas"], ["COV", "0 %"], ["Inflamabilidad", "No inflamable"]],
 "faq": [
  {"q": "¿Gel o líquido?", "a": "Hacen lo mismo. El gel se queda en su sitio y es mejor en vertical; el líquido es más cómodo en horizontal."},
  {"q": "¿Funciona sobre acero nuevo?", "a": "Sí, pero hay que quitar bien la calamina y dejar el acero brillante: si no, el activador no actúa."},
  {"q": "¿Hay que sellar después?", "a": "Sí. En exterior, además, hay que barnizar con poliuretano para que no siga oxidando ni manche."}]}

F["tixol-pintura-anticondensacion-interior"] = {
 "intro": "Tixol Pintura Anticondensación Interior es una pintura blanca acrílica al agua con microesferas huecas que forman microcámaras de aire y mejoran el comportamiento térmico de la pared. Reduce el riesgo de condensación en zonas frías y puentes térmicos de interior, como esquinas, techos y muros orientados al norte. Acabado blanco semimate.",
 "usos": ["Paredes y techos interiores con condensación.", "Esquinas, puentes térmicos y muros fríos.", "Baños, cocinas y dormitorios."],
 "pasos": ["Dejar el soporte duro y sin polvo, grasa ni humedad; eliminar la pintura en mal estado y reparar desconchados.", "Imprimar siempre con Tixol Endurecedor de Fondos y dejar secar 4-5 horas.", "Homogeneizar a bajas revoluciones, sin hacer espuma; se puede diluir hasta un 5 % con agua.", "Aplicar 2 capas de 350 g/m² con brocha, rodillo o airless, por encima de 5 °C, dejando al menos 12 horas entre ellas.", "Respetar el espesor: con menos producto, el efecto es menor."],
 "datos": [["Base", "Acrílica al agua con microesferas huecas"], ["Rendimiento", "700 g/m² en 2 capas"], ["Acabado", "Blanco semimate"], ["Seco al tacto", "4-5 horas"], ["Repintado", "Mínimo 12 horas"], ["Curado total", "7 días"], ["Envases", "4 l y 15 l"]],
 "faq": [
  {"q": "¿Quita el moho de la condensación?", "a": "Reduce el riesgo de condensación superficial, que es lo que lo provoca, pero no sustituye a una buena ventilación. Las manchas existentes hay que limpiarlas antes."},
  {"q": "¿Sirve para humedad por filtración o capilaridad?", "a": "No. Es solo para condensación; la humedad que sube del suelo o entra de fuera se trata con otros productos."},
  {"q": "¿Cuántas manos hay que dar?", "a": "Dos, hasta 700 g/m² en total. El efecto depende del espesor aplicado."}]}

F["f-barrier"] = {
 "intro": "Tixol F Barrier es una barrera de vapor epoxi tricomponente al agua para suelos y superficies con humedad capilar de hasta el 30 %. Se aplica a llana sobre azulejo, hormigón o materiales de construcción, resiste la presión negativa del agua hasta 2,5 bar y queda muy dura y resistente al impacto, lista para recubrir.",
 "usos": ["Suelos con humedad capilar antes de colocar un pavimento.", "Sobre azulejo con junta u hormigón.", "Membrana en pavimentos de mucho tránsito."],
 "pasos": ["El soporte debe ser sano y cohesivo (mín. 25 N/mm² a compresión) y sin eflorescencias, restos de cemento, yeso, pinturas ni grasa.", "Mezclar el componente A y el árido C a bajas revoluciones; añadir un 15 % de agua y el endurecedor B y volver a mezclar. Usar antes de 1 hora.", "Sobre azulejo con junta: 1,5 kg/m² en 3 capas con malla de fibra entre ellas. Sobre soportes minerales lisos: 1 kg/m² en 2 capas.", "Dejar 4 horas entre capas a 20 °C, entre 10 °C y 30 °C y con humedad relativa inferior al 75 %.", "Antes de recubrir, medir: si la humedad supera el 5 %, dar otra capa."],
 "datos": [["Tipo", "Epoxi al agua, 3 componentes"], ["Humedad del soporte", "Hasta el 30 %"], ["Presión de agua", "2,5 bar (UNE-EN 12390-8)"], ["Adherencia al hormigón", "3,5 N/mm²"], ["Consumo", "500 g/m² por capa"], ["Transitable", "A las 24 horas"], ["Envases", "Cubos de 5 kg y 25 kg"]],
 "faq": [
  {"q": "¿Se puede poner un suelo nuevo sobre una solera húmeda?", "a": "Sí, aplicando antes F Barrier: frena la humedad capilar del soporte hasta el 30 %."},
  {"q": "¿Se puede aplicar sobre azulejo?", "a": "Sí. Sobre azulejo con junta se dan 3 capas con malla de fibra entre ellas."},
  {"q": "¿Elimina la causa de la humedad?", "a": "No. Frena la humedad, pero si es capilar conviene tratar también su origen."}]}

F["express-20-minutos"] = {
 "intro": "Tixol Express 20 minutos es una pintura antimanchas al disolvente de bajo olor que sella las manchas en una sola mano y deja repintar con pintura al agua a los 20 minutos. Sirve de fondo y de acabado, en interior y exterior, y también de fondo de anclaje sobre superficies lisas como cerámica, galvanizado o metales no ferrosos.",
 "usos": ["Manchas secas de humo, hollín, nicotina o agua: directamente, sin lavar.", "Trabajos de renovación con prisa.", "Fondo de anclaje sobre cerámica, galvanizado y metales no ferrosos.", "Interior y exterior."],
 "pasos": ["Como aislante, basta con barrer las manchas; como fondo de anclaje, limpiar bien grasa y polvo.", "Aplicar con brocha, rodillo o airless, 1-2 manos según el estado del soporte.", "A 20 °C, repintar con pintura al agua a los 20 minutos; con frío, esperar 2 horas."],
 "datos": [["Resina", "Acrílica modificada al disolvente"], ["Acabado", "Satinado suave, blanco"], ["Seco al tacto", "20 minutos"], ["Rendimiento", "8-10 m²/l"], ["Frote húmedo", "Clase 1 (EN 13300)"], ["Envases", "0,75 l y 4 l"]],
 "faq": [
  {"q": "¿De verdad se puede pintar a los 20 minutos?", "a": "Sí, con pintura al agua y a unos 20 °C. Con temperaturas bajas hay que esperar 2 horas."},
  {"q": "¿Hay que lavar las manchas de humo antes?", "a": "No. Las manchas secas de humo, hollín, nicotina o agua se tapan directamente, solo barriendo."},
  {"q": "¿Sirve en exterior?", "a": "Sí, como fondo y como acabado."}]}

F["optima-3f"] = {
 "intro": "Tixol Óptima 3F es una pintura al disolvente sin olor con tres funciones: aísla manchas en casos extremos, sirve de fondo de adherencia sobre soportes sin poro y da un acabado extramate que no amarillea. Tiene certificado para pintar en la industria alimentaria (2025), por eso se usa en cocinas, panaderías, cámaras frigoríficas y hospitales.",
 "usos": ["Manchas difíciles de nicotina, óxido, humedad, grasa, hollín o rotulador.", "Fondo de adherencia sobre cerámica, PVC, poliestireno y metales limpios.", "Industria alimentaria, cocinas y cámaras frigoríficas.", "Interior y exterior."],
 "pasos": ["Como aislante, basta con rascar las partículas sueltas y barrer; como fondo de adherencia, el soporte debe estar muy limpio y consistente.", "Sobre manchas de aceite mineral, lavar antes con agua jabonosa; en superficies harinosas, imprimar con Tixol Endurecedor de Fondos.", "Aplicar fresco sobre fresco; con manchas graves, esperar 6-8 horas entre manos.", "No aplicar por debajo de 5 °C ni con humedad relativa superior al 65 %.", "Recubrir solo con productos al agua."],
 "datos": [["Ligante", "Acrílico al disolvente"], ["Acabado", "Extramate (< 1 % a 85°), blanco"], ["Rendimiento", "10-12 m²/l"], ["Seco al tacto", "1 hora a 20 °C"], ["Frote húmedo", "> 5000 ciclos (DIN 53778)"], ["Certificado", "Apto para industria alimentaria (2025)"], ["Envases", "750 ml, 4 l y 12 l"]],
 "faq": [
  {"q": "¿Se puede usar en una cocina industrial o una panadería?", "a": "Sí. Tiene certificado para pintar en la industria alimentaria; pide al servicio técnico los detalles para tu caso."},
  {"q": "¿Qué significa 3F?", "a": "Tres funciones: aislante de manchas, fondo de adherencia y acabado."},
  {"q": "¿Qué diferencia hay con el Agua Mate 3F?", "a": "Óptima es al disolvente y sirve también en exterior; Agua Mate 3F es al agua y de interior."}]}

F["agua-mate-3f"] = {
 "intro": "Tixol Agua Mate 3F es una pintura al agua de resinas acrílicas catiónicas que aísla manchas, sirve de fondo de adherencia sobre soportes sin poro y da un acabado extramate. No huele y tiene certificado para pintar en la industria alimentaria (2025), así que es la opción al agua para cocinas, panaderías y hospitales. Es de interior.",
 "usos": ["Manchas de nicotina, grasa, hollín, rotulador y humedad seca.", "Fondo de adherencia sobre azulejo, galvanizado, poliestireno y cerámica.", "Industria alimentaria, cocinas, panaderías y hospitales.", "Interior."],
 "pasos": ["Como aislante, rascar las partículas sueltas y barrer; como fondo de adherencia, dejar el soporte muy limpio.", "Sobre manchas de aceite mineral, lavar antes con agua jabonosa y dejar secar.", "Para tapar manchas, aplicar sin diluir: diluida pierde poder aislante.", "No aplicar sobre soportes húmedos, en locales poco ventilados ni por debajo de 5 °C."],
 "datos": [["Ligante", "Acrílico catiónico al agua"], ["Acabado", "Extramate (< 1 % a 85°), blanco"], ["Rendimiento", "10-12 m²/l"], ["Seco al tacto", "30 minutos a 20 °C"], ["COV", "< 30 g/l"], ["Certificado", "Apto para industria alimentaria (2025)"], ["Envases", "750 ml, 4 l y 10 l"]],
 "faq": [
  {"q": "¿Una pintura al agua tapa las manchas de humo?", "a": "Sí. Agua Mate 3F está formulada para aislar manchas de nicotina, hollín o grasa, aplicándola sin diluir."},
  {"q": "¿Se puede pintar encima de azulejo?", "a": "Sí, hace de fondo de adherencia sobre azulejo y otras superficies sin poro, con el soporte bien limpio."},
  {"q": "¿Sirve para exterior?", "a": "No, es de interior. Para exterior está Tixol Óptima 3F."}]}

F["pintura-cement-floor-acryl"] = {
 "intro": "Tixol Cement Floor Acryl es un sellador acrílico al agua de alta dureza que colorea y sella el soporte en el sistema de microcemento a rodillo de Tixol. Se aplica en una o dos manos sobre el soporte nivelado con Top Level y deja el suelo listo para terminar con la Crema de Poliuretano. Viene en 5 colores y una base para teñir.",
 "usos": ["Capa de color del sistema de microcemento a rodillo.", "Renovación de pavimentos continuos deteriorados.", "Soportes minerales absorbentes, en suelo y pared.", "Pintura acrílica de pavimentos en interior."],
 "pasos": ["Reparar agujeros e irregularidades: rellena poco.", "Sobre hormigón pulido o suelos barnizados, lijar hasta abrir poro y sellar con una mano de Tixol Endurecedor de Fondos. Sobre Top Level, aplicar directamente.", "Diluir con agua: hasta un 10 % en la primera mano y un 5 % en la segunda.", "Aplicar a rodillo, brocha o pistola de forma uniforme, sin sobrecargas, dejando 4-6 horas entre manos.", "Terminar con Tixol Crema de Poliuretano Floor."],
 "datos": [["Base", "Acrílica al agua"], ["Adherencia", "1 N/mm² sobre soportes porosos"], ["Rendimiento", "150 g/m² por capa"], ["Repintado", "4-6 horas"], ["Transitable", "24 horas"], ["Colores", "5 estándar + base para teñir"], ["Envases", "Cubos de 4 kg y 1,4 kg"]],
 "faq": [
  {"q": "¿Qué es el microcemento a rodillo?", "a": "Un sistema para conseguir un suelo tipo microcemento sin llana: nivelar con Top Level, dar color con Cement Floor Acryl y proteger con la Crema de Poliuretano."},
  {"q": "¿Se puede aplicar sobre un suelo de hormigón pulido?", "a": "Sí, lijándolo antes para abrir poro y sellando con Endurecedor de Fondos."},
  {"q": "¿Aguanta disolventes o gasóleo?", "a": "No está indicado para zonas con derrames de disolventes o hidrocarburos."}]}

F["mortero-de-cal-romano-fino"] = {
 "intro": "Tixol Mortero de Cal Romano Fino es un mortero de acabado de cal hidráulica natural NHL 3,5 con puzolanas y áridos de gran pureza (< 0,5 mm), sin aditivos químicos. Es el acabado fino tradicional para restaurar patrimonio, enlucir muros y reparar paredes con humedad y salitre, y se puede pigmentar para un planchado decorativo.",
 "usos": ["Restauración de patrimonio histórico.", "Enlucido final de muros y paramentos.", "Paredes con humedad y salitre, y baños.", "Acabado decorativo planchado, pigmentado."],
 "pasos": ["El soporte debe ser mineral (piedra, ladrillo, mortero de cemento o de cal), sano y sin pinturas ni eflorescencias. Sobre superficies no minerales, aplicar antes Mortero de Cal de Agarre.", "Humedecer el soporte con agua.", "Amasar el polvo con un 24 % de agua; admite pigmentos minerales.", "Aplicar capas de al menos 1 mm y hasta 5 mm, fresco sobre fresco, entre 5 °C y 35 °C.", "Fratasar hasta el acabado deseado y proteger de corrientes y sol. No regar una vez aplicado."],
 "datos": [["Base", "Cal hidráulica natural NHL 3,5 con puzolanas"], ["Árido", "< 0,5 mm"], ["Espesor", "De 1 a 5 mm por capa"], ["Agua de amasado", "24 %"], ["Reacción al fuego", "A1 (UNE-EN 13501-1)"], ["COV", "0 %"], ["Envase", "Saco de 17 kg"]],
 "faq": [
  {"q": "¿Qué es un mortero de cal romano?", "a": "Un mortero de cal hidráulica natural con puzolanas, como los que se usaban en la construcción romana: duradero, transpirable y sin aditivos químicos."},
  {"q": "¿Qué diferencia hay con el Romano Grueso?", "a": "El Grueso (NHL 5) rellena y rejunta; el Fino (NHL 3,5) es el acabado final, más liso."},
  {"q": "¿Sirve para paredes con salitre?", "a": "Sí. Es muy transpirable y no contiene sales solubles, por eso se usa en paredes con humedad y salitre."}]}

F["naturline"] = {
 "intro": "Tixol Naturline es una pintura natural al agua, de ligantes vegetales, para marcar líneas sobre césped natural y artificial en campos deportivos. Es de un blanco luminoso y muy cubriente, no crea película, deja transpirar la hierba y no contiene COV ni sustancias tóxicas.",
 "usos": ["Marcado de campos de fútbol, rugby y otros deportes.", "Césped natural y artificial.", "Aplicación manual, con máquina de proyección o de marcado de líneas."],
 "pasos": ["Aplicar con la hierba seca: no sobre césped húmedo ni poco antes del riego.", "Viene lista al uso; se puede diluir hasta un 5 % con agua para ajustar la viscosidad.", "Dar dos capas, fresco sobre fresco, hasta conseguir una línea uniforme.", "Dejar secar al menos 1 hora antes de que se moje (lluvia o riego).", "Repasar periódicamente: la duración depende del crecimiento, el corte y el riego del césped."],
 "datos": [["Ligante", "Vegetal, al agua"], ["Color", "Blanco luminoso"], ["Rendimiento", "300 g/m² por capa"], ["Seco al tacto", "15 minutos a 20 °C"], ["Repintado", "1 hora"], ["COV", "Libre de COV"], ["Envase", "Cubo de 15 l"]],
 "faq": [
  {"q": "¿Sirve para césped artificial?", "a": "Sí, para césped natural y artificial."},
  {"q": "¿Daña la hierba?", "a": "Es una pintura natural de ligantes vegetales, sin COV ni sustancias tóxicas, que no crea película y deja transpirar."},
  {"q": "¿Cuánto dura la línea?", "a": "Depende del crecimiento y el corte de la hierba, del riego, la lluvia y el uso del campo; hay que repasarla periódicamente."}]}

F["tixol-pu-finish-water-extreme-mate"] = {
 "intro": "Tixol PU Finish Water Extreme Mate es un barniz de poliuretano alifático bicomponente al agua para proteger pavimentos continuos y decorativos con la máxima resistencia al impacto, la abrasión y los químicos, sin cambiar su aspecto. Es mate, no amarillea con el sol y sirve en exterior. Es el barniz de Nature Floor, Top Level, Cement Floor, microcementos y hormigón pulido.",
 "usos": ["Microcementos y pavimentos continuos decorativos.", "Tixol Nature Floor, Top Level y Cement Floor.", "Autonivelantes y hormigón pulido.", "Suelos y paredes, interior y exterior."],
 "pasos": ["El soporte debe estar totalmente seco, limpio y cohesivo (mín. 25 MPa a compresión). Sobre hormigón nuevo, esperar 28 días.", "Sobre fondos poco absorbentes, lijar y sellar con Tixol Hidro Finish para evitar el aspecto mojado.", "Mezclar A y B a bajas revoluciones y dejar reposar unos minutos; se puede ajustar con agua hasta un 10 %. Usar antes de 3 horas.", "Aplicar a rodillo de pelo corto o pistola, sin pasar de 100 g/m² por capa para mantener el mate.", "Dejar 4-6 horas entre capas, entre 10 °C y 35 °C, sin sol directo, lluvia ni corrientes."],
 "datos": [["Tipo", "Poliuretano alifático al agua, 2 componentes"], ["Rendimiento", "150-180 g/m² en dos capas"], ["Abrasión Taber", "15 mg (CS-10, 1000 g, 500 ciclos)"], ["Vida de la mezcla", "3 horas a 20 °C"], ["Repintado", "4-6 horas"], ["Exterior", "Alifático, no amarillea"], ["Envases", "Kits de 1 + 0,1 kg y 5 + 0,5 kg"]],
 "faq": [
  {"q": "¿Cambia el aspecto del microcemento?", "a": "Está formulado para no desnaturalizar el fondo. Para mantener el mate, no hay que pasar de 100 g/m² por capa."},
  {"q": "¿Sirve en terrazas y exterior?", "a": "Sí. Es alifático y no amarillea con los rayos UV."},
  {"q": "¿Hay versión satinada?", "a": "Sí, existe en mate y satinado, cada una con su ficha."}]}

for s, f in F.items():
    for k in ("intro", "usos", "pasos", "datos", "faq"):
        assert f.get(k), (s, k)

# Agua potable sin certificado: fuera del texto visible y de la descripción para Google.
POTABLE = {
    "flexistop": {
        "short": ("Membrana cementosa flexible bi-componente color blanco para la impermeabilización de piscinas antes de cubrir con pintura o azulejos. Impermeabilizante con certificado de potabilidad para depósitos de agua, terrazas que van a ser enlosadas, muros enterrados, sótanos, fuentes, jardineras y cualquier soporte mineral que requiera de una impermeabilización completa.",
                  "Membrana cementosa flexible bi-componente color blanco para la impermeabilización de piscinas antes de cubrir con pintura o azulejos. Impermeabilizante para terrazas que van a ser enlosadas, muros enterrados, sótanos, fuentes, jardineras y cualquier soporte mineral que requiera de una impermeabilización completa."),
        "seoDesc": "Membrana cementosa flexible para impermeabilizar piscinas, baños antes de alicatar, terrazas y sótanos con filtraciones. Recubrible a las 2-3 horas.",
    },
    "tixol-flexistop-eco": {
        "short": ("Especialmente formulado para la impermeabilización de muros enterrados, terrazas, reparación e impermeabilización de piscinas, depósitos de agua potable y baños antes de embaldosado. Soporta presión negativa.",
                  "Especialmente formulado para la impermeabilización de muros enterrados, terrazas, reparación e impermeabilización de piscinas y baños antes de embaldosado. Soporta presión negativa."),
    },
}

amp_path, prod_path = sys.argv[1], sys.argv[2]
amp = json.load(open(amp_path, encoding="utf-8"))
for s in F:
    assert s not in amp, f"{s} ya está ampliada"
amp.update(F)
open(amp_path, "w", encoding="utf-8").write(json.dumps(amp, ensure_ascii=False, indent=2) + "\n")

prods = json.load(open(prod_path, encoding="utf-8"))
by = {p["slug"]: p for p in prods}
for s in F:
    assert s in by, s
for s, ch in POTABLE.items():
    p = by[s]
    if "short" in ch:
        a, b = ch["short"]
        assert p["short"] == a, s
        p["short"] = b
    if "seoDesc" in ch:
        p["seoDesc"] = ch["seoDesc"]
    p["description"] = [t.replace(" con certificado de potabilidad", "").replace("depósitos de agua potable, ", "").replace(", depósitos de agua potable", "") for t in p["description"]]
    for t in p["description"] + [p["short"], p.get("seoDesc", "")]:
        assert "potab" not in t.lower(), (s, t)
open(prod_path, "w", encoding="utf-8").write(json.dumps(prods, ensure_ascii=False, indent=2) + "\n")
print(f"{len(F)} fichas ampliadas (total {len(amp)}); agua potable fuera de {len(POTABLE)} fichas")
