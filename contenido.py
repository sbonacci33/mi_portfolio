"""Índice editorial. Los destinos internos son rutas sin barra inicial."""

CORREO = "santibonacci@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/santiagobonacci/"
GITHUB = "https://github.com/sbonacci33"
CV = "docs/Santiago_Bonacci_CV.pdf"
BALANCE = "trabajos/analisis/balance-tiktok-instagram"

CUCHA_WEB = "https://cucha.com.ar/"
CUCHA_IG = "https://www.instagram.com/cucha.cba/"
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
    "sobre_mi": "Perfil",
    "contacto": "Contacto",
}

# Las direcciones de la versión anterior continúan disponibles.
# Título, descripción, entrada de navegación activa.
PAGINAS = {
    "inicio": (
        "Comunicación y estrategia",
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
        "Informes mensuales de comunicación, análisis de audiencias, balance de campaña y herramientas de monitoreo de prensa.",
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
        "Socialización política adolescente, docencia en la Universidad Nacional de Córdoba y trabajos académicos sobre comunicación, medios y cultura.",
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
        "Perfil",
        "Comunicador social, cofundador de Cuchá y docente de Teorías Sociológicas en la Universidad Nacional de Córdoba.",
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
        "resumen": "Cofundé este medio digital de Córdoba. Participo en la definición de la agenda, escribo notas y trabajo en producciones audiovisuales.",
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
        "resumen": "Analizo la cobertura de prensa y las conversaciones en redes. Preparo informes mensuales para orientar las decisiones de comunicación.",
        "accion": "Informes y buscador de menciones",
    },
}

INFORMES_CUCHA = [
    ("Instagram de Cuchá", "Abril a junio de 2025 · Informe trimestral en PDF", TRIMESTRAL),
    ("Evolución de la audiencia", "Cuchá · Informe de dos años en PDF", HISTORICO),
]

FORMACION = [
    ("Síntesis Estratégica", "Django · Portal de informes, perfiles y comentarios", "sintesis"),
    ("Consultas y bases relacionales", "SQL · Tablas, cruces y vistas", "https://drive.google.com/drive/folders/1tCSmsCo0TYI1BB0lcCeOBF3QC8jn2wBp?usp=drive_link"),
    ("Reporte de ventas", "Power BI · Modelo de datos y segmentación", "https://drive.google.com/file/d/1qG3JHPBuQopXvYI9t9dJHLuUqY795Cds/view"),
    ("Rendimiento de contenidos", "Tableau · Ejercicio con datos simulados", "https://public.tableau.com/app/profile/santiago.bonacci/viz/EntregaFinalSantiagoBonacci/Inicio"),
    ("Tablero de publicaciones", "Excel y Power Query · XLSX", "docs/ProyectoFinal_Bonacci_Santiago.xlsx"),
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

# Cada grupo de videos se vincula con su caso mediante la misma clave de ruta.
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
    ("2026 – presente", "Gobierno de la Provincia de Córdoba", "Comunicación · Ministerio de Vinculación y Gestión Institucional", "Planificación con las áreas de gobierno, seguimiento de la agenda de medios, informes de cobertura y materiales de prensa."),
    ("2025", "Campaña legislativa", "Comunicación política", "Análisis de audiencias y balance de la actividad de campaña en Instagram y TikTok."),
    ("Inicio · 2024", "Legislatura de la Provincia de Córdoba", "Asesor técnico en comunicación", "Asesoramiento en comunicación política, planificación digital y análisis del rendimiento de publicaciones."),
    ("2022 – presente", "Cuchá", "Cofundador y editor", "Agenda y edición de un medio digital de Córdoba. Entrevistas, producción audiovisual e informes de audiencias."),
    ("2017 – presente", "Universidad Nacional de Córdoba", "Docente · Facultad de Ciencias de la Comunicación", "Teorías Sociológicas I y II. Investigación, tutoría y evaluación de trabajos finales de grado."),
    ("Desde 2015", "Enseñanza secundaria en Córdoba", "Docente de Comunicación y Ciencias Sociales", "Comunicación, cultura digital, sociología y comunicación de la ciencia."),
]
