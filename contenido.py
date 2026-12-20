"""Índice editorial. Los destinos internos son rutas sin barra inicial."""

CORREO = "santibonacci@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/santiagobonacci/"
GITHUB = "https://github.com/sbonacci33"
CV = "docs/Santiago_Bonacci_CV.pdf"
BALANCE = "trabajos/analisis/balance-tiktok-instagram"

MENU = {
    "inicio": "Inicio",
    "trabajos": "Estrategia",
    "escritos": "Periodismo",
    "producciones": "Audiovisuales",
    "articulos": "Investigación",
    "sobre_mi": "Perfil",
    "contacto": "Contacto",
}

# Título, descripción y entrada de navegación activa.
PAGINAS = {
    "inicio": (
        "Comunicación y estrategia",
        "Comunicador social y docente de la UNC en Córdoba, Argentina. Análisis de la agenda pública, estudios de audiencias y planificación de la comunicación.",
        "inicio",
    ),
    "trabajos": (
        "Estrategia y análisis",
        "Casos de comunicación pública, análisis de audiencias y desarrollo de herramientas para el monitoreo de medios.",
        "trabajos",
    ),
    "articulos": (
        "Investigación y publicaciones académicas",
        "Artículos, capítulos de libro y ponencias en coautoría sobre cine, trabajo y comunicación. Investigación en curso y docencia en la UNC.",
        "articulos",
    ),
    "producciones": (
        "Producciones audiovisuales",
        "Coberturas, historias de Córdoba y videos de servicio en los que participé con los equipos de Cuchá y del Ministerio de Vinculación y Gestión Institucional.",
        "producciones",
    ),
    "escritos": (
        "Periodismo en Cuchá",
        "Notas, informes periodísticos y entrevistas que escribí para el medio digital Cuchá sobre cultura, memoria y consumo de medios.",
        "escritos",
    ),
    "sobre_mi": (
        "Perfil",
        "Soy Santiago Bonacci, comunicador social, cofundador de Cuchá y docente de Teorías Sociológicas en la Universidad Nacional de Córdoba.",
        "sobre_mi",
    ),
    "contacto": (
        "Contacto",
        "Contacto profesional y académico de Santiago Bonacci en Córdoba, Argentina.",
        "contacto",
    ),
    "cv": (
        "Currículum",
        "Experiencia profesional, formación y docencia de Santiago Bonacci. Versión descargable en PDF.",
        "sobre_mi",
    ),
}

