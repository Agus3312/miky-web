# Investigación SEO local — Web multiservicios hogar (Loma Verde · Escobar · Zona Norte GBA)

- **Fecha de relevamiento:** 9 de diciembre de 2026
- **Mercado:** Argentina (google.com.ar, `gl=ar`, `hl=es`)
- **Objetivo de la web:** conseguir mensajes de WhatsApp y llamadas de clientes nuevos desde Google (orgánico + Maps).
- **Oficios:** electricidad, plomería, pintura, albañilería. Base: Loma Verde (partido de Escobar).

**Leyenda:** **[MEDIDO]** = dato obtenido hoy con una herramienta · **[ESTIMACIÓN]** = criterio propio a partir de lo medido · **sin dato** = no se pudo medir. No se inventó ningún número.

---

## 0. Fuentes: qué funcionó y qué no

| Fuente | Para qué | Resultado |
|---|---|---|
| Semrush (base "ar") | Volumen, KD, CPC, SERP, preguntas | ❌ La cuenta no tiene unidades de API. Todos los reportes (phrase_these, phrase_kdi, phrase_organic, phrase_questions, phrase_related…) figuran como no disponibles. |
| Manifold / DataForSEO | Volumen (labs y Keyword Planner) + SERP | ⚠️ Solo 2 SERPs ("pintor escobar" y "albañil escobar"). Las 2 consultas de volumen (134 keywords) y 2 SERPs ("electricista escobar", "plomero escobar") quedaron en timeout porque **el servidor le hizo una pregunta al usuario que nadie respondió**. Después el saldo quedó en **0 créditos**. |
| Supermetrics, Keyword Planner de Google Ads | Volumen | ❌ No hay ninguna cuenta de Google Ads (AW) conectada en el equipo. Para conectarla: https://gcp1-api-default.supermetrics.com/v2/datasource/login/renew/pmcgt7712fejn8d8c0g45y1y |
| Google Autocomplete y chequeo HTTP de directorios (curl) | Señal de demanda / verificación | ❌ El proxy del entorno bloquea esos dominios (403). |
| Nimble Extract (Google renderizado desde Argentina) | SERP completa: pack local, orgánicos, PAA, anuncios | ✅ 7 SERPs comerciales y 4 SERPs de precios. 1 bloqueada por captcha ("pintor de casas escobar"). |
| Google Places (búsqueda de lugares) | Top de Maps por oficio en Escobar y Pilar | ✅ Rating y cantidad de reseñas. No informa si tienen web; eso se completó con el botón "Sitio web" que aparece en los packs locales de las SERPs. |
| WebSearch | Verificar directorios | ✅ Parcial |

> **Conclusión clave:** no hay **volumen, KD ni CPC medidos** para ninguna keyword. En todas las columnas de volumen y KD va **"sin dato"**. La sección 7 explica cómo conseguirlos en unos 5 minutos.

---

## 1. Keywords

### 1.1 Volumen / KD / CPC
**Todas: sin dato** (ver §0). La lista completa (134 términos: semillas + oficio × localidad) está en el **Anexo A**, lista para pegar en el Planificador de palabras clave de Google Ads.

### 1.2 Señales de demanda medidas hoy (reemplazo parcial del volumen)

| Keyword | Pack local en Google [MEDIDO] | Anuncios pagos vistos [MEDIDO] | AI Overview / PAA [MEDIDO] | Fuerza del top 10 orgánico [ESTIMACIÓN] |
|---|---|---|---|---|
| electricista escobar | Sí (3 negocios) + 1 anuncio dentro del pack | Sí: yeiteservicios.com, tfinstalaciones.com.ar, "Electricistas MTK" (CABA, en el pack) | PAA sí | Débil a media |
| plomero escobar | Sí (3) | Sí: buscaoficios.com.ar | — | **Muy débil** |
| pintor escobar | No detectado | sin dato | AI Overview + PAA (sobre Pablo Escobar) | Consulta ambigua o irrelevante |
| albañil escobar | No detectado | sin dato | AI Overview | **Muy débil** |
| plomero pilar | Sí (3) + 1 anuncio en el pack | Sí: solvy.com.ar, fjrservices.com.ar | — | Débil (pack fuerte) |
| electricista pilar | Sí (3) | Sí: solvy.com.ar | PAA sí | **Muy débil** (pack fuerte) |
| plomero tigre | Sí (3) | Sí: solvy.com.ar, buscaoficios.com.ar | — | Débil |
| electricista nordelta | No | Sí: yeiteservicios.com, electricistacaba.com.ar | AI Overview "no disponible" | **Extremadamente débil** |

**Lectura:** en 6 de las 8 consultas hay anunciantes pagando por aparecer. Eso confirma demanda comercial real en estas búsquedas locales; el CPC exacto es sin dato.

### 1.3 Top 20 keywords priorizadas — volumen y KD: sin dato · prioridad: [ESTIMACIÓN]

