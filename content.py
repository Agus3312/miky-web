# -*- coding: utf-8 -*-
"""Contenido de la web de Miqueas Block. Editar acá y correr run.py (o build.py)."""

BASE_URL = "https://miqueas-block.vercel.app"
NAME = "Miqueas Block"
PERSON = "Miqueas Gabriel Block"
PHONE_E164 = "+5493484505497"
WA = "5493484505497"
PHONE_SHOW = "3484 50-5497"
PAPA = "Marcos"
PAPA_WA = "5491130810847"
PAPA_E164 = "+5491130810847"
PAPA_SHOW = "11 3081-0847"
BASE_TOWN = "Loma Verde"

ZONAS_ESCOBAR = ["Belén de Escobar", "Loma Verde", "Garín", "Ingeniero Maschwitz",
                 "Matheu", "Maquinista Savio"]
ZONAS_CERCA = ["Pilar", "Del Viso", "Tigre", "Benavídez", "Nordelta", "Campana",
               "Los Cardales", "Capilla del Señor"]

# Orden de los servicios en la pared de bloques
SERVICIOS = [
    ("electricista-escobar", "Electricidad", "Instalaciones, tableros, tomas y luminarias"),
    ("plomero-escobar", "Plomería", "Pérdidas, cañerías, baños y cocinas"),
    ("pintor-de-casas-escobar", "Pintura", "Interiores, frentes, rejas y aberturas"),
    ("albanil-escobar", "Albañilería", "Refacciones, revoques y durlock"),
    ("colocacion-de-pisos-escobar", "Pisos y revestimientos", "Cerámicos y porcelanatos"),
    ("impermeabilizacion-de-techos-escobar", "Techos", "Impermeabilización y filtraciones"),
    ("herrero-escobar", "Herrería", "Rejas, portones y soldadura"),
]

CONFIANZA = [
    ("Visita y presupuesto sin cargo", "Vamos a ver el trabajo y te pasamos el precio sin costo."),
    ("Seguro para barrios cerrados", "Entramos a barrios privados y countries con el seguro que pide la guardia."),
    ("Todos los oficios", "Electricidad, plomería, pintura, albañilería y herrería con un solo contacto."),
    ("Padre e hijo", "Miqueas tiene 5 años de oficio y su papá, Marcos, 20. Trabajan juntos."),
]

VALORAN = [
    ("Prolijidad", "Terminaciones parejas, sin manchas ni rebabas."),
    ("Puntualidad", "Llegamos el día y a la hora que acordamos."),
    ("Limpieza", "Al terminar, la casa queda limpia."),
    ("Rapidez", "Al ser dos, los trabajos se terminan antes."),
]

TRABAJOS = [
    ("interior-1", 560, 420, "Living pintado, con revestimiento de madera verde"),
    ("interior-2", 480, 640, "Dormitorio pintado, con revestimiento de madera verde"),
    ("frente-1", 420, 560, "Frente de casa pintado en gris"),
    ("frente-2", 420, 560, "Frente de casa en barrio cerrado"),
    ("pileta-noche", 420, 560, "Pileta terminada, con borde y luces"),
    ("salon-pintado", 560, 420, "Salón pintado, listo para entregar"),
    ("frente-despues", 560, 420, "Frente revocado y pintado, con ventana nueva"),
    ("fachada", 420, 560, "Fachada terminada en barrio cerrado"),
]