CASOS = {
    "cucha": {
        "nombre": "Cuchá",
        "area": "Estrategia editorial",
        "imagen": "cucha",
        "resumen": "Comparé 94 publicaciones con siete trimestres anteriores y propuse qué formatos y horarios probar.",
        "rol": "Cofundador y editor",
        "periodo": "Desde 2022",
        "titulo": "¿Qué historias encuentran público en Córdoba?",
        "intro": "Cofundé Cuchá con colegas de la comunicación. Elegimos qué investigar, buscamos fuentes y discutimos cómo contar historias de Córdoba. Parte de mi trabajo es volver sobre lo publicado para decidir dónde conviene poner nuestro tiempo.",
        "metodo": "Para el informe de Instagram del segundo trimestre de 2025, comparé 94 publicaciones con los siete trimestres anteriores. Separé los resultados por tema, formato, día y horario. Me interesaba distinguir una tendencia sostenida de los picos que puede generar un solo video.",
        "lectura": "El alcance medio de los videos cortos fue 2,5 veces el de las imágenes individuales. Entre las piezas con mejor respuesta aparecieron historias sobre el cuarteto y la memoria colectiva. El tema también pesa a la hora de interpretar la diferencia entre formatos.",
        "decision": "Propuse reservar más espacio para el video corto, reforzar las publicaciones de los sábados y probar la franja de las 14. Para evaluar esa decisión, compararía historias de temas similares y revisaría tanto el alcance como la participación.",
        "recursos": [
            ("Informe trimestral de Instagram", "PDF · Abril a junio de 2025", "docs/INFORME MÉTRICAS T2 CUCHÁ.pdf"),
            ("Informe de estrategia editorial", "PDF · Julio de 2023 a junio de 2025", "docs/Informe Metricas Instagram Junio 2023 - Julio 2025.pdf"),
            ("Periodismo en Cuchá", "Notas, informes y entrevistas que escribí para el medio", "escritos"),
            ("Sitio de Cuchá", "Medio digital de Córdoba", "https://cucha.com.ar/"),
            ("Instagram de Cuchá", "Publicaciones y videos", "https://www.instagram.com/cucha.cba/"),
        ],
    },
    "comunicacion-publica": {
        "nombre": "Comunicación pública",
        "area": "Planificación institucional",
        "imagen": "instituciones",
        "resumen": "Distingo menciones, citas y entrevistas para que el equipo pueda decidir qué temas necesitan una respuesta.",
        "rol": "Equipo de comunicación",
        "periodo": "Desde 2026",
        "titulo": "¿Qué lugar ocupa una institución en la noticia?",
        "intro": "En el Ministerio de Vinculación y Gestión Institucional de la Provincia de Córdoba trabajo con equipos que conocen cada programa de primera mano. Verifico antecedentes, preparo contenidos y analizo cómo los medios retoman esos temas.",
        "metodo": "Para el seguimiento de prensa, registro el medio, la fecha, el enlace y el lugar que ocupa la voz institucional. Vuelvo a la nota original antes de clasificarla y separo las republicaciones. Una búsqueda por nombre también encuentra resultados que quedan fuera del informe.",
        "lectura": "Una entrevista y una mención al pasar suman una aparición cada una. La primera permite explicar una política y responder preguntas. La segunda puede limitarse a una línea en una crónica. Distinguirlas cambia la lectura de la cobertura.",
        "decision": "En los informes para el equipo señalo qué preguntas siguen abiertas. Para decidir cómo responderlas, importa saber quién las hace. En la cobertura de la visita del Papa, por ejemplo, una guía sobre qué llevar servía a quienes planeaban asistir. La crónica de la vigilia acercaba la experiencia de los peregrinos a quienes seguían el encuentro a distancia.",
        "recursos": [
            ("Buscador de menciones", "Prototipo personal de monitoreo web", "menciones"),
            ("Balance de una campaña digital", "Caso anterior · 2024 a 2025", BALANCE),
        ],
    },
    "menciones": {
        "nombre": "Buscador de menciones",
        "area": "Monitoreo de medios",
        "imagen": "menciones",
        "resumen": "Desarrollé un prototipo que reúne noticias y detecta qué palabras aparecen junto a un nombre.",
        "rol": "Proyecto personal",
        "periodo": "Prototipo",
        "titulo": "¿Qué se dice junto a un nombre?",
        "intro": "Cuando sigo un tema en distintos medios, una lista de enlaces es apenas el comienzo. Desarrollé un prototipo para reunir resultados, ubicar los términos buscados y elegir qué textos vale la pena leer de cerca.",
        "metodo": "La aplicación busca páginas con DuckDuckGo, procesa el texto disponible y cuenta menciones. Guarda los resultados en SQLite y los presenta en un tablero de Streamlit con filtros y opciones de descarga.",
        "lectura": "El recuento de palabras y pares de palabras frecuentes ayuda a detectar temas asociados. Una misma expresión puede aparecer en una cita, en una crítica o en el menú de un sitio. Por eso vuelvo a las fuentes para interpretar cada coincidencia.",
        "decision": "Uso el tablero como punto de partida para ordenar una lectura. Los resultados dependen de lo que indexa el buscador y de las páginas accesibles. No representan la totalidad de la cobertura ni permiten inferir la opinión de la población.",
        "recursos": [
            ("Código y guía de uso", "Python · Streamlit · SQLite", GITHUB + "/buscador-menciones"),
            ("Criterios para leer la cobertura", "Comunicación pública", "comunicacion-publica"),
        ],
    },
    "sintesis": {
        "nombre": "Síntesis Estratégica",
        "area": "Desarrollo web",
        "imagen": "",
        "resumen": "Un portal para guardar, consultar y comentar informes digitales.",
        "rol": "Proyecto de formación",
        "periodo": "Coderhouse · Python",
        "titulo": "¿Cómo mantener los informes al alcance del equipo?",
        "intro": "Como trabajo final del curso de Python en Coderhouse desarrollé un portal de informes con Django. La idea fue reunir en un mismo lugar las publicaciones y la conversación sobre cada documento.",
        "metodo": "Organicé el sitio en módulos de perfiles, informes y comentarios. La aplicación permite registrar usuarios, editar perfiles y administrar documentos en PDF.",
        "lectura": "El proyecto me permitió trabajar sobre una pregunta de edición. ¿Qué puede consultar un visitante y qué acciones conviene reservar para las personas que administran las publicaciones?",
        "decision": "Separé las vistas públicas de las acciones con acceso restringido. En el repositorio se pueden consultar la implementación y las instrucciones para ejecutar el proyecto.",
        "recursos": [
            ("Código y presentación", "Proyecto final · Django", GITHUB + "/sintesis_estrategica"),
            ("Primera versión", "Carga y búsqueda de datos", GITHUB + "/TuPrimeraPagina-Bonacci"),
            ("Certificado de Python", "Coderhouse", "assets/Certificado Python.png"),
        ],
    },
    BALANCE: {
        "nombre": "Balance de campaña",
        "area": "Análisis de audiencias",
        "imagen": "",
        "resumen": "Una lectura de los picos de atención en TikTok e Instagram durante una campaña.",
        "rol": "Análisis de redes",
        "periodo": "Nov. 2024 a oct. 2025",
        "titulo": "¿Cuánto pesa una campaña en un balance anual?",
        "intro": "Para interpretar el desempeño de una cuenta durante doce meses, separé los dos meses de campaña del resto del año. El promedio anual ocultaba una concentración muy marcada de la atención.",
        "metodo": "Revisé la distribución temporal de las visualizaciones, el crecimiento de seguidores y las vías de llegada a los contenidos. Leí por separado los datos de TikTok y los de Instagram.",
        "lectura": "En TikTok, cerca de 598 mil de las 718 mil visualizaciones del año se concentraron en septiembre y octubre de 2025. Es alrededor del 83 % en apenas dos meses.",
        "decision": "Para planificar el período siguiente conviene definir dos referencias, una para la actividad habitual y otra para campañas. Así se puede evaluar el desempeño de una publicación cotidiana sin tomar un pico excepcional como meta permanente.",
        "recursos": [
            ("Otro caso de análisis de audiencias", "Informe trimestral de Cuchá", "cucha"),
        ],
    },
}

