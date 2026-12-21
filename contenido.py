"""Índice editorial. Los destinos internos son rutas sin barra inicial."""

CORREO = "santibonacci@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/santiagobonacci/"
GITHUB = "https://github.com/sbonacci33"
SINTESIS = "https://sintesisestrategica.onrender.com/"
# URL del sitio de análisis político cuando se publique.
SITIO_ANALISIS = None
CV = "docs/Santiago_Bonacci_CV.pdf"
BALANCE = "trabajos/analisis/balance-tiktok-instagram"

CUCHA_WEB = "https://cucha.com.ar/"
CUCHA_IG = "https://www.instagram.com/cucha.cba/"
# Cifra redondeada informada por el cofundador, independiente de las series de reels.
CUCHA_SEGUIDORES = "40 mil"
CUCHA_CORTE = "Diciembre de 2026"
AGENDA = "docs/Agenda_politica_Cordoba.pdf"
COMENTARIOS = "docs/Comentarios_y_demandas.pdf"
MENSUAL = "docs/Informe_mensual.pdf"
PDF_BALANCE = "docs/Balance anual TikTok Instagram.pdf"
TRIMESTRAL = "docs/INFORME MÉTRICAS T2 CUCHÁ.pdf"
HISTORICO = "docs/Informe Metricas Instagram Junio 2023 - Julio 2025.pdf"

MENU = {
    "inicio": "Inicio",
    "cucha": "Cuchá",
    "comunicacion-publica": "Comunicación pública",
    "trabajos": "Informes",
    "articulos": "Investigación",
    "sobre_mi": "Sobre mí",
    "contacto": "Contacto",
}

# Las direcciones de la versión anterior continúan disponibles.
# Título, descripción, entrada de navegación activa.
PAGINAS = {
    "inicio": (
        "Comunicación social y análisis de audiencias",
        "Santiago Bonacci, comunicador social, cofundador de Cuchá y docente de la UNC. Comunicación pública, análisis de medios e investigación en Córdoba.",
        "inicio",
    ),
    "cucha": (
        "Cuchá · Proyecto editorial",
        "Mi trabajo como cofundador y editor de Cuchá. Notas, entrevistas, producción audiovisual y análisis de audiencias en Córdoba.",
        "cucha",
    ),
    "comunicacion-publica": (
        "Comunicación pública",
        "Trayectoria en la Legislatura de Córdoba, la campaña legislativa de 2025 y el Ministerio de Vinculación y Gestión Institucional.",
        "comunicacion-publica",
    ),
    "trabajos": (
        "Análisis de medios e informes",
        "Muestras de informes sobre la agenda política de Córdoba, comentarios en redes y audiencias. Herramientas para el análisis de medios.",
        "trabajos",
    ),
    "menciones": (
        "Buscador de menciones",
        "Prototipo de monitoreo de noticias para rastrear nombres y temas, consultar las fuentes originales y explorar palabras asociadas.",
        "trabajos",
    ),
    BALANCE: (
        "Balance de campaña",
        "Análisis de visualizaciones, seguidores y distribución de la atención en TikTok e Instagram durante la campaña legislativa de 2025.",
        "trabajos",
    ),
    "sintesis": (
        "Síntesis Estratégica",
        "Proyecto de formación en Python y Django. Un portal para organizar, consultar y comentar informes digitales.",
        "trabajos",
    ),
    "articulos": (
        "Investigación y docencia en comunicación",
        "Tesis doctoral sobre adolescentes y política en Córdoba, docencia, equipos de investigación de la UNC y producciones académicas.",
        "articulos",
    ),
    "producciones": (
        "Archivo audiovisual",
        "Producciones de Cuchá y del Ministerio de Vinculación y Gestión Institucional de Córdoba.",
        "producciones",
    ),
    "escritos": (
        "Notas y entrevistas de Cuchá",
        "Selección de artículos periodísticos sobre cultura, historia y consumo de medios en Córdoba.",
        "cucha",
    ),
    "sobre_mi": (
        "Sobre mí",
        "Mi recorrido en comunicación pública, Cuchá y la Universidad Nacional de Córdoba. Formación en análisis de datos, proyectos y currículum.",
        "sobre_mi",
    ),
    "contacto": ("Contacto", "Contacto profesional y académico de Santiago Bonacci en Córdoba, Argentina.", "contacto"),
    "cv": ("Currículum", "Experiencia profesional, formación y docencia. Currículum descargable en PDF.", "sobre_mi"),
}

