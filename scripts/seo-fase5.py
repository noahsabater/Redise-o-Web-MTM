"""SEO fase 5 (09-12-2026): título y descripción para Google en fichas SIN ampliar
que ya salen en posición 4-25 con pocos clics (exportación de GSC en
Analítica 2026-12). Solo títulos y descripciones, sin texto nuevo en la ficha.

Reglas: seoTitle <= 56 caracteres (el layout añade " · MTM"); seoDesc 120-155.
Todo sale del propio texto de la ficha o de su PDF; nada de cifras dudosas ni de
reclamos de salud/biocidas. Fuera a propósito: Membrana Aislante Eléctrica
(dudas de seguridad) y Pintura Higienizante Ag+ (reclamo sanitario).

Además corrige 3 descripciones visibles que estaban copiadas de la pintura de
cal (comprobado con su PDF): Naturline, Mortero de Cal Romano Fino y Cal en
pasta envejecida-Enlucir.

Uso: python3 -I scripts/seo-fase5.py src/data/products.json
Falla si alguna ficha ya tiene seoTitle (no se pisa nada).
"""
import json, sys

SEO = {
    "tixol-ecosil-pintura-al-silicato": (
        "Tixol Ecosil: pintura al silicato para fachadas",
        "Pintura mineral al silicato potásico para fachadas y restauración de patrimonio. Máxima transpirabilidad y duración, interior y exterior."),
    "tixol-ecosil-fondo-al-silicato": (
        "Tixol Ecosil Fondo: imprimación al silicato",
        "Fondo mineral al silicato potásico que prepara fachadas y soportes minerales antes de pintar con Ecosil. Transpirable, interior y exterior."),
    "tixol-nature-protect": (
        "Tixol Nature Protect: hidrofugante para cal y arcilla",
        "Sellador hidrofugante invisible para proteger acabados de cal y arcilla (Nature Wall, Nature Arcilla). No crea película y deja transpirar."),
    "scalp-non-slide": (
        "Scalp Non-Slide: antideslizante en spray para suelos",
        "Tratamiento antideslizante en spray para baldosas, bañeras, piedra natural y hormigón. No inflamable, de larga duración, interior y exterior."),
    "mortero-de-cal-romano-fino": (
        "Mortero de cal romano fino NHL 3,5 con puzolanas",
        "Mortero de acabado de cal hidráulica natural NHL 3,5 con puzolanas, sin aditivos. Para restauración, enlucidos y muros con humedad y salitre."),
    "naturline": (
        "Tixol Naturline: pintura para marcar líneas en césped",
        "Pintura natural al agua para marcar líneas sobre césped natural y artificial en campos deportivos. Blanco luminoso, sin COV, listo al uso."),
    "puente-de-union-taking": (
        "Puente de unión Taking: imprimación para azulejo",
        "Imprimación de anclaje para soportes lisos y sin poro como azulejo. Versión Taking de alta pegajosidad y versión rugosa para capas sucesivas."),
    "papel-seco-prot-sin-adhesivo": (
        "Papel seco sin adhesivo para proteger suelos y paredes",
        "Papel seco Supertape para proteger paredes y suelos durante obras y reformas. Resistente al agua y la humedad, fácil de colocar y retirar."),
    "oil": (
        "Tixol Oxitec Oil: aceite inhibidor de óxido",
        "Aceite inhibidor de corrosión que sella y protege acabados efecto óxido (Oxitec Hierro y Cobre) y hierro natural oxidado, bronce o zinc."),
    "nature-floor-toner": (
        "Tixol Nature Floor Toner: colores para suelos de cal",
        "Pigmentos naturales para teñir los suelos y paredes de cal Tixol Nature Floor y Wall, con tonos tierra y acabados con cristal reciclado."),
    "tixol-toner-nature": (
        "Tixol Toner Nature: pigmentos para pintura de cal",
        "Pigmentos naturales para teñir las pinturas y morteros de cal Tixol Nature sin perder sus propiedades. Consulta la carta de colores."),
    "tixol-pintura-barrier-antihumedad": (
        "Pintura antihumedad de cal para humedad capilar",
        "Tixol Barrier: pintura bicomponente de cal natural para renovar paredes con humedad por capilaridad. Se aplica sobre soporte húmedo y transpira."),
    "tixol-esmalte-acrilico-multisuperficie": (
        "Esmalte multisuperficie al agua para azulejos y cocinas",
        "Tixol Esmalte acrílico PU al agua: se adhiere a azulejo, formica, metal, galvanizado y madera. Ideal para renovar cocinas. Mate o satinado."),
    "aquaprim": (
        "Tixol Aquaprim: imprimación al agua para yeso y pladur",
        "Imprimación de altísima cubrición para yeso, yeso proyectado y cartón-yeso. Regula la absorción y deja el soporte blanco antes de pintar."),
    "flexistop": (
        "Tixol Flexistop: impermeabilizante para piscinas",
        "Membrana cementosa flexible para impermeabilizar piscinas, depósitos de agua potable, terrazas y sótanos antes de pintar o alicatar."),
    "tixol-flexistop-eco": (
        "Flexistop Eco: mortero impermeabilizante cementoso",
        "Mortero de reparación e impermeabilización de cemento blanco para muros enterrados, piscinas, depósitos y baños antes de alicatar."),
    "tisolver": (
        "Tixol Tisolver: pintura antimanchas para humo y hollín",
        "Pintura antimanchas al disolvente sin olor: aísla nicotina, hollín y manchas de humedad y sirve de acabado mate. Para paredes y techos."),
    "scalp-sto-graff": (
        "Scalp Sto-Graff: protector antigraffiti al agua",
        "Protección antigraffiti al agua para piedra, ladrillo y hormigón sin pintar. Aguanta 10-12 limpiezas sin alterar la superficie."),
    "film-plastico-polyane": (
        "Plástico Polyane para proteger de la pintura",
        "Film de protección Supertape mate que retiene las salpicaduras de pintura, no resbala ni se pega a sí mismo. 100 % reciclable, 150 y 300 galgas."),
    "papel-hidrofugo": (
        "Papel hidrófugo para proteger suelos en obra",
        "Papel hidrófugo antideslizante Supertape que frena el paso de líquidos y protege los suelos durante obras y reformas. Personalizable con tu logo."),
    "convertidor-de-oxido": (
        "Convertidor de óxido Tixol Marine para hierro y acero",
        "Transformador de óxido al agua que neutraliza el óxido en hierro y acero, lo deja negro y sellado y frena la oxidación. Apto para ambiente marino."),
    "tixol-nature-wall-extrafino": (
        "Nature Wall Extrafino: mortero de cal decorativo",
        "Mortero de cal aérea natural de grano extrafino para acabados lisos, fratasados o planchados, hasta 1,5 mm por capa. Consulta la carta de colores."),
    "tixol-nature-wall-fino": (
        "Nature Wall Fino: mortero de cal natural decorativo",
        "Mortero de cal hidráulica natural y puzolana de grano fino para acabados decorativos de hasta 3 mm por capa, del rústico al planchado."),
    "tixol-w-barrier": (
        "Tixol W-Barrier: mortero contra la humedad capilar",
        "Mortero de cal hidráulica NHL-5 para reparar paredes con humedad por capilaridad. Bloquea la humedad y deja respirar, de 2 mm a 2 cm."),
    "tixol-aceite-de-tung": (
        "Aceite de tung Tixol para teca y madera exterior",
        "Aceite de tung de alta calidad que nutre y protege la teca y toda clase de maderas frente a la intemperie, realzando la veta sin alterarla."),
    "aceite-de-teca": (
        "Aceite de teca Tixol Wood para muebles de jardín",
        "Aceite natural al agua para mantener teca y maderas sin barnizar: nutre, hidrata y protege de las manchas. Ideal para mobiliario de jardín."),
    "activador-gel": (
        "Activador de óxido en gel Tixol Oxitec",
        "Activador en gel para oxidar hierro y acero y lograr el efecto óxido decorativo sobre Oxitec Hierro y Cobre, sin oxidantes agresivos."),
    "tixol-oxitec-hierro": (
        "Tixol Oxitec Hierro: pintura efecto óxido decorativa",
        "Revestimiento al agua con cargas metálicas para acabados efecto óxido de hierro. Listo al uso, a llana, rodillo o pistola, interior y exterior."),
    "tixol-hidro-finish-pu-1c": (
        "Barniz de poliuretano al agua monocomponente",
        "Tixol Hidro Finish PU 1C: barniz alifático al agua para suelos y paredes porosos. Protege sin cambiar el aspecto y no amarillea. Mate o satinado."),
    "hidrofinish": (
        "Tixol Hidrofinish: barniz sellador para efecto óxido",
        "Barniz de poliuretano alifático al agua que detiene la oxidación y sella los acabados Oxitec Hierro, Oxitec Cobre y los microcementos."),
    "tixol-hidro-finish-pu-mate-y-satinado": (
        "Barniz poliuretano 2C al agua para acabados Oxitec",
        "Tixol Hidro Finish PU 2C: barniz alifático bicomponente al agua de alta resistencia química para proteger acabados Oxitec. Mate o satinado."),
    "scalp-antisalitre": (
        "Scalp Antisalitre: tratamiento contra el salitre",
        "Tratamiento para sanear paredes con salitre antes de pintar o empapelar: hidrófugo, consolidante y frena las bacterias que lo generan."),
    "corcho-natural-proyectado": (
        "Corcho proyectado natural para fachadas y cubiertas",
        "Tixol Thermo Corcho: revestimiento de corcho natural impermeable, aislante térmico y acústico para cubiertas, fachadas, tejados y terrazas."),
    "tixol-pintura-anticondensacion-interior": (
        "Pintura anticondensación interior con microesferas",
        "Pintura térmica con microesferas cerámicas que reduce la condensación al cortar el puente térmico entre la pared y el ambiente. Interior."),
    "scalpex-nw": (
        "Scalpex NW: decapante de pintura en gel",
        "Decapante universal en gel para quitar pinturas, barnices y lasures de madera, hierro, zinc, piedra y hormigón. Apto para paredes verticales."),
    "scalp-scalpex-al23": (
        "Scalpex AL23: decapante al agua para pintura con plomo",
        "Decapante en gel al agua, sin olor ni disolventes, para quitar pinturas al plomo y al silicato sin generar polvo. Varias capas de una pasada."),
    "f-barrier": (
        "Tixol F Barrier: barrera epoxi contra humedad en suelos",
        "Barrera de vapor epoxi de 3 componentes para suelos con humedad capilar (hasta 30 %). Resiste presión negativa de hasta 2,5 bar."),
    "cal-en-pasta-envejecida-enlucir": (
        "Cal en pasta envejecida para enlucir y encalar",
        "Cal aérea en pasta reposada más de 4 años para encalados, estucos y esgrafiados en obra nueva y restauración. A rodillo, brocha o pistola."),
    "tixol-promotor-adherencia-acryflex-pu": (
        "Promotor de adherencia para Acryflex PU",
        "Aditivo que mejora la adherencia en húmedo de sistemas de poliuretano como Acryflex PU sobre soportes minerales. Dosis del 0,5 al 2 %."),
    "pintura-cement-floor-acryl": (
        "Cement-Floor Acryl: sellador del microcemento a rodillo",
        "Pintura acrílica selladora de alta dureza que colorea y sella el soporte en el sistema de microcemento a rodillo Tixol. 5 colores y base."),
    "crema-de-poliuretano-floor": (
        "Crema de poliuretano para acabado tipo microcemento",
        "Tixol Crema PU Floor: acabado bicomponente al agua tipo microcemento, a llana, para suelos y paredes. Muy resistente al roce y a químicos."),
    "tixol-toners-thermo-corcho": (
        "Toners Thermo Corcho: colores para corcho proyectado",
        "Pasta pigmentaria al agua para teñir el corcho proyectado y la gama Tixol Thermo Aislantes. Más de 40 colores, alta solidez en exterior."),
    "express-20-minutos": (
        "Pintura antimanchas de secado rápido: 20 minutos",
        "Tixol Express 20 minutos sella manchas de una pasada y se repinta a los 20 minutos. También fondo de anclaje sobre cerámica y galvanizado."),
    "optima-3f": (
        "Tixol Optima 3F: pintura antimanchas para humedad",
        "Pintura antimanchas al disolvente sin olor que aísla manchas difíciles, incluso con restos de humedad. Aislante, de anclaje y de acabado."),
    "scalp-despega-moquetas": (
        "Scalp Despega Moquetas: quitar cola de moqueta",
        "Disolvente de adhesivos de moquetas, alfombras y tejidos murales. Rápido, no inflamable, se evapora enseguida y no necesita aclarado."),
    "antiburbujas": (
        "Tixol Antiburbujas para resina epoxi",
        "Alcohol isopropílico especial para eliminar las burbujas superficiales al aplicar sistemas de resina epoxi 100 % sólidos de Tixol."),
    "tixol-pu-finish-water-extreme-mate": (
        "Barniz poliuretano al agua mate para microcemento",
        "Tixol PU Finish Water Extreme: barniz bicomponente mate para microcemento, hormigón pulido y suelos decorativos. No amarillea, apto exterior."),
    "tixol-hidromat-eco": (
        "Tixol HidroMat Eco: pintura plástica mate de interior",
        "Pintura acrílica mate blanco nieve para paredes y techos de interior. Altísima cubrición, buen tacto, lavable y no amarillea."),
}