HOME = {
    "title": "Electricista, Plomero, Pintor y Albañil en Escobar | Miqueas Block",
    "desc": "Arreglos del hogar en Escobar, Loma Verde, Garín y Maschwitz: electricidad, "
            "plomería, pintura, albañilería y herrería. Visita y presupuesto sin cargo.",
    "h1": "Electricista, plomero, pintor y albañil en Escobar",
    "lead": "Somos Miqueas y su papá, Marcos, padre e hijo de Loma Verde. Hacemos la electricidad, "
            "la plomería, la pintura, la albañilería y la herrería de tu casa, así que no tenés que "
            "coordinar con un gremio distinto para cada cosa.",
    "faqs": [
        ("¿Cuánto cobran?",
         "Depende del trabajo: no es lo mismo cambiar un toma que rehacer la instalación de una casa. "
         "Por eso cada trabajo se presupuesta por separado. La visita y el presupuesto son sin cargo: "
         "mandanos fotos o un video por WhatsApp, o coordinamos un día para ir a verlo."),
        ("¿Hacen trabajos chicos?",
         "Sí. Un enchufe que no anda, una canilla que gotea o una pared para retocar también se hacen."),
        ("¿Trabajan en barrios cerrados?",
         "Sí. Tenemos el seguro que piden en la guardia para entrar a barrios privados y countries. "
         "Avisanos el barrio y lo gestionamos antes de ir."),
        ("¿En qué zonas trabajan?",
         "Principalmente en el partido de Escobar: Belén de Escobar, Loma Verde, Garín, Ingeniero "
         "Maschwitz, Matheu y Maquinista Savio. También vamos a Pilar, Tigre, Campana y alrededores."),
        ("¿Pueden hacer una obra completa, como un baño?",
         "Sí, y es donde más se nota la ventaja: demolición, cañerías, electricidad, revestimientos y "
         "pintura los hacemos nosotros, sin esperar a otros gremios."),
    ],
}

