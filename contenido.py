"""Índice editorial. Los destinos internos son rutas sin barra inicial."""

CORREO = "santibonacci@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/santiagobonacci/"
GITHUB = "https://github.com/sbonacci33"
CV = "docs/Santiago_Bonacci_CV.pdf"
BALANCE = "trabajos/analisis/balance-tiktok-instagram"

MENU = {
    "inicio": "Inicio",
    "trabajos": "Proyectos",
    "articulos": "Investigación",
    "escritos": "Escritos",
    "sobre_mi": "Perfil",
    "contacto": "Contacto",
}

# Título, descripción y entrada de navegación activa.
PAGINAS = {
    "inicio": (
        "Comunicación y estrategia",
        "Comunicador social y docente de la UNC en Córdoba, Argentina. Planificación institucional, análisis de públicos y estrategia editorial.",
        "inicio",
    ),
    "trabajos": (
        "Proyectos",
        "Casos de comunicación pública, análisis de audiencias y desarrollo de herramientas para el monitoreo de medios.",
        "trabajos",
    ),
    "articulos": (
        "Investigación",
        "Docencia en la UNC, estudios sobre socialización política adolescente, medios autogestionados y comunicación en América Latina.",
        "articulos",
    ),
    "escritos": (
        "Escritos",
        "Una selección de mis notas y entrevistas en Cuchá sobre cultura, memoria y consumos de medios en Córdoba.",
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
        "resumen": "Cómo usamos los hábitos de la audiencia para planificar la cobertura de un medio cordobés.",
        "rol": "Cofundador y editor",
        "periodo": "Desde 2022",
        "titulo": "¿Qué historias encuentran público en Córdoba?",
        "intro": "Cofundé Cuchá con colegas de la comunicación. Elegimos qué investigar, buscamos fuentes y discutimos cómo contar historias de Córdoba. Parte de mi trabajo es volver sobre lo publicado para decidir dónde conviene poner nuestro tiempo.",
        "metodo": "Para el informe de Instagram del segundo trimestre de 2025, comparé 94 publicaciones con los siete trimestres anteriores. Separé los resultados por tema, formato, día y horario. Me interesaba distinguir una tendencia sostenida de los picos que puede generar un solo video.",
        "lectura": "El alcance medio de los videos cortos fue 2,5 veces el de las imágenes individuales. Entre las piezas con mejor respuesta aparecieron historias sobre el cuarteto y la memoria colectiva. El tema también pesa a la hora de interpretar la diferencia entre formatos.",
        "decision": "Propuse reservar más espacio para el video corto, reforzar las publicaciones de los sábados y probar la franja de las 14. Para evaluar la prueba conviene comparar piezas de temas similares y revisar tanto el alcance como la participación.",
        "recursos": [
            ("Informe trimestral de Instagram", "PDF · Abril a junio de 2025", "docs/INFORME MÉTRICAS T2 CUCHÁ.pdf"),
            ("Informe de estrategia editorial", "PDF · Julio de 2023 a junio de 2025", "docs/Informe Metricas Instagram Junio 2023 - Julio 2025.pdf"),
            ("Notas y entrevistas", "Selección de textos propios", "escritos"),
            ("Sitio de Cuchá", "Medio digital de Córdoba", "https://cucha.com.ar/"),
            ("Instagram de Cuchá", "Publicaciones y videos", "https://www.instagram.com/cucha.cba/"),
        ],
    },
    "comunicacion-publica": {
        "nombre": "Comunicación pública",
        "area": "Planificación institucional",
        "imagen": "instituciones",
        "resumen": "Del seguimiento de la agenda de medios a los informes que orientan el trabajo de un equipo de comunicación.",
        "rol": "Equipo de comunicación",
        "periodo": "Desde 2026",
        "titulo": "¿Qué lugar ocupa una institución en la noticia?",
        "intro": "En el Ministerio de Vinculación y Gestión Institucional de la Provincia de Córdoba trabajo con equipos que conocen cada programa de primera mano. Verifico antecedentes, preparo contenidos y analizo cómo los medios retoman esos temas.",
        "metodo": "Para el seguimiento de prensa, registro el medio, la fecha, el enlace y el lugar que ocupa la voz institucional. Vuelvo a la nota original antes de clasificarla y separo las republicaciones. Una búsqueda por nombre también encuentra resultados que quedan fuera del informe.",
        "lectura": "Una entrevista y una mención al pasar suman una aparición cada una. La primera permite explicar una política y responder preguntas. La segunda puede limitarse a una línea en una crónica. Distinguirlas cambia la lectura de la cobertura.",
        "decision": "En la síntesis para el equipo señalo qué temas llegaron a la agenda, qué preguntas se repiten y dónde falta información. A partir de esa lectura se puede preparar una respuesta, ampliar una nota o proponer una entrevista.",
        "recursos": [
            ("Buscador de menciones", "Prototipo personal de monitoreo web", "menciones"),
            ("Balance de una campaña digital", "Caso anterior · 2024 a 2025", BALANCE),
        ],
    },
    "menciones": {
        "nombre": "Buscador de menciones",
        "area": "Monitoreo de medios",
        "imagen": "menciones",
        "resumen": "Un prototipo para encontrar menciones en la web y explorar las palabras que aparecen junto a ellas.",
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

PUBLICACIONES = [
    ("Espacio público y comunicación comunitaria", "2022 · Capítulo en Reivindicar el cambio. Con Nidia Abatedaga y María de los Ángeles Ordoñez.", "https://www.alaic.org/wp-content/uploads/2022/09/reivindicar_el_cambio-GT8-ALAIC-2022-1.pdf#page=345"),
    ("Procesos de subjetivación y carácter de la conflictividad laboral en trabajadores de medios masivos de difusión", "2021 · Ponencia con Nidia Abatedaga. Jornadas de Sociología, UNCUYO.", "https://bdigital.uncuyo.edu.ar/ficha/17036"),
    ("Comunicación y trabajo en el espacio público", "Investigación colectiva sobre prácticas comunicativas e identidades laborales en organizaciones autogestionadas. UNC.", "https://repositoriosdigitales.mincyt.gob.ar/vufind/Record/RDUUNC_7fb375eb57532efc5955b4df0f874be2"),
    ("De la resistencia a la autoexplotación laboral", "2020 · Capítulo con Nidia Abatedaga en La producción colectiva y sus dilemas, pp. 34 a 43.", ""),
    ("Pablo Trapero: la calle en el cine", "2014 · Toma Uno, n.º 3. Con Cristóbal Pécora y Juan José Ronco Rampulla.", "https://revistas.unc.edu.ar/index.php/toma1/article/download/9300/10022"),
]

NOTAS = [
    ("¿Cuáles son los medios más consumidos por los cordobeses?", "Consumos culturales", "Qué lugar ocupan la radio, la televisión y las plataformas en la vida cotidiana de la ciudad.", "cuales-son-los-medios-mas-consumidos-por-los-cordobeses"),
    ("A corazón abierto", "Entrevista", "Una conversación con la fotógrafa Julieta Cementerio sobre las cicatrices y las historias que cuentan los cuerpos.", "a-corazon-abierto-entrevista-a-la-fotografa-julieta-cementerio"),
    ("Soberanía caminada", "Memoria", "María la Grande y el Gaucho Rivero, dos presencias en la historia de Malvinas.", "soberania-caminada-maria-la-grande-y-el-gaucho-rivero-dos-presencias-clave-en-la-historia-de-malvinas"),
    ("La televisión, un medio vigente entre los cordobeses", "Audiencias", "Un recorrido por los hábitos de quienes siguen mirando televisión y también se informan en redes.", "la-television-un-medio-vigente-entre-los-cordobeses"),
]

VIDEOS = [
    ("TikTok · 01", "https://www.tiktok.com/@cucha.cordoba/video/7534335335875071238"),
    ("TikTok · 02", "https://www.tiktok.com/@cucha.cordoba/video/7498928102798658821"),
    ("Instagram · 01", "https://www.instagram.com/cucha.cba/reel/DJrCWrou7J1/"),
    ("Instagram · 02", "https://www.instagram.com/cucha.cba/reel/DLLepydPZ46/"),
]

EXPERIENCIA = [
    ("2026 – presente", "Gobierno de la Provincia de Córdoba", "Comunicación · Ministerio de Vinculación y Gestión Institucional", "Monitoreo de medios e informes de cobertura. Planificación de la comunicación con áreas de gobierno y redacción de materiales de prensa."),
    ("2022 – presente", "Cuchá", "Cofundador y editor", "Planificación editorial, entrevistas y edición. Análisis de 94 publicaciones del segundo trimestre de 2025 en comparación con los siete trimestres previos."),
    ("2024 – 2025", "Legislatura de la Provincia de Córdoba", "Asesor técnico en comunicación", "Asesoramiento en comunicación política y estrategia digital. Seguimiento de publicaciones y elaboración de informes de rendimiento."),
    ("2017 – presente", "Universidad Nacional de Córdoba", "Docente · Facultad de Ciencias de la Comunicación", "Teorías Sociológicas I y II. Coordinación de grupos, investigación y evaluación de trabajos finales de grado."),
    ("Desde 2015", "Enseñanza secundaria en Córdoba", "Docente de Comunicación y Ciencias Sociales", "Clases y proyectos sobre medios, cultura digital, sociología y comunicación de la ciencia."),
]