DESTACADOS = {
    "cucha": {
        "nombre": "Cuchá",
        "area": "Proyecto editorial",
        "imagen": "cucha",
        "resumen": f"Cofundé este medio de Córdoba. Escribo, edito y analizo cómo crece su comunidad, que ya reúne a {CUCHA_SEGUIDORES} seguidores en Instagram.",
        "accion": "Notas, videos y audiencias",
    },
    "comunicacion-publica": {
        "nombre": "Comunicación pública",
        "area": "Instituciones y campañas",
        "imagen": "instituciones",
        "resumen": "Trabajé en la Legislatura y en la campaña de 2025. En el Gobierno de Córdoba planifico coberturas y sigo la agenda de los medios.",
        "accion": "Ver trayectoria",
    },
    "trabajos": {
        "nombre": "Análisis de medios",
        "area": "Monitoreo y audiencias",
        "imagen": "menciones",
        "resumen": "Sigo la agenda política de Córdoba. Cruzo la cobertura de prensa con los comentarios en redes y los reclamos que aparecen en los barrios.",
        "accion": "Ver informes y herramientas",
    },
}

INFORMES_CUCHA = [
    ("Instagram de Cuchá · 2025", "Muestra · Abril a junio de 2025 · PDF", TRIMESTRAL),
    ("Evolución de la audiencia · 2023 a 2025", "Muestra · Junio de 2023 a julio de 2025 · PDF", HISTORICO),
]

# La fecha de publicación de una muestra y el período que estudia son distintos.
INFORMES = {
    "agenda": {
        "titulo": "Agenda política de Córdoba",
        "tipo": "Informe semanal",
        "edicion": "20 de diciembre de 2026",
        "periodo": "Del 6 al 18 de diciembre de 2026",
        "resumen": "Qué lugar ocuparon las elecciones de 2027 en la cobertura de 144 medios.",
        "texto": "Cada semana preparo un informe sobre la agenda política de Córdoba para el equipo de comunicación con el que trabajo. Identifico qué temas ganan espacio en la prensa, quiénes intervienen y qué decisiones conviene seguir de cerca.",
        "ejemplo": "En esta edición analicé 1.186 notas de 144 medios. La campaña de 2027 ya ocupaba casi tanto espacio en la prensa como la actividad del gobierno provincial y la Legislatura. Hubo 375 notas sobre las elecciones y 417 sobre la gestión de ambas instituciones.",
        "nota": "El relevamiento cerró a las 10 h del 18 de diciembre. Excluí las notas repetidas y las emisiones en vivo de radio y televisión.",
        "archivo": AGENDA,
        "paginas": 5,
        "imagen": "agenda",
    },
    "comentarios": {
        "titulo": "Comentarios, preocupaciones y demandas",
        "tipo": "Análisis de comentarios",
        "edicion": "20 de diciembre de 2026",
        "periodo": "Del 29 de noviembre al 14 de diciembre de 2026",
        "resumen": "Qué cambia al comparar 1.251 comentarios en redes con los reclamos de los barrios.",
        "texto": "Otra parte de mi trabajo consiste en identificar qué pide la gente cuando comenta una noticia o un anuncio. Comparo esos pedidos con los reclamos que recogen los medios en los barrios y con las búsquedas en Google.",
        "ejemplo": "Para este informe analicé 1.251 comentarios en 70 publicaciones. Un solo video concentró 121 de los 227 mensajes en contra. Al separar los pedidos concretos, encontré que el reclamo más frecuente era el arreglo y la pavimentación de las calles.",
        "nota": "Los períodos varían según la fuente. Estos resultados describen las conversaciones relevadas y no se pueden generalizar a toda la población de Córdoba.",
        "archivo": COMENTARIOS,
        "paginas": 5,
        "imagen": "comentarios",
    },
    "mensual": {
        "titulo": "Informe mensual de redes y medios",
        "tipo": "Seguimiento mensual",
        "edicion": None,
        "periodo": "Del 21 de octubre al 20 de noviembre",
        "resumen": "Cómo cambia la respuesta del público entre las cuentas de una institución y las de los medios.",
        "texto": "Cada mes comparo lo que publica una institución con lo que cuentan los medios sobre ella. Reviso las entrevistas, las noticias y los comentarios para proponer qué temas retomar y qué preguntas responder el mes siguiente.",
        "ejemplo": "En este ejemplo, el 8 % de los comentarios en las cuentas propias son críticos. En las publicaciones de los medios, la proporción sube al 49 %. Si mirara solo el promedio, pasaría por alto dónde se concentran los cuestionamientos.",
        "nota": "El modelo conserva la estructura de mis informes mensuales. Las cifras son ilustrativas y se omiten los datos que identificarían al cliente.",
        "archivo": MENSUAL,
        "paginas": 9,
        "imagen": "informe",
    },
}