| # | Keyword | Volumen | KD | Intención | Señal medida que justifica la prioridad |
|---|---|---|---|---|---|
| 1 | electricista escobar | sin dato | sin dato | Transaccional local | Pack + 3 anunciantes |
| 2 | plomero escobar | sin dato | sin dato | Transaccional local | Pack + anuncio; ningún sitio de plomero en el top 10 |
| 3 | albañil escobar | sin dato | sin dato | Transaccional (y búsqueda de empleo) | Top 10 = Facebook + directorios nuevos |
| 4 | pintor de casas escobar | sin dato | sin dato | Transaccional local | Reemplaza a "pintor escobar", que es ambigua (SERP bloqueada por captcha) |
| 5 | electricista pilar | sin dato | sin dato | Transaccional local | Orgánico irrelevante (Rosario, cursos) |
| 6 | plomero pilar | sin dato | sin dato | Transaccional local | 2 anunciantes; orgánico de directorios |
| 7 | plomero tigre | sin dato | sin dato | Transaccional local | 2 anunciantes; orgánico débil |
| 8 | electricista nordelta | sin dato | sin dato | Transaccional local | 2 anunciantes; orgánico irrelevante; pedido real en el grupo de Facebook Nordelta Clasificados |
| 9 | electricista matriculado escobar | sin dato | sin dato | Transaccional | El #1 de "electricista escobar" (pestaña Web) es un listado de ML con ese título |
| 10 | electricista a domicilio escobar | sin dato | sin dato | Transaccional | — |
| 11 | destapaciones escobar | sin dato | sin dato | Urgente | Destapaciones JDS lidera Maps en plomería en Escobar (30 reseñas) |
| 12 | electricista zona norte | sin dato | sin dato | Transaccional | Un competidor tiene el dominio electricistazonanorte.com.ar |
| 13 | plomero zona norte | sin dato | sin dato | Transaccional | Un ficha de Maps con 69 reseñas usa "Plomero zona norte" en el nombre |
| 14 | electricista garin | sin dato | sin dato | Transaccional local | — |
| 15 | electricista ingeniero maschwitz | sin dato | sin dato | Transaccional local | decidite.com rankea con "Servicios eléctricos – Ingeniero Maschwitz" |
| 16 | pilar de luz (mano de obra) | sin dato | sin dato | Transaccional / informativa | PAA: "¿Cuánto se cobra de mano de obra para hacer un pilar de luz?" |
| 17 | impermeabilización de techos escobar | sin dato | sin dato | Transaccional | Setra (Maschwitz) recibe reseñas por esto |
| 18 | cuánto cobra un electricista | sin dato | sin dato | Informativa (precio) | PAA + AI Overview (cita a AAIERIC) |
| 19 | cuánto cobra un plomero | sin dato | sin dato | Informativa (precio) | PAA + anuncios de medios (La Gaceta, El Destape, TN, Cronista) |
| 20 | cuánto cobra un pintor por m2 | sin dato | sin dato | Informativa (precio) | PAA + AI Overview |

---

## 2. SERPs: top 10 orgánico y pack local

Desktop. Tipos: **[DIR]** directorio o guía · **[MKT]** marketplace o agregador · **[SOC]** red social · **[OFI]** sitio propio de un profesional del oficio · **[IRR]** irrelevante para contratar · **[ADS]** anuncio pago.

### 2.1 "electricista escobar"
**Captura A: Nimble, pestaña "Web" (sin pack local)**

| # | Dominio | Título | Tipo |
|---|---|---|---|
| 1 | listado.mercadolibre.com.ar | Electricista Matriculado Escobar | [MKT] |
| 2 | escobar360.escobar.gob.ar | Taller de Electricidad Inicial Domiciliaria – Escobar 360° | [IRR] curso municipal |
| 3 | paginasamarillas.com.ar | Electricista en Escobar Buenos Aires: 5 resultados | [DIR] |
| 4 | electricistazonanorte.com.ar | ▷ Electricista en Escobar 【1125638945】 Matriculado ☑️ | [OFI] página por zona, teléfono en el title |
| 5 | marquezingenieria.com | Electricista matriculado en Escobar – Márquez Ingeniería | [OFI] empresa |
| 6 | electricistamatriculadoescobar.com.ar | Electricista Escobar: matriculado, presupuesto sin cargo | [OFI] dominio de coincidencia exacta |
| 7 | facebook.com (post, 24 nov 2026) | ¿Necesitás un electricista en Escobar para instalaciones y…? | [SOC] |
| 8 | esbaescobar.com.ar | Curso de Electricidad Domiciliaria en Escobar | [IRR] |
| 9 | instaladores.moby.com.ar | Electricistas en Escobar · MOBY Recomendados | [DIR] |
| 10 | escobar401.blogspot.com | Centro de Formación Profesional 401 – Electricidad | [IRR] |

**Captura B: Nimble, pestaña "Todo", ubicación Belén de Escobar**
- **Pack local: SÍ** → 1) *Servicio de Electricidad – Electro Capital* (**Córdoba**, sin opiniones, con sitio web) · 2) *J.R. Ponce Electricista-Instalador matriculado* (sin botón web) · 3) *Gabriel Weber Electricista Matriculado* (con sitio web) · anuncio en el pack: *Electricistas MTK* (CABA).
- **Orgánicos:** instagram.com (@malbraccs_electricidad) · [bloque PAA] · decidite.com ("Servicios Eléctricos – Ingeniero Maschwitz") · facebook.com (Instalaciones Ezequiel) · conextube.com.ar (distribuidor) · argentino.com.ar (Ch.C Electricidad en Escobar) · argentino.com.ar (electricista de Córdoba, [IRR]) · cylex.com.ar (Cc Electricidad, Escobar) · instagram.com (Electro Cesar Escobar) · poraca.com.ar (Electricidad y Plomería Niko).
- **Anuncios:** yeiteservicios.com ("Electricista escobar – Pequeñas instalaciones"), tfinstalaciones.com.ar.
- **PAA:** ¿Cuáles son las principales compañías de luz en Argentina? · ¿Cuánto cobra un electricista hoy en día? · ¿Cuánto tiempo dura el curso de electricista matriculado? · ¿Qué carrera puedo estudiar si me gusta la electricidad?
- **Evaluación [ESTIMACIÓN]:** débil a media. Hay 2 o 3 sitios del oficio con páginas por zona; son la competencia real. El resto son directorios, redes, cursos y resultados irrelevantes. El pack local es débil: el #1 es un negocio de Córdoba sin reseñas. Los resultados cambian bastante entre capturas.