# Descripciones visibles que estaban copiadas de la pintura de cal (verificado con su PDF).
DESC = {
    "naturline": [
        "Tixol Naturline es una pintura natural en base agua para el marcado de líneas sobre césped natural y artificial en terrenos deportivos.",
        "Lista al uso, se aplica a mano, con máquina de proyección o de marcado de líneas. Blanco luminoso, alto poder de cubrición, libre de COV y sin sustancias tóxicas. Muy transpirable: no crea película.",
    ],
    "mortero-de-cal-romano-fino": [
        "Tixol Mortero de Cal Romano Fino es un mortero de acabado formulado a base de cal hidráulica natural NHL 3,5 con puzolanas y áridos seleccionados de gran pureza, sin aditivos químicos.",
        "Ofrece excelentes propiedades en la restauración de patrimonio histórico, el enlucido de muros, la reparación de paramentos con humedad y salitre y, en general, en enlucidos sobre soportes minerales que necesitan un acabado estético duradero y muy transpirable.",
    ],
    "cal-en-pasta-envejecida-enlucir": [
        "Tixol Cal en pasta envejecida-Enlucir es cal aérea en pasta obtenida por hidratación de cal viva y reposada durante más de 4 años.",
        "Se usa para encalados, estucos y esgrafiados en obra nueva o restauración. Lista al uso, se aplica a rodillo, brocha o pulverizada en dos o tres capas sobre soporte duro, limpio y sin restos de pintura.",
    ],
}

for t, d in SEO.values():
    assert len(t) <= 56, (len(t), t)
    assert 110 <= len(d) <= 160, (len(d), d)

path = sys.argv[1]
data = json.load(open(path, encoding="utf-8"))
by = {p["slug"]: p for p in data}
for s in list(SEO) + list(DESC):
    assert s in by, s
for s, (t, d) in SEO.items():
    assert not by[s].get("seoTitle"), f"{s} ya tiene seoTitle"
    by[s]["seoTitle"] = t
    by[s]["seoDesc"] = d
for s, d in DESC.items():
    by[s]["description"] = d
open(path, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
print(f"{len(SEO)} títulos y descripciones, {len(DESC)} descripciones corregidas")