PAGES = {
"electricista-escobar": {
    "short": "Electricidad",
    "title": "Electricista en Escobar a Domicilio | Miqueas Block",
    "desc": "Electricista a domicilio en Escobar, Loma Verde, Garín y Maschwitz. Instalaciones eléctricas, "
            "tableros, disyuntor y pilar de luz. Visita sin cargo.",
    "h1": "Electricista en Escobar",
    "service": "Electricista",
    "lead": "Instalaciones eléctricas nuevas, arreglos y ampliaciones en casas de Escobar y alrededores. "
            "Miqueas trabaja con su papá, así que también resolvemos la "
            "pared, el cielorraso o la pintura que se toca al pasar cables.",
    "sections": [
        ("Qué hacemos", [
            ["Instalaciones eléctricas completas en casas nuevas o para rehacer una vieja",
             "Cambio de cables viejos o recalentados",
             "Tableros: armado, cambio y ordenamiento de circuitos",
             "Disyuntor diferencial y llaves térmicas",
             "Puesta a tierra con jabalina",
             "Pilar de luz para la conexión del medidor",
             "Tomas, llaves, bocas nuevas y circuitos para aire acondicionado",
             "Iluminación LED, ventiladores de techo y luces exteriores",
             "Búsqueda y arreglo de fallas: lo que salta, lo que no prende, lo que hace chispa"],
        ]),
        ("Cuándo conviene llamar a un electricista", [
            "Si salta la térmica o el disyuntor seguido, si un toma o un cable se calienta, si hay olor a "
            "quemado o si la casa tiene más de 25 años y nunca se revisó la instalación, conviene que la vea "
            "un electricista. Muchas veces el problema es un circuito sobrecargado: hoy se usan aires, "
            "anafes y termotanques eléctricos que la instalación original no tenía en cuenta.",
        ]),
        ("Cómo trabajamos", [
            "Nos mandás por WhatsApp fotos del tablero o del problema y una descripción corta. Con eso te "
            "pasamos un presupuesto o coordinamos una visita, las dos cosas sin cargo. Si al abrir una pared hay que "
            "revocar o pintar, lo hacemos nosotros y el lugar queda terminado y limpio.",
        ]),
    ],
    "faqs": [
        ("¿Cuánto cobra un electricista en Escobar?",
         "Depende de lo que haya que hacer, los materiales y el estado de la instalación. Cada trabajo "
         "se presupuesta por separado y la visita y el presupuesto son sin cargo."),
        ("¿Hacen el pilar de luz?",
         "Sí, armamos el pilar para la conexión del medidor. Como también hacemos albañilería, el pilar "
         "queda terminado completo."),
        ("¿Por qué salta el disyuntor?",
         "Suele ser una fuga a tierra: un artefacto con falla, humedad en una caja o un cable dañado. "
         "No conviene puentearlo, porque es lo que te protege de una descarga. Hay que encontrar la falla."),
        ("¿Trabajan en barrios cerrados?",
         "Sí, tenemos el seguro que piden para ingresar a barrios privados y countries."),
    ],
},
"plomero-escobar": {
    "short": "Plomería",
    "title": "Plomero en Escobar: Pérdidas y Cañerías | Miqueas Block",
    "desc": "Plomero en Escobar, Loma Verde, Garín y Maschwitz. Pérdidas de agua, cambio de cañerías, "
            "desagües, baños y cocinas. Presupuesto sin cargo.",
    "h1": "Plomero en Escobar",
    "service": "Plomero",
    "lead": "Arreglamos pérdidas, cambiamos cañerías y hacemos la plomería de baños y cocinas en Escobar "
            "y alrededores. Como también somos albañiles, rompemos lo justo y dejamos la pared o el piso "
            "terminados.",
    "sections": [
        ("Qué hacemos", [
            ["Búsqueda y arreglo de pérdidas de agua",
             "Cambio de cañerías de agua fría y caliente",
             "Desagües y cloacas: arreglo, cambio y desagües tapados",
             "Instalación de inodoros, bidets, vanitorys, piletas y griferías",
             "Cambio de depósitos, flotantes y válvulas",
             "Tanques de agua: instalación, conexión y cambio de flotante",
             "Bombas presurizadoras y bombas de agua",
             "Plomería completa para baños y cocinas nuevos o a remodelar"],
        ]),
        ("Señales de una pérdida escondida", [
            "Una factura de agua más alta de lo normal, una mancha de humedad que crece, azulejos flojos, "
            "el piso que se levanta o una bomba que arranca sola cuando nadie usa agua son señales típicas "
            "de una pérdida. Cuanto antes se encuentra, menos hay que romper.",
        ]),
        ("Un solo contacto para todo el arreglo", [
            "El problema de una pérdida casi nunca termina en el caño: después hay que revocar, poner el "
            "cerámico y pintar. Nosotros hacemos todo eso, así que no quedás esperando a otro gremio con la "
            "pared abierta.",
        ]),
    ],
    "faqs": [
        ("¿Cuánto cobra un plomero en Escobar?",
         "Depende del trabajo y de los materiales. Mandanos fotos o un video por WhatsApp y te pasamos "
         "el presupuesto sin cargo."),
        ("¿Hacen instalaciones de gas?",
         "No. Para gas hace falta un gasista matriculado. Nosotros hacemos agua, desagües y todo lo demás."),
        ("¿Remodelan el baño completo?",
         "Sí: cañerías, electricidad, revestimientos, sanitarios y pintura. Lo hacemos todo nosotros."),
        ("¿Trabajan en barrios cerrados?",
         "Sí, tenemos el seguro que piden para ingresar a barrios privados y countries."),
    ],
},
"pintor-de-casas-escobar": {
    "short": "Pintura",
    "title": "Pintor de Casas en Escobar | Miqueas Block",
    "desc": "Pintor de casas en Escobar, Loma Verde, Garín y Maschwitz. Pintura de interiores y frentes, "
            "rejas y aberturas. Presupuesto sin cargo.",
    "h1": "Pintor de casas en Escobar",
    "service": "Pintor",
    "lead": "Pintamos interiores, frentes, rejas y aberturas en casas de Escobar y alrededores. Lo que más "
            "nos elogian es la terminación: paredes parejas, cortes derechos y la casa limpia al irnos.",
    "sections": [
        ("Qué hacemos", [
            ["Pintura de interiores: paredes, cielorrasos y molduras",
             "Pintura de frentes y paredes exteriores",
             "Enduido, lijado y reparación de fisuras antes de pintar",
             "Tratamiento de paredes con humedad y hongos",
             "Rejas, portones y aberturas con esmalte sintético",
             "Barnizado de maderas",
             "Pintura de techos e impermeabilización (ver página de techos)"],
        ]),
        ("La preparación es la mitad del trabajo", [
            "Una pintura que dura depende de lo que se hace antes: tapar fisuras, sacar la pintura floja, "
            "tratar la humedad y aplicar fijador. Si una pared tiene humedad, la pintura nueva se vuelve a "
            "manchar en unos meses; por eso primero buscamos la causa. Como también somos albañiles y "
            "plomeros, podemos arreglarla.",
        ]),
        ("Cuidamos tu casa", [
            "Cubrimos pisos y muebles, encintamos zócalos y aberturas, y al terminar limpiamos. "
            "La visita y el presupuesto son sin cargo.",
        ]),
    ],
    "faqs": [
        ("¿Cuánto cuesta pintar una casa en Escobar?",
         "Depende de los metros, del estado de las paredes y de la pintura que se use. Cada trabajo se "
         "presupuesta por separado y la visita y el presupuesto son sin cargo."),
        ("¿Ustedes compran la pintura?",
         "Lo acordamos en el presupuesto: podemos recomendarte qué comprar y cuánto, o encargarnos nosotros."),
        ("¿Pintan con la casa habitada?",
         "Sí. Trabajamos por ambientes y protegemos muebles y pisos."),
        ("¿Trabajan en barrios cerrados?",
         "Sí, tenemos el seguro que piden para ingresar a barrios privados y countries."),
    ],
},
"albanil-escobar": {
    "short": "Albañilería",
    "title": "Albañil en Escobar: Refacciones y Durlock | Miqueas Block",
    "desc": "Albañil en Escobar, Loma Verde, Garín y Maschwitz. Refacciones, revoques, "
            "baños, cocinas y durlock. Presupuesto sin cargo.",
    "h1": "Albañil en Escobar",
    "service": "Albañil",
    "lead": "Refacciones, ampliaciones chicas y arreglos de albañilería en Escobar y alrededores. Padre e "
            "hijo, con 20 y 5 años de oficio, y la ventaja de hacer también la electricidad, la plomería y "
            "la pintura de la obra.",
    "sections": [
        ("Qué hacemos", [
            ["Refacciones y reparaciones en general",
             "Paredes de ladrillo y bloque",
             "Revoques gruesos y finos, interiores y exteriores",
             "Contrapisos y carpetas",
             "Reparación de humedad en paredes",
             "Remodelación de baños y cocinas completos",
             "Durlock: tabiques, cielorrasos y revestimientos",
             "Colocación de pisos y revestimientos (ver página de pisos)"],
        ]),
        ("Durlock", [
            "Hacemos tabiques para dividir ambientes, cielorrasos suspendidos y revestimientos de pared con "
            "placas de durlock. Es rápido, limpio y no carga la estructura. Dentro del tabique pasamos la "
            "electricidad y lo dejamos listo para pintar.",
        ]),
        ("Remodelar un baño sin coordinar cinco gremios", [
            "En una remodelación de baño se cruzan albañil, plomero, electricista, colocador y pintor. "
            "Cuando son distintas personas, cada uno espera al otro y la obra se estira. Nosotros hacemos "
            "todo, en orden, y te entregamos el baño terminado y limpio.",
        ]),
    ],
    "faqs": [
        ("¿Cuánto cobra un albañil en Escobar?",
         "Depende del trabajo: algunos se cotizan por metro y otros por trabajo terminado. El presupuesto "
         "es sin cargo y te lo pasamos por WhatsApp."),
        ("¿Hacen obras chicas?",
         "Sí, desde arreglar un revoque hasta remodelar un baño o una cocina."),
        ("¿Hacen construcción en seco con steel frame?",
         "Hacemos durlock: tabiques, cielorrasos y revestimientos."),
        ("¿Trabajan en barrios cerrados?",
         "Sí, tenemos el seguro que piden para ingresar a barrios privados y countries."),
    ],
},
"colocacion-de-pisos-escobar": {
    "short": "Pisos y revestimientos",
    "title": "Colocación de Pisos en Escobar | Miqueas Block",
    "desc": "Colocación de cerámicos, porcelanatos y revestimientos en Escobar, Loma Verde, Garín y "
            "Maschwitz. Presupuesto sin cargo.",
    "h1": "Colocación de pisos y revestimientos en Escobar",
    "service": "Colocación de pisos y revestimientos",
    "lead": "Colocamos cerámicos, porcelanatos y revestimientos en pisos y paredes de casas de Escobar y "
            "alrededores. Si hace falta, preparamos antes la carpeta para que el piso quede nivelado.",
    "sections": [
        ("Qué hacemos", [
            ["Pisos de cerámico y porcelanato, interiores y exteriores",
             "Revestimientos de baños y cocinas",
             "Zócalos",
             "Carpetas y nivelación antes de colocar",
             "Retiro de pisos viejos",
             "Pastinado y terminación"],
        ]),
        ("Un buen piso empieza abajo", [
            "Un porcelanato grande sobre una carpeta despareja suena hueco, se mueve o se quiebra. Antes de "
            "colocar revisamos el nivel y, si hace falta, hacemos la carpeta. Respetamos las juntas que "
            "pide cada material y usamos el pegamento adecuado para el formato.",
        ]),
        ("Baños y cocinas completos", [
            "Si el cambio de piso o revestimiento es parte de una remodelación, también hacemos la plomería, "
            "la electricidad y la pintura, así no dependés de otros.",
        ]),
    ],
    "faqs": [
        ("¿Cuánto cuesta colocar porcelanato en Escobar?",
         "Depende de los metros, del formato de la pieza y de si hay que preparar el contrapiso. "
         "La visita y el presupuesto son sin cargo."),
        ("¿Se puede colocar piso sobre piso?",
         "A veces sí, si el piso de abajo está firme y nivelado y la altura de las puertas lo permite. "
         "Lo vemos en cada caso."),
        ("¿Trabajan en barrios cerrados?",
         "Sí, tenemos el seguro que piden para ingresar a barrios privados y countries."),
    ],
},
"impermeabilizacion-de-techos-escobar": {
    "short": "Techos",
    "title": "Impermeabilización de Techos en Escobar | Miqueas Block",
    "desc": "Impermeabilización de techos y reparación de filtraciones y goteras en Escobar, Loma Verde, "
            "Garín y Maschwitz. Presupuesto sin cargo.",
    "h1": "Impermeabilización de techos en Escobar",
    "service": "Impermeabilización de techos",
    "lead": "Impermeabilizamos techos y terrazas y reparamos filtraciones en casas de Escobar y alrededores. "
            "Después arreglamos y pintamos el cielorraso que quedó manchado por la humedad.",
    "sections": [
        ("Qué hacemos", [
            ["Impermeabilización de losas y terrazas",
             "Membrana líquida",
             "Membrana asfáltica",
             "Reparación de goteras y filtraciones",
             "Sellado de uniones, babetas y encuentros con paredes",
             "Arreglo y pintura de cielorrasos con manchas de humedad"],
        ]),
        ("Antes de impermeabilizar", [
            "Una membrana nueva sobre una superficie con fisuras, polvo o agua estancada dura poco. "
            "Primero limpiamos, reparamos grietas y revisamos las pendientes y los desagües. Recién ahí "
            "aplicamos la impermeabilización.",
        ]),
        ("Del techo al cielorraso", [
            "Cuando una filtración ya manchó el techo de adentro, también reparamos el yeso o el revoque y "
            "lo pintamos. Así el problema se resuelve completo con un solo presupuesto.",
        ]),
    ],
    "faqs": [
        ("¿Cuándo conviene impermeabilizar?",
         "Con tiempo seco y antes de la temporada de lluvias. Si ya hay una gotera, cuanto antes mejor, "
         "porque el agua daña el revoque y la instalación eléctrica."),
        ("¿Membrana líquida o asfáltica?",
         "Depende del techo, de si se camina y del estado de la superficie. Lo vemos en el presupuesto, "
         "que es sin cargo."),
        ("¿Trabajan en barrios cerrados?",
         "Sí, tenemos el seguro que piden para ingresar a barrios privados y countries."),
    ],
},
}