HERRAMIENTAS = [
    ("Buscador de menciones", "Python y Streamlit · Localizar noticias y leer cada mención en contexto", "menciones"),
    ("Síntesis Estratégica", "Python y Django · Buscar y consultar informes en un mismo archivo", "sintesis"),
]

CERTIFICADOS = [
    ("Excel", "Excel"), ("Python", "Python"), ("Tableau", "Tableu"), ("Power BI", "Power BI"),
]

FORMACION = [
    ("Tablero de publicaciones", "Excel y Power Query · Audiencias de Cuchá · XLSX", "docs/ProyectoFinal_Bonacci_Santiago.xlsx"),
    ("Consultas y bases relacionales", "SQL · Tablas, cruces y vistas", "https://drive.google.com/drive/folders/1tCSmsCo0TYI1BB0lcCeOBF3QC8jn2wBp?usp=drive_link"),
    ("Reporte de ventas", "Power BI · Modelo de datos y segmentación", "https://drive.google.com/file/d/1qG3JHPBuQopXvYI9t9dJHLuUqY795Cds/view"),
    ("Rendimiento de contenidos", "Tableau · Ejercicio con datos simulados", "https://public.tableau.com/app/profile/santiago.bonacci/viz/EntregaFinalSantiagoBonacci/Inicio"),
]

# Cada ficha separa el enfoque del trabajo y los datos de publicación.
PUBLICACIONES = [
    {
        "tipo": "Capítulo de libro",
        "anio": 2022,
        "titulo": "Espacio público y comunicación comunitaria",
        "titulo_completo": "Potencialidad del espacio público proletario / contra hegemónico en los intersticios del espacio público burgués: producción y circulación de contenidos de comunicación comunitaria",
        "aporte": "Estudiamos cómo circulan los relatos de medios y organizaciones comunitarias y en qué condiciones logran disputar un lugar en la conversación pública.",
        "credito": "Con Nidia Abatedaga y María Ordoñez. En Reivindicar el cambio, Huvaití Ediciones, pp. 345 a 365.",
        "enlace": "https://www.alaic.org/wp-content/uploads/2022/09/reivindicar_el_cambio-GT8-ALAIC-2022-1.pdf#page=345",
        "accion": "Leer capítulo",
    },
    {
        "tipo": "Ponencia",
        "anio": 2021,
        "titulo": "Conflictos laborales en los medios",
        "titulo_completo": "Procesos de subjetivación y carácter de la conflictividad laboral en trabajadores de medios masivos de difusión",
        "aporte": "Nos preguntamos qué ocurre cuando quienes trabajan en un medio cooperativo deben resolver un conflicto laboral y, a la vez, tomar decisiones sobre la organización.",
        "credito": "Con Nidia Abatedaga. IV Jornadas de Sociología, Facultad de Ciencias Políticas y Sociales, Universidad Nacional de Cuyo.",
        "enlace": "https://bdigital.uncuyo.edu.ar/ficha/17036",
        "accion": "Ver ponencia",
    },
    {
        "tipo": "Memorias de investigación",
        "anio": 2020,
        "titulo": "Comunicación y trabajo en el espacio público",
        "titulo_completo": "Comunicación y trabajo en el espacio público: praxis comunicativa e identidades laborales de organizaciones mediáticas y no mediáticas autogestionadas",
        "aporte": "Presentamos una línea de investigación sobre cómo se organizan los trabajadores y cómo cuentan su experiencia hacia afuera de sus organizaciones.",
        "credito": "Con Nidia Abatedaga y María Ercilia Alaniz. Memorias del CIPeCo, Facultad de Ciencias de la Comunicación, UNC, pp. 97 a 105.",
        "enlace": "https://archivo.fcc.unc.edu.ar/sites/default/files/archivos/memorias_cipeco_5_2.pdf#page=97",
        "accion": "Leer trabajo",
    },
    {
        "tipo": "Capítulo de libro",
        "anio": 2020,
        "titulo": "De la resistencia a la autoexplotación laboral",
        "aporte": "Abordamos una tensión de la autogestión. El esfuerzo colectivo por sostener una fuente de trabajo puede llevar a extender la jornada y asumir más tareas.",
        "credito": "Con Nidia Abatedaga. En La producción colectiva y sus dilemas, UNC y Universidad Nacional de Villa María, pp. 34 a 43.",
        "enlace": "mailto:" + CORREO + "?subject=Consulta%20sobre%20el%20cap%C3%ADtulo%20De%20la%20resistencia%20a%20la%20autoexplotaci%C3%B3n%20laboral",
        "accion": "Consultar por correo",
    },
    {
        "tipo": "Artículo de revista",
        "anio": 2014,
        "titulo": "Pablo Trapero: la calle en el cine",
        "aporte": "Analizamos cómo tres películas de Pablo Trapero representan las diferencias de clase a través de sus personajes, los espacios que habitan y sus conflictos.",
        "credito": "Con Cristóbal Pécora y Juan José Ronco Rampulla. Toma Uno, n.º 3, Facultad de Artes, UNC, pp. 169 a 180.",
        "enlace": "https://doi.org/10.55442/tomauno.n3.2014.9300",
        "accion": "Leer artículo",
    },
]

