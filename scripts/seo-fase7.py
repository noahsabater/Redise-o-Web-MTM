"""SEO fase 7 (09-12-2026): título y descripción para Google en las fichas que
aún no tenían (Tixol, Scalp y Supertape). Solo títulos y descripciones.

Reglas: seoTitle <= 56 caracteres (el layout añade " · MTM"); seoDesc 120-155.
Tixol sale del subtítulo y la descripción revisados (Fichas técnicas/plantilla/
contenido); Scalp y Supertape, del PDF de la ficha o del texto corto. Nada de
cifras dudosas ni de reclamos de salud, biocidas, fuego o seguridad eléctrica.
En las fichas que estaban copiadas de otra (corcho fino, PU Finish Water Extreme
Satinado, Nature Protect Arcilla, Oxitec Oro/Inox, HidroMat P900, Crema Floor
Tex, Endurecedor Parquet...) el título es genérico, sin datos propios.

Fuera a propósito: Pintura Higienizante Ag+ (reclamo sanitario) y Scalpfuge
Acryl (su PDF es el de otro producto, Scalp Protect Enlucido Deco).

Uso: python3 -I scripts/seo-fase7.py src/data/products.json
Falla si alguna ficha ya tiene seoTitle (no se pisa nada).
"""
import json, sys