DESTACADOS = ("cucha", "comunicacion-publica", "menciones")
for ruta, caso in CASOS.items():
    PAGINAS[ruta] = (caso["nombre"], caso["resumen"], "trabajos")

# Alcance medio por publicación, Cuchá, segundo trimestre de 2025.
ALCANCE = [("Reels", 29333), ("Imágenes", 11755), ("Secuencias", 9384)]

FORMACION = [
    ("Síntesis Estratégica", "Django · Portal de informes, perfiles y comentarios", "sintesis"),
    ("Consultas y bases relacionales", "SQL · Tablas, cruces y vistas", "https://drive.google.com/drive/folders/1tCSmsCo0TYI1BB0lcCeOBF3QC8jn2wBp?usp=drive_link"),
    ("Reporte de ventas", "Power BI · Modelo de datos y segmentación", "https://drive.google.com/file/d/1qG3JHPBuQopXvYI9t9dJHLuUqY795Cds/view"),
    ("Rendimiento de contenidos", "Tableau · Ejercicio con datos simulados", "https://public.tableau.com/app/profile/santiago.bonacci/viz/EntregaFinalSantiagoBonacci/Inicio"),
    ("Tablero de publicaciones", "Excel y Power Query · XLSX", "docs/ProyectoFinal_Bonacci_Santiago.xlsx"),
]