NOTAS = [
    {
        "titulo": "¿Cuáles son los medios más consumidos por los cordobeses?",
        "genero": "Periodismo de datos",
        "fecha": "4 dic 2025",
        "aporte": "A partir de un informe de la UNC sobre consumos culturales en 2021, expliqué con qué dispositivos se conectaban los cordobeses y cómo elegían informarse y entretenerse.",
        "url": "https://cucha.com.ar/cuales-son-los-medios-mas-consumidos-por-los-cordobeses/",
    },
    {
        "titulo": "Soberanía caminada: María “La Grande” y el Gaucho Rivero, dos presencias clave en la historia de Malvinas",
        "genero": "Informe especial",
        "fecha": "2 abr 2025",
        "aporte": "Reconstruí dos episodios del siglo XIX para contar la historia de la presencia argentina en las islas antes de la guerra de 1982.",
        "url": "https://cucha.com.ar/soberania-caminada-maria-la-grande-y-el-gaucho-rivero-dos-presencias-clave-en-la-historia-de-malvinas/",
    },
    {
        "titulo": "La televisión, un medio vigente entre los cordobeses",
        "genero": "Análisis de medios",
        "fecha": "13 oct 2024",
        "aporte": "Una encuesta de la UNC a 600 personas me permitió contar cómo conviven el uso diario del televisor y la preferencia por las redes para informarse.",
        "url": "https://cucha.com.ar/la-television-un-medio-vigente-entre-los-cordobeses/",
    },
    {
        "titulo": "A corazón abierto. Entrevista a la fotógrafa Julieta Cementerio",
        "genero": "Entrevista",
        "fecha": "28 sep 2022",
        "aporte": "Entrevisté a la fotógrafa Julieta Cementerio sobre cómo una experiencia personal dio origen a Des/marcarse, su proyecto de retratos de mujeres con cicatrices.",
        "url": "https://cucha.com.ar/a-corazon-abierto-entrevista-a-la-fotografa-julieta-cementerio/",
    },
]