SEO = {
    # ---------- Tixol ----------
    "aceite-de-acabado-oil-2": (
        "Tixol Oil 2: aceite de acabado brillo para madera marina",
        "Aceite de terminación brillo de resinas alquídicas uretanadas para maderas en ambiente marino. Flexible: no se agrieta ni se pela. Para maderas duras."),
    "aceite-saturador-oil-1": (
        "Tixol Oil 1: aceite saturador para madera en barcos",
        "Aceite saturador alquídico uretanado que hidrata en profundidad las maderas secas en ambiente marino y las protege de la humedad sin formar película."),
    "tixol-acryflex-acrilico": (
        "Tixol Acryflex: impermeabilizante acrílico de cubiertas",
        "Revestimiento acrílico impermeable de capa gruesa, sin asfaltos, para cubiertas y terrazas. Flexible y continuo, se adapta a las irregularidades."),
    "acryflex-pu-rugoso": (
        "Tixol Acryflex PU Rugoso: impermeabilizar bajo baldosa",
        "Membrana de poliuretano de textura rugosa para impermeabilizar antes de embaldosar: da agarre al mortero de las baldosas. También como acabado transitable."),
    "tixol-aditivo-x-arcilla-exterior": (
        "Tixol Aditivo X: Nature Arcilla para exterior",
        "Aditivo que refuerza la resistencia a la humedad y al frote de Tixol Nature Arcilla para usarla en exterior o zonas húmedas sin cambiar su aspecto."),
    "agua-mate-3f": (
        "Tixol Agua Mate 3F: pintura antimanchas al agua",
        "Pintura antimanchas al agua 3 en 1 para interior: aísla manchas, hace de fondo de adherencia y da el acabado mate. Tecnología catiónica."),
    "agua-satinado-3f": (
        "Tixol Agua Satinado 3F: antimanchas al agua satinado",
        "Pintura antimanchas al agua 3 en 1: aísla manchas, hace de fondo de adherencia y da un acabado satinado suave. Muy resistente, para interior y exterior."),
    "aislaqua-2f": (
        "Tixol Aislaqua 2F: pintura antimanchas mate al agua",
        "Pintura al agua que aísla manchas y da el acabado mate en una misma pintura. Resinas acrílicas de tecnología catiónica, para paredes y techos de interior."),
    "economic": (
        "Tixol Antimanchas Economic: aislante de manchas rápido",
        "Pintura antimanchas al disolvente de secado rápido: aísla las manchas y sirve a la vez de acabado. Resinas acrílicas, muy resistente en interior."),
    "barniz-acrilico-pu-finish-antirayado": (
        "Tixol PU Finish Antirayado: barniz 2K alto brillo",
        "Barniz acrílico alifático bicomponente de alto brillo con gran resistencia al rayado, para epoxi 3D, pavimentos decorativos continuos, mobiliario y barras."),
    "barniz-exterior": (
        "Tixol Barniz Exterior: barniz al agua para madera",
        "Barniz acrílico al agua para proteger y decorar madera de exterior e interior. Alta resistencia a la intemperie, gran transparencia y elasticidad."),
    "barniz-marino": (
        "Tixol Barniz Marino: barniz brillo para madera de barco",
        "Barniz brillo de resinas alquídicas uretanadas que protege las maderas expuestas en ambiente marino. Flexible: no se agrieta ni se pela."),
    "tixol-barniz-terrazas-anti-slip": (
        "Tixol Terrazas Anti Slip: barniz antideslizante madera",
        "Barniz de poliuretano al agua antideslizante para suelos de madera de exterior e interior: terrazas, tarimas y porches. Resiste la intemperie."),
    "barniz-terrazas-satinado": (
        "Tixol Barniz Terrazas: barniz para suelos de madera",
        "Barniz de poliuretano al agua satinado para suelos de madera de exterior e interior: terrazas, tarimas y porches. Resiste bien la intemperie."),
    "tixol-cera-desmoldeante": (
        "Tixol Cera Desmoldeante para resina epoxi",
        "Cera al agua para desmoldear piezas en coladas de epoxi 100 % sólidos y Epoxi 3D. Gran poder antiadherente sobre madera, formica, metal y PVC."),
    "tixol-crema-de-poliuretano-floor-tex": (
        "Tixol Crema PU Floor Tex: acabado microcemento texturado",
        "Crema de poliuretano al agua de aplicación a llana con acabado texturado tipo microcemento de grano medio. Del sistema Cement Floor, para suelos y paredes."),
    "disolvente": (
        "Tixol Disolvente: diluyente sin olor para pinturas",
        "Disolvente de hidrocarburos desaromatizado de bajo olor para diluir los productos Tixol al disolvente que lo indiquen y para limpiar las herramientas."),
    "tixol-endurecedor-parquet": (
        "Tixol Endurecedor Parquet: reticulante para barniz",
        "Endurecedor para Tixol Barniz Parquet: añadido al barniz, aumenta su resistencia al roce y al impacto en suelos de madera de alto tránsito."),
    "tixol-epo-roc-finish": (
        "Tixol Epo Roc Finish: mortero epoxi para reparar suelos",
        "Mortero epoxi bicomponente de cuarzo micronizado para reparar agujeros y desconchados en pavimentos, rellenos de hasta 1 cm. Sin retracción y muy duro."),
    "tixol-epoxi-3d-uv-protect": (
        "Tixol Epoxi 3D UV Protect: resina epoxi con filtro UV",
        "Resina epoxi bicomponente 100 % sólidos con protección UV, transparente o pigmentada, para pavimentos decorativos 3D y acabados continuos de alto brillo."),
    "tixol-epoxi-floor-primer": (
        "Tixol Epoxi Floor Primer: puente de unión sobre cerámica",
        "Resina epoxi 100 % sólidos muy fluida que hace de puente de unión sobre azulejo y cerámica sin poro, para cubrir después con epoxi o poliuretano."),
    "epoxi-standard-colors": (
        "Tixol Epoxi Standard Colors: suelo epoxi autonivelante",
        "Resina epoxi bicomponente 100 % sólidos autonivelante en colores estándar, para pavimentos continuos de garajes, naves, locales y suelos decorativos."),
    "tixol-esmalte-epoxi-agua": (
        "Tixol Esmalte Epoxi Agua: pintura epoxi para suelos",
        "Esmalte epoxi bicomponente en base agua para pintar pavimentos en capa fina: garajes, almacenes, talleres y locales interiores."),
    "tixol-esmalte-pu-finish": (
        "Tixol Esmalte PU Finish: esmalte poliuretano 2K RAL",
        "Esmalte de poliuretano alifático bicomponente en carta RAL, de acabado inalterable, para suelos y superficies que necesitan color y alta resistencia."),
    "tixol-fibra-elastic": (
        "Tixol Fibra Elastic: membrana con fibra para grietas",
        "Membrana acrílica elástica con fibra de vidrio para reparar juntas de dilatación, medias cañas y grietas de hasta 5 mm antes de impermeabilizar."),
    "tixol-hidromat-p900": (
        "Tixol HidroMat P900: pintura plástica mate interior",
        "Pintura acrílica mate al agua para paredes y techos de interior. Fácil de aplicar, buena cubrición y acabado uniforme para viviendas, oficinas y locales."),
    "tixol-impermeabilizante-termico-reflexivo": (
        "Tixol Térmico Reflexivo: impermeabilizante para tejados",
        "Membrana impermeabilizante acrílica de alta reflexión solar para cubiertas y terrazas: impermeabiliza y reduce el calor que entra. Sin disolventes."),
    "tixol-imprimacion-epoxi-al-agua-2-c": (
        "Tixol Imprimación Epoxi Agua 2C: anclaje sobre azulejo",
        "Imprimación epoxi bicomponente al agua para anclar sobre azulejos y cerámica de difícil adherencia. Consolida y sella antes de pintar o revestir."),
    "tixol-membrana-aislante-electrica": (
        "Tixol Membrana Aislante Eléctrica para metal",
        "Recubrimiento texturado al agua de resinas acrílicas y caucho reciclado para encapsular y proteger superficies metálicas. Apto en exterior, resiste los UV."),
    "mortero-de-cal-extrafino": (
        "Tixol Mortero de Cal Extrafino: enlucido de acabado",
        "Mortero de cal aérea CL 90 de acabado, con cal en pasta envejecida, para enlucidos finos de hasta 1 mm por capa. Natural y transpirable."),
    "tixol-nature-floor-grueso": (
        "Tixol Nature Floor Grueso: pavimento continuo de cal",
        "Mortero de cal hidráulica natural NHL 5 para pavimentos continuos de interior y exterior. Acabado muy natural y resistente al impacto y la abrasión."),
    "tixol-nature-protect-arcilla": (
        "Tixol Nature Protect Arcilla: sellador hidrofugante",
        "Sellador hidrofugante para proteger los acabados Nature Arcilla y Nature Wall sin cambiar su aspecto. Repele el agua y las manchas, en interior y exterior."),
    "cobre": (
        "Tixol Oxitec Cobre: revestimiento efecto óxido de cobre",
        "Revestimiento decorativo al agua con cargas metálicas para acabados de óxido de cobre en paredes. En pasta, listo al uso, a llana, rodillo o pistola."),
    "inox-fine": (
        "Tixol Oxitec Inox Fine: efecto acero inoxidable",
        "Revestimiento decorativo al agua con cargas metálicas para acabados de acero inoxidable en paredes. En pasta, listo al uso, a llana o pistola."),
    "oro": (
        "Tixol Oxitec Oro: revestimiento metalizado en oro",
        "Revestimiento decorativo al agua con cargas metálicas para acabados metalizados en oro en paredes y superficies. En pasta, listo al uso, a llana o pistola."),
    "primer-universal": (
        "Tixol Primer Universal: imprimación multisuperficie",
        "Imprimación y acabado 100 % acrílico al agua para superficies de difícil anclaje. Prepara soportes lisos para pintar después, en interior y exterior."),
    "protec-fer": (
        "Tixol Protec-Fer: protector de armaduras de forjados",
        "Mortero alcalino inhibidor de la corrosión para proteger el acero de las armaduras al reparar forjados de hormigón con el hierro a la vista."),
    "tixol-pu-finish-extreme": (
        "Tixol PU Finish Extreme: barniz PU sin disolventes",
        "Barniz de poliuretano monocomponente 100 % sólidos, sin disolventes, de gran resistencia al rayado. No amarillea. Mate o satinado, interior y exterior."),
    "tixol-pu-finish-water-extreme-satinado": (
        "Tixol PU Finish Water Extreme Satinado: barniz al agua",
        "Barniz de poliuretano bicomponente al agua, satinado, para proteger microcemento y pavimentos continuos. Resiste el impacto, la abrasión y los químicos."),
    "tixol-satinee-lion": (
        "Tixol Satinée Lion: pintura satinada al agua",
        "Pintura satinada al agua muy resistente y fácil de aplicar, para paredes de interior y, en blanco, también exterior. Resiste el amarilleo."),
    "tecnoplac": (
        "Tixol Tecnoplac: pintura para renovar falsos techos",
        "Restaurador de falsos techos de placas y techos técnicos: renueva el aspecto de las placas sin tener que cambiarlas. Para oficinas, locales y comercios."),
    "corcho-cementoso": (
        "Tixol Corcho Cementoso: membrana de corcho para fachadas",
        "Membrana cementosa con corcho natural para impermeabilizar y aislar fachadas, cubiertas y terrazas. Ayuda a romper el puente térmico."),
    "tixol-thermo-corcho-natural-proyectado-fino": (
        "Tixol Corcho Natural Proyectado Fino: revestimiento",
        "Revestimiento de corcho natural proyectado de grano fino, al agua, para fachadas y cubiertas: mejora el aislamiento térmico y acústico e impermeabiliza."),
    "tixol-thermo-corcho-proyectado-fino": (
        "Tixol Thermo Corcho Proyectado Fino para fachadas",
        "Revestimiento de corcho proyectado de grano fino con resinas acrílicas al agua para fachadas y cubiertas: aislamiento térmico, acústico e impermeable."),
    "thermo-masilla-f": (
        "Tixol Thermo Masilla F: masilla aislante térmica",
        "Masilla lista al uso con perlita y microesferas huecas de vidrio que aporta aislamiento térmico complementario en paredes de interior y exterior."),
    "thermo-mortero-g": (
        "Tixol Thermo Mortero G: revoco aislante con corcho",
        "Mortero de cemento, cal hidráulica natural y corcho triturado para revocos aislantes en paredes y techos: mejor comportamiento térmico y acústico."),
    "thermo-mortero-g-porex": (
        "Tixol Thermo Mortero G.Porex: mortero térmico grueso",
        "Mortero térmico de cemento, cal hidráulica y poliestireno reciclado para revocos aislantes de 30 a 100 mm. Transpirable, interior y exterior."),
    "tixol-top-level": (
        "Tixol Top Level: autonivelante cementoso de 5 a 15 mm",
        "Autonivelante cementoso monocomponente que rellena de 5 a 15 mm antes de pintar con epoxi o poliuretano, de revestir o del microcemento Cement Floor."),
    "top-nivelador": (
        "Tixol Top Nivelador: imprimación para pladur",
        "Imprimación al agua que iguala la absorción de placas de cartón yeso y yesos proyectados: al pintar no se notan las juntas ni las reparaciones. Interior."),
    "aceite-protector-antimanchas": (
        "Tixol Wood Aceite Antimanchas: aceite para madera",
        "Aceite para nutrir y proteger de las manchas la madera virgen sin tratar, también maderas exóticas y tropicales. Realza el tono natural de la madera."),
    "lasur-satinado": (
        "Tixol Wood Lasur Satinado: lasur al agua para madera",
        "Lasur acrílico al agua, incoloro o en tonos naturales, que protege la madera de los rayos UV y la intemperie, e iguala y decora su color. Acabado satinado."),
    # ---------- Scalp ----------
    "scalp-aqua-05": (
        "Scalp Aqua 05: desengrasante extra concentrado",
        "Limpiador desengrasante muy concentrado y de acción rápida para fachadas, construcción e industria. Apto para aplicar con dron en grandes superficies."),
    "scalp-aqua-08": (
        "Scalp Aquanet 08: desengrasante para suelos y baldosas",
        "Detergente desengrasante concentrado para suelos de baldosa, gres y superficies minerales o sintéticas. Sin olor y sin aclarado. Construcción e industria."),
    "aquafuge-18": (
        "Scalp Aquafuge 18: hidrofugante para piedra y fachadas",
        "Hidrofugante de silicona al agua para fachadas, tejados y piedra (ideal para piedra azul). Efecto perlante, incoloro y sin olor: no cambia el aspecto."),
    "scalp-aquafuge-pro": (
        "Scalp Aquafuge Pro: hidrofugante multisuperficie",
        "Hidrofugante al agua incoloro con fuerte efecto perlante para fachadas y materiales porosos. No cambia el aspecto, sin disolventes y pulverizable."),
    "scalp-batinet-3100": (
        "Scalp Batinet 3100: limpiador e hidrófugo para tejados",
        "Producto 2 en 1 concentrado para tejados y fachadas: limpia la suciedad grasa, las manchas negras y la contaminación, y deja un tratamiento hidrófugo."),
    "decapantes-scalpex-ae-nw": (
        "Scalpex AE NW: decapante de pintura en aerosol",
        "Decapante en aerosol de espuma compacta para quitar pintura de metal, madera y hormigón, y grafitis en superficies brutas. Ideal en sitios difíciles."),
    "scalp-despega-papel": (
        "Scalp Despega Papel: quitar papel pintado fácilmente",
        "Producto concentrado para despegar papel pintado normal o vinílico: se diluye en agua, se aplica y en 10-30 minutos el papel sale con espátula."),
    "scalp-ep-protect": (
        "Scalp EP Protect: barniz antigrafiti permanente",
        "Barniz monocomponente permanente que protege fachadas y superficies pintadas de los grafitis y la suciedad. No da brillo: deja el soporte natural."),
    "scalp-facanet-pae": (
        "Scalp Facanet PAE: limpiador desincrustante de fachadas",
        "Limpiador desincrustante sin cloro y sin aclarado para fachadas, tejados, paredes y suelos exteriores. Quita la contaminación y la suciedad. Apto con dron."),
    "scalp-limpiador-fachadas-2": (
        "Scalp Limpiador Fachadas 2: para materiales con sílice",
        "Limpiador de fachadas muy potente y rápido, especial para materiales con alto contenido de sílice como granito o arenisca. Se aclara con agua a presión."),
    "scalp-mineralizante-2016": (
        "Scalp Mineralizante 2016: consolidante de piedra",
        "Consolidante mineralizante con silicato de etilo para piedras y enlucidos minerales degradados. No cambia su aspecto ni su transpirabilidad. Pulverizable."),
    "scalp-mineralizante-94": (
        "Scalp Mineralizante 94: consolidante silicato de etilo",
        "Consolidante con silicato de etilo para piedras y enlucidos minerales que se disgregan. No cambia el aspecto ni la transpirabilidad."),
    "scalp-peel-off": (
        "Scalp Peel-Off: protección temporal pulverizable",
        "Película pelable en spray que protege paredes, suelos y objetos durante la obra; luego se retira de una pieza. Más rápida que tapar con plástico. Al agua."),
    "scalp-primer-magic": (
        "Scalp Primer Magic: imprimación para antigrafiti",
        "Imprimación al agua incolora que sella soportes porosos antes de Scalp Protec Magic y evita el aspecto mojado. Secado rápido, inodora y microporosa."),
    "scalp-pronet": (
        "Scalp Pronet: limpiador desengrasante polivalente",
        "Limpiador desengrasante concentrado para exterior, rápido y polivalente: fachadas, suelos y superficies de obra. Olor ligero y bajo contenido en COV."),
    "scalp-protect-magic": (
        "Scalp Protec Magic: antigrafiti permanente transparente",
        "Protección antigrafiti permanente monocomponente que permite quitar más de 100 grafitis del mismo soporte. Transparente, no amarillea y resiste los UV."),
    "scalp-protect-wa67": (
        "Scalp Protect WA67: antigrafiti de cera vegetal",
        "Protección antigrafiti incolora y mate de cera vegetal, renovable: el grafiti se va con la cera y se vuelve a aplicar. Sin disolventes."),
    "scalp-scalpex-sd": (
        "Scalpex SD+: decapante rápido para fachadas",
        "Decapante sin cloruro de metileno para quitar pinturas, impermeabilizantes, revestimientos plásticos y grafitis de fachadas. No gotea: ideal en vertical."),
    "scalpfuge-32": (
        "Scalpfuge 32: inyección contra humedad por capilaridad",
        "Producto de inyección al agua contra la humedad que sube por capilaridad en muros: se inyecta en taladros en la base del muro. Correctivo y preventivo."),
    "scalp-scalpfuge-antimousse": (
        "Scalpfuge Antimousse: hidrofugante para tejados",
        "Hidrofugante al agua de nueva generación para el tratamiento preventivo de fachadas y tejados, que se aplica después de limpiar bien el soporte."),
    "scalpfuge-color": (
        "Scalpfuge Color: hidrófugo con color para hormigón",
        "Renovador hidrofugante teñido para tejados, fachadas, paredes y suelos de hormigón: protege del agua y las manchas y renueva el color. En 11 colores."),
    "scalp-scalpfuge-pro": (
        "Scalpfuge Pro: hidrofugante siloxano para fachadas",
        "Hidrofugante al agua de polisiloxano y silano, no filmógeno, para revestimientos plásticos, fachadas y tejados. Fuerte efecto perlante, limita la suciedad."),
    "scalp-scalpik-decapsec-nw": (
        "Scalpik Décap'Sec NW: decapante de barniz para madera",
        "Decapante líquido sin cloruro de metileno para quitar pinturas, lasures y barnices de la madera. Sin aclarado y sin ennegrecerla: se repinta enseguida."),
    "scalp-scalpnet-edj28": (
        "Scalpnet EDJ28: quitar sombras de grafiti",
        "Decolorante para eliminar los restos o «sombras» persistentes que deja un grafiti tras la limpieza. Adaptado a superficies verticales como fachadas."),
    "scalpox-as-2": (
        "Scalpox AS 2: barrera epoxi antihumedad y antisalitre",
        "Barrera epoxi bicomponente que bloquea la humedad, las eflorescencias y el salitre en paredes y techos. Adhiere en soporte húmedo, sin disolventes."),
    "scalp-sensitive-limpiador-antigrafiti": (
        "Scalp Sensitive: limpiador de grafitis delicado",
        "Limpiador líquido para quitar grafitis de superficies protegidas con antigrafiti y de soportes delicados sin dañar el fondo. Rápido y apto en vertical."),
    "solnet": (
        "Scalp Sol'Net: limpiador ácido de restos de cemento",
        "Limpiador profesional ácido para eliminar velos de cemento y lechadas en baldosas y suelos tras la obra. Rápido, concentrado, olor suave y bajo en COV."),
    "scalp-teja-clean": (
        "Scalp Teja Clean: limpiador para tejas y tejados",
        "Limpiador desincrustante potente para tejas y materiales de construcción: elimina la suciedad y la contaminación y alarga la vida útil del tejado."),
    "scalp-vernasol-pu31": (
        "Scalp Vernasolv PU31: antigrafiti permanente poliuretano",
        "Protección antigrafiti permanente de poliuretano al disolvente, satinada o brillante. Impide que la pintada se agarre y permite limpiarla con facilidad."),
    "verneau-pu16": (
        "Scalp Vernaeau PU16: antigrafiti de poliuretano al agua",
        "Barniz antigrafiti permanente de poliuretano al agua, incoloro, mate o brillante. Admite unas 50 limpiezas, no cambia el aspecto y deja transpirar."),
    "scalp-waterproof-barrier": (
        "Scalp WaterProof Barrier: membrana para goteras",
        "Membrana híbrida con fibras, lista al uso, para reparar goteras y reforzar juntas y grietas de hasta 3 mm en tejados y terrazas. Elástica."),
    # ---------- Supertape ----------
    "box-palet": (
        "Supertape Box Palet: protecciones adhesivas Plus",
        "Presentación en box palet de las protecciones adhesivas Supertape gama Plus, para obra y pintura profesional. Consulta disponibilidad."),
    "cinta-krepp": (
        "Cinta Krepp Supertape: cinta de carrocero para pintar",
        "Cinta de papel Krepp Supertape de 60 °C para enmascarar al pintar paredes, marcos y rodapiés. Para obra, decoración y pintura profesional."),
    "papel-cinta-adhesiva": (
        "Supertape Papel + Cinta Adhesiva para enmascarar",
        "Papel con cinta adhesiva incorporada para tapar al pintar: más rápido de colocar y ahorra cinta. Resistente y hecho con papel reciclado y reciclable."),
    "plastico-con-cinta": (
        "Supertape Plástico con Cinta: protección al pintar",
        "Plástico de protección con cinta Krepp de 80 °C incorporada para cubrir suelos, muebles y paredes al pintar. Con carga electrostática y corte manual recto."),
    "proteccion-con-adhesivo": (
        "Supertape Protección con Adhesivo para obra",
        "Protección adhesiva Supertape gama Plus para cubrir superficies en obra, con banda adhesiva central, lateral o central y lateral. Tres referencias."),
    "proteccion-especial-mas-plastico-antideslizante-2-capas": (
        "Supertape papel antideslizante 2 capas para suelos",
        "Papel de protección de suelos con plástico antideslizante: absorbe sin traspasar y no resbala. Hecho con papel reciclado. En gama Basic y Plus."),
    "proteccion-especial-mas-plastico-antideslizante-3-capas": (
        "Supertape protección acolchada 3 capas para suelos",
        "Protección de suelos acolchada de 3 capas con film antideslizante para albañilería y suelos delicados: absorbe sin romperse y amortigua los golpes."),
}

for t, d in SEO.values():
    assert len(t) <= 56, (len(t), t)
    assert 120 <= len(d) <= 155, (len(d), d)
    assert "potab" not in d.lower() and "biocid" not in d.lower(), d

path = sys.argv[1]
data = json.load(open(path, encoding="utf-8"))
by = {p["slug"]: p for p in data}
for s in SEO:
    assert s in by, s
for s, (t, d) in SEO.items():
    assert not by[s].get("seoTitle"), f"{s} ya tiene seoTitle"
    by[s]["seoTitle"] = t
    by[s]["seoDesc"] = d
open(path, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
print(f"{len(SEO)} títulos y descripciones")