### 2.2 "plomero escobar" (Nimble, pestaña "Todo", ubicación Belén de Escobar)
- **Pack local: SÍ** → *Plomero Gasista Gustavo / Plomeria-Gas* (Ing. Maschwitz, con sitio web; 2,6★ con 5 reseñas en Places) · *Destapaciones JDS* (Belén de Escobar, sin botón web; 5,0★ con 30) · *Buiatti Carlos – Gasista y Plomero Matriculado* (sin botón web; 4,0★ con 2).

| # | Dominio | Título | Tipo |
|---|---|---|---|
| 1 | servicetermotanquesrheem.com | Service Termotanques Rheem en Escobar | [IRR] service de marca |
| 2 | instagram.com | Plomería y Gas (@plomeria_fs) | [SOC] |
| 3 | argentino.com.ar | Gasista Matriculado & Electricista en Escobar | [DIR] |
| 4 | poraca.com.ar | Gasista Matriculado – Plomería – Refacciones – Sebastián Arce | [DIR] |
| — | buscaoficios.com.ar | Plomero a Domicilio Hoy – Sin Intermediarios | [ADS] |
| 5 | service-escobar.com.ar | SERVICE CALDERAS en ESCOBAR | [IRR] |
| 6 | poraca.com.ar | Gasista Matriculado Service Oficial en Escobar | [DIR] |
| 7 | servicelongvie.com.ar | SERVICE LONGVIE ESCOBAR | [IRR] |
| 8 | escobar.infoisinfo-ar.com | Fontaneros en Escobar – Infoisinfo | [DIR] |
| 9 | poraca.com.ar | Gasista Matriculado de urgencia 24 hs en Escobar | [DIR] |

- **Evaluación [ESTIMACIÓN]:** **muy débil.** No hay ningún sitio propio de un plomero de Escobar en el top 10; dominan los directorios (PorAcá ×3) y los services de marcas.

### 2.3 "pintor escobar" (Manifold/DataForSEO, Argentina, desktop)
- **Pack local: NO detectado.** Features: ai_overview, images, people_also_ask.
- **Orgánicos:** ru.pinterest.com (arte de Pablo Escobar) · printler.com · facebook.com (Escobar Painting) · hercules.uevora.pt (José de Escovar) · facebook.com (Obras de Roberto Monterrosa) · bellasartes.gob.ar · (graffiti de Pablo Escobar) · galeriavalanti.com ×2 (S. Escobar) · samuelescobarart.com. Todos **[IRR]**.
- **PAA:** ¿Pintó Botero a Pablo Escobar? · ¿Cómo se veía Pablo Escobar? · ¿Qué pinturas tenía Pablo Escobar? · ¿Qué obras buenas hizo Pablo Escobar?
- **Evaluación:** consulta **ambigua**: Google la interpreta como "artista de apellido Escobar". **No usar "pintor escobar" como keyword exacta.** Usar "pintor de casas en Escobar" o "pintor en Belén de Escobar". La SERP de "pintor de casas escobar" quedó bloqueada por captcha: sin dato.

### 2.4 "albañil escobar" (Manifold/DataForSEO, Argentina, desktop)
- **Pack local: NO detectado** (feature: ai_overview).

| # | Dominio | Título | Tipo |
|---|---|---|---|
| 1 | (grupo de Facebook) | construcción y albañiles zona Escobar y alrededores (alguien que busca trabajo) | [SOC] empleo |
| 2 | (grupo de Facebook) | Estoy buscando Albañil Oficial para zona Cardales / Escobar | [SOC] empleo |
| 3 | vecigo.app | Albañiles en Belén de Escobar — presupuestos y contacto | [MKT] |
| 4 | ellaburante.com | Albanil en Escobar 2026 – Albañiles Verificados | [MKT] |
| 5 | ellaburante.com | Ramón – Albañil en Escobar | [MKT] |
| 6 | homesolution.net | Const. Escobar – Argentina (2020) | [MKT] |
| 7 | (grupo de Facebook) | Oficial albañil busca trabajo en Escobar con referencias | [SOC] empleo |
| 8 | ar.computrabajo.com | Trabajo de albañil en Escobar | [IRR] empleo |
| 9 | (grupo de Facebook) | construcción y albañiles zona Escobar y alrededores | [SOC] |
| 10 | facebook.com/groups | Buenas, busco albañil para hacer los bordes de la pileta… | [SOC] demanda real |

- **Evaluación [ESTIMACIÓN]:** **muy débil.** Mezcla búsqueda de empleo con directorios nuevos y no hay ningún sitio propio de albañil. Oportunidad alta (volumen sin dato).