# Cada grupo de videos se vincula con su página mediante la misma clave de ruta.
# Las cifras son referencias aportadas por Santiago. None indica que no hay cifra informada.
PRODUCCIONES = {
    "cucha": {
        "nombre": "Cuchá",
        "corto": "Cuchá",
        "cuenta": "cucha.cba",
        "enfoque": "En Cuchá, un baile de cuarteto puede ser el punto de partida para contar cómo operaba la censura. Estas son algunas de las piezas que organicé o en las que participé junto al equipo.",
        "piezas": [
            {
                "titulo": "El cuarteto en la dictadura",
                "texto": "La censura al cuarteto, el Mundial del 78 y la música que La Mona Jiménez mantuvo viva en los bailes de Córdoba.",
                "tema": "Cultura y memoria",
                "arte": "disco",
                "reel": "DLLepydPZ46",
                "vistas": "660 mil",
            },
            {
                "titulo": "#NiUnaMenos, a once años de la primera marcha",
                "texto": "Registro de la movilización en Córdoba, en una producción conjunta de Cuchá y el Centro de Medios.",
                "tema": "Cobertura",
                "arte": "marcha",
                "reel": "DZLbf5-TK14",
                "vistas": None,
            },
            {
                "titulo": "Exploración en el mar argentino",
                "texto": "Un robot submarino desciende al cañón de Mar del Plata. Desde la superficie, científicos argentinos muestran la vida en el fondo del Atlántico Sur.",
                "tema": "Divulgación científica",
                "arte": "mar",
                "reel": "DM5SjnJuOG5",
                "vistas": "86,7 mil",
            },
            {
                "titulo": "Marcha Federal Universitaria en Córdoba",
                "texto": "Una recorrida entre quienes salieron a las calles de Córdoba en defensa de la universidad pública.",
                "tema": "Cobertura",
                "arte": "universidad",
                "reel": "C6H4PfHxQka",
                "vistas": "67,8 mil",
            },
        ],
    },
    "comunicacion-publica": {
        "nombre": "Ministerio de Vinculación y Gestión Institucional",
        "corto": "Ministerio",
        "cuenta": "minvinculacioncba",
        "enfoque": "Participé en estas producciones con el equipo de comunicación del Ministerio. Incluyen relatos de los barrios, coberturas e información de servicio.",
        "piezas": [
            {
                "titulo": "Somos Barrio · Voces de vecinos",
                "texto": "Vecinas y vecinos cuentan qué hace especial al lugar donde viven.",
                "tema": "Voces del barrio",
                "arte": "barrio",
                "reel": "Db9Fi8ihvhh",
                "vistas": None,
            },
            {
                "titulo": "Somos Barrio · Instituciones",
                "texto": "Las historias detrás de los espacios y las instituciones que crecen con el trabajo de quienes habitan cada barrio.",
                "tema": "Instituciones barriales",
                "arte": "espacios",
                "reel": "DZcxpVruU2m",
                "vistas": None,
            },
            {
                "titulo": "Vigilia por la visita del papa León XIV",
                "texto": "La apertura del predio de FAdeA y la espera de los miles de peregrinos que se acercaron al encuentro.",
                "tema": "Crónica",
                "arte": "vigilia",
                "reel": "Dfial0rBdJN",
                "vistas": "298 mil",
            },
            {
                "titulo": "Qué llevar al encuentro con el papa",
                "texto": "Una guía breve para quienes se preparaban para asistir al encuentro en Córdoba.",
                "tema": "Información de servicio",
                "arte": "guia",
                "reel": "DfYI2-sx2Gb",
                "vistas": "43,6 mil",
            },
            {
                "titulo": "Panaderías Sociales",
                "texto": "Referentes de comedores y merenderos comparten lo que saben de panadería y producen en comunidad.",
                "tema": "Vida comunitaria",
                "arte": "pan",
                "reel": "DbnnuvXOx-e",
                "vistas": "12,6 mil",
            },
        ],
    },
}

OTROS_VIDEOS_CUCHA = [
    ("TikTok · 01", "https://www.tiktok.com/@cucha.cordoba/video/7534335335875071238"),
    ("TikTok · 02", "https://www.tiktok.com/@cucha.cordoba/video/7498928102798658821"),
    ("Instagram", "https://www.instagram.com/cucha.cba/reel/DJrCWrou7J1/"),
]

EXPERIENCIA = [
    ("2026 – presente", "Gobierno de la Provincia de Córdoba", "Comunicación · Ministerio de Vinculación y Gestión Institucional", "Planificación de coberturas y materiales de prensa. Informes semanales de agenda política y análisis de comentarios y demandas."),
    ("2025", "Campaña legislativa", "Comunicación política", "Análisis de audiencias y balance de la actividad de campaña en Instagram y TikTok."),
    ("Inicio · 2024", "Legislatura de la Provincia de Córdoba", "Asesor técnico en comunicación", "Asesoramiento en comunicación política, planificación digital y análisis del rendimiento de publicaciones."),
    ("2022 – presente", "Cuchá", "Cofundador y editor", "Agenda y edición de un medio digital de Córdoba. Entrevistas, producción audiovisual e informes de audiencias."),
    ("2017 – presente", "Universidad Nacional de Córdoba", "Docente · Facultad de Ciencias de la Comunicación", "Teorías Sociológicas I y II. Investigación, tutoría y evaluación de trabajos finales de grado."),
    ("Desde 2015", "Enseñanza secundaria en Córdoba", "Docente de Comunicación y Ciencias Sociales", "Comunicación, cultura digital, sociología y comunicación de la ciencia."),
]