PAGES["herrero-escobar"] = {
    "short": "Herrería",
    "title": "Herrero en Escobar: Rejas y Portones | Miqueas Block",
    "desc": "Herrería en Escobar, Loma Verde, Garín y Maschwitz: rejas, portones, barandas, soldadura y "
            "reparaciones. Visita y presupuesto sin cargo.",
    "h1": "Herrero en Escobar",
    "service": "Herrería",
    "lead": "Hacemos y reparamos rejas, portones, barandas y estructuras de hierro en casas de Escobar y "
            "alrededores. Y como también pintamos, el trabajo queda terminado con antióxido y esmalte.",
    "sections": [
        ("Qué hacemos", [
            ["Rejas para ventanas y puertas",
             "Portones y puertas de hierro",
             "Barandas para escaleras y balcones",
             "Soldadura y reparación de piezas rotas o flojas",
             "Arreglo de bisagras, cerrojos y rieles de portones",
             "Lijado, antióxido y pintura de rejas y portones"],
        ]),
        ("Hierro que dura", [
            "El enemigo del hierro es el óxido. Por eso, en cada trabajo nuevo o reparación, limpiamos, "
            "aplicamos antióxido y terminamos con esmalte sintético. Si la reja va amurada, también hacemos "
            "la albañilería y dejamos la pared reparada.",
        ]),
    ],
    "faqs": [
        ("¿Cuánto cuesta una reja o un portón en Escobar?",
         "Depende de las medidas, el diseño y el material. La visita para medir y el presupuesto son sin cargo."),
        ("¿Reparan portones que ya están hechos?",
         "Sí: soldaduras, bisagras, rieles y pintura."),
        ("¿Trabajan en barrios cerrados?",
         "Sí, tenemos el seguro que piden para ingresar a barrios privados y countries."),
    ],
}