### 2.5 "plomero pilar" (Nimble, ubicación Pilar)
- **Pack local: SÍ ("Sitios")** → *José Lugo Gasista Matriculado y Plomería* (4,8★ · 86; sin botón web) · *Plomero gasista* (La Lonja, 5,0★ · 9; sin botón web) · *Plomero zona norte Alejandro Araya* (La Lonja, 4,9★ · 69; sin botón web; **mismo teléfono que la ficha anterior**) · anuncio en el pack: *Plomero Gasista Electricista P.E.G*.
- **Orgánicos:** instagram.com (LEITO) · paginasamarillas.com.ar ×2 (fichas en Pilar) · argentino.com.ar (Plomero Reparaciones Económicas, Pilar) · [ADS solvy.com.ar, fjrservices.com.ar] · facebook.com (gasista y plomero, urgencias 24 hs CABA y GBA) · argentino.com.ar ("Gasistas en Pilar (23)") · instagram.com (Reel de Plomero Zona Norte) · poraca.com.ar (Gasista Matriculado en Pilar) · bebee.com (Plomería en Pilar).
- **Evaluación:** orgánico **débil** (directorios y redes). Pack local **fuerte** (69 a 86 reseñas).

### 2.6 "electricista pilar" (Nimble, ubicación Pilar)
- **Pack local: SÍ** → *Electricista casa e industria* (5,0★ · 58; sin botón web) · *ELECTROIME | Electricista y Gasista Matriculado Pilar* (5,0★ · 15; con sitio web) · *ELECTRICISTA FRAN* (5,0★ · 2; sin botón web).
- **Orgánicos:** portalempleo.gob.ar (curso) · [PAA] · facebook.com ("Soluciones Eléctricas | Pilar": *electricista instalador matriculado, habilitación de pilares*) · facebook.com (grupo) · [ADS solvy.com.ar] · service-pilar.com.ar (service GE) · **tuelectricistarosario.com.ar (¡Rosario!)** · timbrit.com.ar · argentino.com.ar (Técnico Electricista Matriculado Leiva en Pilar) · mercadolibre.com.ar (página de registro) · instagram.com.
- **PAA:** **¿Cuánto se cobra de mano de obra para hacer un pilar de luz?** · ¿Cuánto tiempo dura el curso de electricista matriculado? · ¿Qué carrera puedo estudiar si me gusta la electricidad? · ¿Cuánto cobra un electricista hoy en día?
- **"También se buscó":** todo sobre Rosario (electricista Rosario, matriculado Rosario, Rosario urgencias…).
- **Evaluación:** orgánico **muy débil**. Google mezcla la localidad Pilar con el *pilar de luz* (servicio eléctrico). Eso abre una oportunidad de contenido.

### 2.7 "plomero tigre" (Nimble; la IP de la herramienta se ubicó en Recreo, Santa Fe, pero el pack igual mostró Tigre)
- **Pack local: SÍ** → *gasista matriculado tigre Claudio Astorga* · *Gasista Matriculado Lucas Carletta* · *Destapaciones*. **Los 3 tienen sitio web.**
- **Orgánicos:** facebook.com (share) · tigre.infoisinfo-ar.com (Impermeabilizaciones en Tigre) · servicerheem.com.ar (zona Tigre) · grupo de Facebook "Compra y venta Zona Norte, Tigre, Escobar, Pacheco, Nordelta" · [ADS solvy.com.ar, buscaoficios.com.ar] · infobel.com (Fontanería… Tigre) · reparacioncalefones.com.ar · miguiaargentina.com.ar · redargentina.com.ar (El Talar) · instagram.com.
- **Evaluación:** orgánico **débil**; pack local con sitios web.

### 2.8 "electricista nordelta" (Nimble)
- **Pack local: NO.**
- **Orgánicos:** infobel.com (un estudio de decoración, [IRR]) · instagram.com (Tecnoeléctrica) · facebook.com (Marzoli Instalaciones Eléctricas) · argentino.com.ar (**Pampa del Infierno, Chaco**, [IRR]) · grupo de Facebook *Nordelta Clasificados* ("Buenas tardes, ¿algún electricista vivo por zona delta?", hace 1 semana) · grupo de Facebook "electricistas idóneos" · facebook.com (duplicado) · redargentina.com.ar (Wilde, [IRR]) · lanusguiacomercial.com.ar ([IRR]).
- **Anuncios:** yeiteservicios.com, electricistacaba.com.ar.
- **Evaluación:** **extremadamente débil.** Google no encuentra contenido relevante. Una página específica bien hecha podría rankear rápido (volumen: sin dato).

### 2.9 Quién compite (resumen)
- **Directorios:** Páginas Amarillas, Argentino.com.ar (aparece en 5 de 8 SERPs), PorAcá, Infoisinfo, Cylex, MOBY, Infobel, RedArgentina, Mi Guía Argentina, Decidite.
- **Marketplaces y agregadores nuevos:** El Laburante, Vecigo, Home Solution, Timbrit, BeBee. Pagan anuncios: Solvy y BuscaOficios.
- **Redes:** grupos y páginas de Facebook, Instagram.
- **Mercado Libre:** un listado rankea #1 en la pestaña Web de "electricista escobar".
- **Sitios de oficio vistos:** electricistazonanorte.com.ar, electricistamatriculadoescobar.com.ar, marquezingenieria.com (solo electricidad en Escobar). En anuncios: yeiteservicios.com (electricidad, plomería y herrería en Escobar), tfinstalaciones.com.ar.
- **No aparecen en ninguna SERP revisada:** Habitissimo, Zolvers, IguanaFix.

---

## 3. Google Maps (Google Places, 9 dic 2026) [MEDIDO]

"Botón web" sale del pack local de la SERP; donde el negocio no apareció en un pack, va "sin dato". El orden es el que devolvió Places y puede no coincidir exactamente con lo que ve un usuario en su celular.