# Cada ficha separa el enfoque del trabajo y los datos de publicación.
# En la portada se muestra el título breve. En Investigación, la referencia completa.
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
        "aporte": "Para contar la historia de Malvinas antes de 1982, reconstruí el paso de dos figuras del siglo XIX por las islas, la cacica tehuelche María la Grande y el Gaucho Rivero.",
        "url": "https://cucha.com.ar/soberania-caminada-maria-la-grande-y-el-gaucho-rivero-dos-presencias-clave-en-la-historia-de-malvinas/",
    },
    {
        "titulo": "La televisión, un medio vigente entre los cordobeses",
        "genero": "Análisis de medios",
        "fecha": "13 oct 2024",
        "aporte": "Leí una encuesta de la UNC a 600 personas para explicar una aparente contradicción. El televisor seguía encendido en los hogares, aunque las noticias llegaban cada vez más por las redes.",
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
        "enfoque": "Un baile de cuarteto puede ser el punto de partida para contar cómo operaba la censura. En Cuchá buscamos esas conexiones entre la vida cotidiana y los temas de la agenda pública.",
        "piezas": [
            {
                "titulo": "El cuarteto en la dictadura",
                "texto": "La censura al cuarteto, el Mundial del 78 y la música que La Mona Jiménez mantuvo viva en los bailes de Córdoba.",
                "tema": "Cultura y memoria",
                "arte": "disco",
                "en_caso": True,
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
        "enfoque": "A veces hace falta explicar cómo participar de un encuentro. Otras, dejar que quienes estuvieron ahí cuenten qué significó para ellos.",
        "piezas": [
            {
                "titulo": "Somos Barrio. Voces de vecinos",
                "texto": "Vecinas y vecinos cuentan qué hace especial al lugar donde viven.",
                "tema": "Voces del barrio",
                "arte": "barrio",
                "reel": "Db9Fi8ihvhh",
                "vistas": None,
            },
            {
                "titulo": "Somos Barrio. Instituciones",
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
                "en_caso": True,
                "reel": "Dfial0rBdJN",
                "vistas": "298 mil",
            },
            {
                "titulo": "Qué llevar al encuentro con el Papa",
                "texto": "Una guía breve para quienes se preparaban para asistir al encuentro en Córdoba.",
                "tema": "Información de servicio",
                "arte": "guia",
                "en_caso": True,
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
    ("2026 – presente", "Gobierno de la Provincia de Córdoba", "Comunicación · Ministerio de Vinculación y Gestión Institucional", "Monitoreo de medios e informes de cobertura. Planificación de la comunicación con áreas de gobierno y redacción de materiales de prensa."),
    ("2022 – presente", "Cuchá", "Cofundador y editor", "Planificación editorial, entrevistas y edición. Análisis de 94 publicaciones del segundo trimestre de 2025 en comparación con los siete trimestres previos."),
    ("2024 – 2025", "Legislatura de la Provincia de Córdoba", "Asesor técnico en comunicación", "Asesoramiento en comunicación política y estrategia digital. Seguimiento de publicaciones y elaboración de informes de rendimiento."),
    ("2017 – presente", "Universidad Nacional de Córdoba", "Docente · Facultad de Ciencias de la Comunicación", "Teorías Sociológicas I y II. Coordinación de grupos, investigación y evaluación de trabajos finales de grado."),
    ("Desde 2015", "Enseñanza secundaria en Córdoba", "Docente de Comunicación y Ciencias Sociales", "Clases y proyectos sobre medios, cultura digital, sociología y comunicación de la ciencia."),
]


# Índice y navegación entre secciones. Las cantidades se calculan a partir del archivo.
AREAS = {
    "trabajos": ("estrategia", "Estrategia y análisis", len(DESTACADOS), "casos"),
    "escritos": ("periodismo", "Periodismo", len(NOTAS), "notas en Cuchá"),
    "producciones": (
        "audiovisuales", "Audiovisuales",
        sum(len(grupo["piezas"]) for grupo in PRODUCCIONES.values()), "reels",
    ),
    "articulos": ("investigacion", "Investigación", len(PUBLICACIONES), "trabajos académicos"),
}