ZONA = {
    "slug": "zonas/garin-maschwitz",
    "short": "Garín y Maschwitz",
    "title": "Electricista y Plomero en Garín y Maschwitz | Miqueas Block",
    "desc": "Arreglos del hogar en Garín e Ingeniero Maschwitz: electricidad, plomería, pintura, "
            "albañilería, pisos, techos y herrería, también en barrios cerrados.",
    "h1": "Arreglos del hogar en Garín e Ingeniero Maschwitz",
    "lead": "Garín e Ingeniero Maschwitz están cerca de Loma Verde, donde vivimos. Hacemos "
            "electricidad, plomería, pintura, albañilería, pisos, techos y herrería en casas y en barrios cerrados "
            "de las dos localidades.",
    "sections": [
        ("Barrios cerrados de la zona", [
            "En Maschwitz y Garín hay muchos barrios privados. Tenemos "
            "el seguro que piden en la guardia para entrar. Pasanos el nombre del barrio y gestionamos el "
            "ingreso antes de ir.",
        ]),
        ("Qué hacemos en Garín y Maschwitz", [
            ["Electricidad: instalaciones, tableros, disyuntor, pilar de luz, tomas e iluminación",
             "Plomería: pérdidas de agua, cañerías, desagües, baños y cocinas",
             "Herrería: rejas, portones, barandas y soldadura",
             "Pintura de interiores, frentes, rejas y aberturas",
             "Albañilería: refacciones, revoques, contrapisos y durlock",
             "Colocación de cerámicos, porcelanatos y revestimientos",
             "Impermeabilización de techos y reparación de filtraciones"],
        ]),
        ("Un contacto para todo", [
            "En vez de buscar un electricista, un plomero y un pintor por separado, nos escribís a nosotros. "
            "Somos padre e hijo: Miqueas tiene 5 años de oficio y su papá, 20. Resolvemos el trabajo completo "
            "y dejamos la casa limpia.",
            "Si estás en Belén de Escobar, Matheu, Maquinista Savio o Loma Verde, también llegamos. "
            "Para Garín y Maschwitz, decinos en el mensaje la localidad y, si es un barrio cerrado, su nombre.",
        ]),
    ],
    "faqs": [
        ("¿Cobran el viaje a Garín o Maschwitz?",
         "Están dentro de nuestra zona habitual. Cualquier detalle queda aclarado en el presupuesto, "
         "que es sin cargo."),
        ("¿Pueden entrar a mi barrio?",
         "Sí. Tenemos el seguro que piden en la guardia; avisanos qué datos solicita tu barrio."),
    ],
}