### 3.1 Escobar
**Electricista**
| Negocio | Localidad | ★ | Reseñas | Botón web | Nota |
|---|---|---|---|---|---|
| J.R. Ponce Electricista-Instalador matriculado | Belén de Escobar | 5,0 | 10 | No | L-V 9 a 18 |
| J.E. Segovia Electricidad | Belén de Escobar | 5,0 | 15 | sin dato | 24 hs |
| Gabriel Weber Electricista Matriculado | Belén de Escobar | 4,5 | 6 | Sí | 24 hs |
| Electricity Escobar S.R.L. | Belén de Escobar | 4,6 | 369 | sin dato | Casa de materiales, no compite |
| Electricista Domiciliario solo WhatsApp | Belén de Escobar | — | 0 | sin dato | Se posiciona como "solo WhatsApp" |

**Plomero**
| Negocio | Localidad | ★ | Reseñas | Botón web | Nota |
|---|---|---|---|---|---|
| Destapaciones JDS | Belén de Escobar | 5,0 | 30 | No | También hace plomería |
| Buiatti Carlos – Gasista y Plomero Matriculado | Belén de Escobar | 4,0 | 2 | No | |
| servicio de plomeria Escobar | Belén de Escobar | 1,0 | 1 | sin dato | |
| Plomero Gasista Gustavo / Plomeria-Gas | Ing. Maschwitz | 2,6 | 5 | Sí | Reseñas negativas |
| S y G Servicios – Sergio Buiatti – Gasista Matriculado | Belén de Escobar | — | 0 | sin dato | |

**Pintor**
| Negocio | Localidad | ★ | Reseñas | Botón web | Nota |
|---|---|---|---|---|---|
| Pintores Escobar | Belén de Escobar | 5,0 | 2 | sin dato | |
| Reformas y Pintura – Setra | Ing. Maschwitz | 5,0 | 4 | sin dato | Pintura, humedad, impermeabilización |
| Pinturerías Tomás Escobar Central House | Belén de Escobar | 4,6 | 339 | sin dato | Pinturería, no compite |
| Ultracolor Pinturerías Escobar | Belén de Escobar | 5,0 | 17 | sin dato | Pinturería, no compite |

**Albañil**
| Negocio | Localidad | ★ | Reseñas | Botón web | Nota |
|---|---|---|---|---|---|
| SARDIS construcción gral. | Belén de Escobar | 4,0 | 2 | sin dato | |
| ATR Albañilería | Belén de Escobar | 5,0 | 2 | sin dato | |
| Construcciones Omar Arispe | Belén de Escobar | — | 0 | sin dato | |
| Escobar Vial Constructora | Belén de Escobar | 5,0 | 9 | sin dato | Obra grande (galpones) |
| AMILCAR / EBENEZER | Garín | 4,8 | 22 | sin dato | Contratista general |
| Albañilería en general | CABA | 4,9 | 116 | sin dato | Aparece por el nombre aunque está lejos |

### 3.2 Pilar
**Electricista:** Electricista casa e industria 5,0★ · **58** (sin web) · ELECTROIME 5,0★ · 15 (con web) · ELECTRICISTA FRAN 5,0★ · 2 (sin web) · Electricidad Toloza 4,8★ · 32 (repara electrodomésticos) · MyS Electricista Pilar (Manuel Alberti) 5,0★ · 1.
**Plomero:** José Lugo 4,8★ · **86** · Plomero gasista (La Lonja) 5,0★ · 9 · Plomero zona norte Alejandro Araya 4,9★ · **69** · Rodríguez Instalaciones (Derqui) 4,7★ · 23 · Destapaciones S & I 4,7★ · 31.
**Pintor:** Remodelaciones y Pintura de Casas Pablo Torres 5,0★ · 3 (el único relevante).
**Albañil:** Construcción David Pilar 5,0★ · 1 · Zona Norte Construcciones · 0 · Restauraciones del hogar (OM, Gral. Rodríguez) 5,0★ · 1.

### 3.3 Reseñas necesarias para competir [ESTIMACIÓN basada en los números medidos]
| Zona / oficio | Máximo medido entre profesionales | Objetivo sugerido |
|---|---|---|
| Escobar – electricista | 15 | 20 a 25 reseñas reales |
| Escobar – plomero | 30 | 30 o más |
| Escobar – pintor | 4 | 10 alcanzan para liderar |
| Escobar/Garín – albañil | 9 (Escobar) / 22 (Garín) | 15 a 25 |
| Pilar – electricista | 58 | 60 o más (difícil a corto plazo) |
| Pilar – plomero | 86 | 80 o más (difícil a corto plazo) |
| Pilar – pintor / albañil | 3 / 1 | 10 alcanzan |

El ranking en Maps también depende mucho de la cercanía a quien busca. Una ficha con domicilio en Loma Verde va a tener más fuerza en Escobar, Loma Verde y alrededores que en Pilar o Tigre.

---

## 4. Preguntas reales para el FAQ [MEDIDO: tomadas de PAA y de publicaciones que aparecen en las SERPs]

| # | Pregunta | Fuente |
|---|---|---|
| 1 | ¿Cuánto cobra un electricista hoy en día? | PAA (electricista escobar, electricista pilar, cuánto cobra un electricista) |
| 2 | ¿Cuánto cobran por hacer una instalación eléctrica de una casa? | PAA |
| 3 | ¿Cuánto se cobra de mano de obra para hacer un pilar de luz? | PAA (electricista pilar) |
| 4 | ¿Cuánto cobra un electricista matriculado para dar de alta la luz del medidor? | Post de Facebook en la SERP |
| 5 | ¿Cuáles son los precios de los electricistas para 2026? | PAA |
| 6 | ¿Cuánto cobra un plomero por hora en Argentina? | PAA |
| 7 | ¿Cuánto cobra en promedio un plomero? | PAA |
| 8 | ¿Cuánto cobra un plomero por colocar una bomba de agua? | PAA |
| 9 | ¿El plomero tiene que cobrar la visita aunque no haga el trabajo? | Título de un video en la SERP |
| 10 | ¿Cuánto sale un plomero a domicilio? | Post de Facebook en la SERP |
| 11 | ¿Cuánto cuesta pintar 1 m² de pared? | PAA |
| 12 | ¿Cuánto se cobra el m² de pintura, solo mano de obra? | PAA |
| 13 | ¿Cuánto cobran el m² de pintura para exterior? | Post en el grupo "Pintores Argentinos" |
| 14 | ¿Cuánto cobra un albañil por día? | Consulta con AI Overview (escala UOCRA) |
| 15 | ¿Se cobra por día o por m²? | Derivada del AI Overview ("muchos albañiles cotizan por día acordado o por m²") |

**Precios de referencia que muestra Google hoy (externos, sin verificar; solo como contexto, conviene publicar precios propios):**
- Electricista: visita $25.500 a $58.700; hora $45.000 a $58.700 (AI Overview que cita a AAIERIC, "Costos sugeridos de mano de obra – noviembre 2026": visita AR$ 58.705).
- Pintura: interior simple $4.500 a $9.000/m²; con enduido $9.000 a $17.000/m²; exterior $5.800 a $18.400/m² (AI Overview con fuentes Clickie, Muovi y Home Solution).
- Albañil: jornal UOCRA zona A de $43.192 (ayudante) a $59.360 (oficial especializado); mercado particular $47.000 a $78.000 por día (AI Overview que cita a Clarín).
- Plomero: visita de diagnóstico $10.000 a $40.000 y destape simple $8.000 a $25.000 (poraca.com.ar); otra referencia, visita $19.000 a $84.000 (post de Facebook).

Preguntas descartadas por no servir a clientes: "¿Es rentable ser electricista?", "¿Cuánto dura el curso de electricista matriculado?", "¿Qué carrera puedo estudiar…?", "¿Cuánto cobra un pintor por m² en Estados Unidos?".

---

## 5. Directorios y citaciones gratuitas o probables (Argentina)

"Evidencia" = aparece hoy indexado en Google con contenido reciente, o lo confirma un resultado de WebSearch. "Costo" = si publicar como profesional es gratis; en la mayoría **no se verificó**.

| Prioridad | Sitio | Evidencia de actividad [MEDIDO] | Costo |
|---|---|---|---|
| Crítica | Google Business Profile | Base del pack local | Gratis |
| Alta | Facebook (página + grupos: "construcción y albañiles zona Escobar y alrededores", "Compra y venta Zona Norte, Tigre, Escobar, Pacheco, Nordelta", "Nordelta Clasificados") | Rankean en 5 de 8 SERPs | Gratis |
| Alta | Instagram (perfil profesional) | Rankea en 6 de 8 SERPs | Gratis |
| Alta | Argentino.com.ar | 5 de 8 SERPs; fichas fechadas en 2026 | sin verificar |
| Alta | PorAcá (poraca.com.ar) | plomero escobar ×3, electricista escobar, plomero pilar | sin verificar |
| Alta | Páginas Amarillas (paginasamarillas.com.ar) | electricista escobar, plomero pilar ×2 | sin verificar |
| Alta (albañilería) | El Laburante (ellaburante.com) | #4 y #5 en albañil escobar | sin verificar |
| Alta (albañilería) | Vecigo (vecigo.app) | #3 en albañil escobar | sin verificar |
| Media | Infoisinfo (escobar.infoisinfo-ar.com / tigre.) | plomero escobar, plomero tigre | sin verificar |
| Media | Cylex Argentina (cylex.com.ar) | electricista escobar (ficha en Escobar) | sin verificar |
| Media | MOBY Instaladores (instaladores.moby.com.ar) | electricista escobar | sin verificar |
| Media | Home Solution (homesolution.net) | albañil escobar; citado como fuente de precios | sin verificar |
| Media | Mercado Libre, clasificados de servicios | #1 en la pestaña Web de electricista escobar | sin verificar (posible costo) |
| Media | BuscaOficios (buscaoficios.com.ar) | Anuncia en Google: "Búsqueda 100% gratuita", "sin comisiones" (gratis para el cliente) | sin verificar para el profesional |
| Media | Solvy (solvy.com.ar) | Anuncia en 3 SERPs: "sin intermediarios ni comisiones" | sin verificar |
| Media | Servidos.ar | Activo (clasificados de servicios por zona, p. ej. /servicios/tigre) según WebSearch | sin verificar |
| Media | Bing Places / Apple Business Connect | No se pudieron verificar hoy (proxy bloqueado); son servicios conocidos | Gratis (conocido, no verificado hoy) |
| Baja | Timbrit (timbrit.com.ar), BeBee, Infobel, RedArgentina, Mi Guía Argentina, Decidite, Quienxmi (qxm.com.ar) | Aparecen en alguna SERP | sin verificar |

**No recomendados o no verificados:**
- **Habitissimo Argentina:** la búsqueda solo devuelve [habitissimo.es](https://habitissimo.es/) y [habitissimo.com.mx](https://www.habitissimo.com.mx/acercade); no apareció habitissimo.com.ar en ninguna SERP → no se pudo verificar que esté activo.
- **IguanaFix:** dejó a los clientes particulares y se enfocó en corporativos ([iProUP](https://www.iproup.com/innovacion/4602-matias-recchia-mercado-libre-emprendimiento-No-mas-plomero-a-domicilio-IguanaFix-se-focaliza-en-clientes-corporativos), [Cronista](https://www.cronista.com/apertura/empresas/cambio-de-foco-iguanafix-deja-a-clientes-individuales-y-va-por-los-corporativos)).
- **Zolvers:** está orientado a empleadas domésticas ([Cronista](https://www.cronista.com/infotechnology/entreprenerds/una-web-argentina-ayuda-a-contratar-empleadas-domesticas-de-confianza)) → no aplica (inferencia).
- **Hotfrog / Guía Local:** no se encontró evidencia hoy → sin verificar.

Regla NAP: nombre, teléfono/WhatsApp y zona idénticos en todos los perfiles y en la web.

---

## 6. Estructura recomendada [ESTIMACIÓN: basada en las SERPs y Maps medidas, sin volúmenes]

### 6.1 Por qué esta estructura
- Sin volúmenes, crear decenas de páginas oficio × localidad (6 × 13 = 78) es arriesgado: Google puede tratarlas como *doorway pages* si tienen poco contenido propio.
- Las SERPs medidas sí justifican **4 páginas de oficio enfocadas en Escobar** y **páginas por zona** donde el orgánico está vacío o es irrelevante: Pilar, Tigre/Nordelta y Garín/Maschwitz por cercanía.
- Las páginas oficio × zona se agregan en una fase 2, cuando Search Console muestre impresiones.

### 6.2 Páginas, fase 1 (10 URLs)
| URL | Keyword principal | Secundarias |
|---|---|---|
| `/` | arreglos del hogar Escobar / multiservicios hogar Escobar | mantenimiento del hogar, electricista plomero pintor albañil zona norte, Loma Verde, Belén de Escobar |
| `/electricista-escobar/` | electricista en Escobar | electricista a domicilio, electricista urgente, (matriculado, **solo si lo es**), cambio de tablero eléctrico, instalación eléctrica, pilar de luz, Garín, Maschwitz, Loma Verde |
| `/plomero-escobar/` | plomero en Escobar | plomería, plomero urgente, pérdida de agua, cambio de cañerías, termotanque, bomba de agua, destapaciones (solo si tiene equipo) |
| `/pintor-de-casas-escobar/` | pintor de casas en Escobar | pintura de interiores, pintura de frentes, impermeabilización de techos, pintor Belén de Escobar (**evitar "pintor escobar" a secas**) |
| `/albanil-escobar/` | albañil en Escobar | albañilería, refacciones, remodelación de baño, durlock / construcción en seco, colocación de cerámicos, humedad |
| `/zonas/garin-maschwitz/` | electricista / plomero Garín, Ingeniero Maschwitz | pintor y albañil Garín / Maschwitz |
| `/zonas/pilar/` | electricista Pilar, plomero Pilar | Del Viso, pintor y albañil Pilar, pilar de luz |
| `/zonas/tigre-nordelta/` | electricista Nordelta, plomero Tigre | Benavídez, pintor y albañil Tigre |
| `/zonas/campana-zarate/` | electricista / plomero Campana, Zárate | sin SERP medida → página única, prioridad baja |
| `/trabajos/` (opcional) | fotos de trabajos reales por zona | sirve como prueba social y da contenido único a las páginas de zona |

El FAQ va **dentro de cada página de oficio** (con schema FAQPage), no en una página aparte.

**Fase 2 (cuando haya datos de Search Console):** electricista-pilar, plomero-pilar, electricista-nordelta, plomero-tigre, pilar-de-luz, impermeabilizacion-de-techos, remodelacion-de-bano, durlock.

**Gasista:** **no crear la página salvo que tenga matrícula de gas.** Es una actividad regulada y muchos competidores en las SERPs de plomería son gasistas matriculados.

### 6.3 Title tag y H1 sugeridos
| Página | Title (≤60 caracteres) | H1 |
|---|---|---|
| Home | Electricista, Plomero, Pintor y Albañil en Escobar \| [Nombre] | Arreglos del hogar en Escobar y Zona Norte |
| Electricista | Electricista en Escobar a Domicilio \| Presupuesto WhatsApp | Electricista a domicilio en Escobar, Garín y Maschwitz |
| Plomero | Plomero en Escobar \| Pérdidas, Cañerías y Urgencias | Plomero en Escobar: pérdidas de agua, cañerías y destapaciones |
| Pintor | Pintor de Casas en Escobar \| Interiores, Frentes y Techos | Pintor de casas en Escobar: interiores, frentes e impermeabilización |
| Albañil | Albañil en Escobar \| Refacciones, Baños y Durlock | Albañil en Escobar: refacciones, baños y construcción en seco |
| Zona (ej. Pilar) | Electricista, Plomero y Pintor en Pilar \| [Nombre] | Arreglos del hogar en Pilar y Del Viso |

"Matriculado" aparece en casi todos los títulos que compiten (ML, electricistazonanorte, electricistamatriculadoescobar, Weber, Ponce, ELECTROIME). Es una señal de confianza estándar, pero **solo hay que usarla si es verdad**.

### 6.4 Las 5 oportunidades más grandes [ESTIMACIÓN]
1. **"plomero escobar" y "albañil escobar" no tienen ningún sitio de profesional en el top 10** (solo directorios, Facebook y empleo). Una página de oficio rápida y bien optimizada puede entrar en la primera página relativamente rápido.
2. **El pack de Maps en Escobar es débil:** los líderes tienen 6 a 30 reseñas y el #1 de "electricista escobar" es un negocio de Córdoba sin reseñas. Pintura y albañilería casi no tienen competencia en Maps (2 a 9 reseñas). Un Perfil de Empresa con 20 a 30 reseñas reales puede pelear el top 3.
3. **Nordelta, Pilar y Tigre tienen orgánico irrelevante** (resultados de Chaco, Rosario, Wilde, Lanús) y hay pedidos reales en grupos de Facebook. Las páginas de zona pueden ganar ahí aunque el pack de Pilar sea fuerte.
4. **"pintor escobar" es ambigua** (Pablo Escobar). Apuntar a "pintor de casas en Escobar" evita competir con resultados de arte.
5. **Intención de precio y "pilar de luz":** hay PAA y AI Overview en "cuánto cobra…" y la PAA sobre pilar de luz. Un FAQ con rangos propios filtra mejor los WhatsApp, y una sección sobre pilar de luz capta una necesidad típica de casas nuevas en zona norte.

---

## 7. Cómo completar los datos que faltan (volumen, KD, CPC)
1. **Planificador de palabras clave de Google Ads** (gratis con una cuenta de Ads): pegar el Anexo A con ubicación Argentina o "Provincia de Buenos Aires" e idioma español. Da volumen promedio mensual y rango de puja (CPC).
2. **Supermetrics:** conectar Google Ads con el link de §0 y volver a correr la consulta.
3. **Manifold:** recargar créditos. Con la fuente labs, 134 keywords cuestan unas 15 créditos; con google_ads, 24.
4. **Semrush:** recargar unidades de API (`phrase_these` + `phrase_kdi`, base "ar").
5. Después del lanzamiento, **Google Search Console** muestra impresiones reales por consulta y por página. Es la mejor señal para decidir las páginas de la fase 2.

---

## Anexo A — Lista de keywords preparada (134)

**Semillas (51):** electricista, electricista a domicilio, electricista matriculado, electricista urgente, instalacion electrica, cambio de tablero electrico, plomero, plomeria, plomero urgente, destapaciones, perdida de agua, gasista matriculado, pintor, pintor de casas, pintura de interiores, pintura de frentes, impermeabilizacion de techos, albañil, albañileria, refacciones, remodelacion de baño, durlock, construccion en seco, mantenimiento del hogar, arreglos del hogar, multiservicios hogar, gasista, electricista cerca de mi, plomero cerca de mi, pintor cerca de mi, albañil cerca de mi, gasista cerca de mi, electricista 24 horas, plomero 24 horas, destapaciones cloacales, impermeabilizacion, pintores, electricistas, plomeros, albañiles, cuanto cobra un electricista, cuanto cobra un pintor, cuanto cobra un plomero, cuanto cobra un albañil, mantenimiento de casas, multiservicios, instalacion de aire acondicionado, colocacion de ceramicos, cambio de cañerias, instalacion de termotanque, electricista domiciliario.

**Oficio × localidad (6 × 14 = 84):** {electricista, plomero, pintor, albañil, gasista, destapaciones} × {escobar, belen de escobar, garin, ingeniero maschwitz, maschwitz, loma verde, pilar, del viso, tigre, nordelta, benavidez, campana, zarate, zona norte}.

Sugeridas para agregar: pilar de luz, pilar de luz precio, pintor de casas escobar, pintor en belen de escobar, impermeabilizacion de techos escobar, remodelacion de baño escobar.

## Anexo B — Fuentes
- SERPs de Google (google.com.ar, gl=ar, hl=es) capturadas con Nimble Extract el 9 dic 2026: electricista escobar (×2), plomero escobar, plomero pilar, electricista pilar, plomero tigre, electricista nordelta, cuánto cobra un electricista, cuánto cobra un plomero, cuánto cobra un pintor por metro cuadrado, cuánto cobra un albañil por día. Bloqueada por captcha: pintor de casas escobar.
- SERPs de DataForSEO vía Manifold, 9 dic 2026 18:34 UTC: pintor escobar (request f819c702-e3da-4311-9495-7b1e5e3219a1), albañil escobar (request 76aa1539-975a-4642-a643-ac8be611b3af).
- Google Places: 8 búsquedas (4 oficios × Belén de Escobar / Pilar).
- WebSearch: [habitissimo.es](https://habitissimo.es/), [habitissimo.com.mx](https://www.habitissimo.com.mx/acercade), [iProUP – IguanaFix](https://www.iproup.com/innovacion/4602-matias-recchia-mercado-libre-emprendimiento-No-mas-plomero-a-domicilio-IguanaFix-se-focaliza-en-clientes-corporativos), [Cronista – IguanaFix](https://www.cronista.com/apertura/empresas/cambio-de-foco-iguanafix-deja-a-clientes-individuales-y-va-por-los-corporativos), [Cronista – Zolvers](https://www.cronista.com/infotechnology/entreprenerds/una-web-argentina-ayuda-a-contratar-empleadas-domesticas-de-confianza), [Zolvers (App Store)](https://apps.apple.com/mx/app/zolvers/id1236839749), [Servidos.ar – servicios](https://servidos.ar/clasificados/servicios), [Servidos.ar – Tigre](https://servidos.ar/servicios/tigre).
