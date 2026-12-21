# Santiago Bonacci · Comunicación social y análisis de audiencias

Portfolio en español de Argentina. Flask y Jinja renderizan las páginas en el servidor. La navegación, los informes y el CV funcionan sin JavaScript. El menú compacto se activa cuando el navegador admite JavaScript.

## Desarrollo local

Usá Python 3.10 o posterior y ejecutá estos comandos desde la raíz del proyecto.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest -v
python -m flask --app app run
```

En Windows se puede activar el entorno con `.venv\Scripts\Activate.ps1` desde PowerShell. Abrí [la portada local](http://127.0.0.1:5000/).

## Actualizar el sitio

- La portada presenta tres áreas de trabajo, informes descargables, dos herramientas de análisis de datos y la actividad universitaria. En `contenido.py` se editan la navegación, los tres accesos de `DESTACADOS`, los enlaces y la experiencia.
- En **Cuchá** (`/cucha`), la lista `NOTAS` contiene las notas y entrevistas. `PRODUCCIONES` reúne las piezas audiovisuales de cada equipo y su cifra de reproducciones cuando está disponible. Las ilustraciones se definen en `templates/componentes/afiche.html`.
- La cifra aproximada de seguidores de Instagram proviene del cofundador. Se actualiza en `CUCHA_SEGUIDORES` y `CUCHA_CORTE`, independientemente de las comparaciones históricas y de la fecha de cada PDF.
- El bloque de audiencias usa la hoja DATASET de `ProyectoFinal_Bonacci_Santiago.xlsx`. Filtra los reels de octubre a diciembre de 2024 y de enero a marzo de 2025. Los dos grupos suman 298.013 y 715.939 vistas para 11 y 19 piezas. Los seguimientos con dato suman 1.879 y 3.269. Falta una observación en cada período. La variación de cada indicador se redondea al entero más cercano.
- En **Comunicación pública** (`/comunicacion-publica`) se presentan las experiencias, luego los análisis y por último las colaboraciones audiovisuales del Ministerio. Las rutas `/escritos` y `/producciones` mantienen disponibles los archivos enlazados desde versiones anteriores.
- En **Informes** (`/trabajos`), las fichas de `INFORMES` se comparten con la portada y el buscador. El campo `texto` describe la tarea habitual y `ejemplo` presenta un extracto concreto. La fecha de cada informe (`edicion`) se distingue del intervalo analizado (`periodo`). Con `edicion=None` se presenta un modelo con datos ilustrativos. El informe de agenda se elabora semanalmente y la muestra de diciembre cubre del 6 al 18. Cuando se publique el sitio de análisis, asigná su URL completa a `SITIO_ANALISIS` en `contenido.py` para reemplazar el aviso por el enlace. Para cambiar un PDF, renová las dos imágenes de muestra y la versión del archivo en `app.py`. Revisá antes los metadatos, las referencias a clientes y los enlaces a fuentes internas.
- **Síntesis Estratégica** (`/sintesis`) enlaza al portal original y ofrece una demostración local de búsqueda por texto. Las fichas siguen siendo accesibles sin JavaScript. Los cuatro certificados, la formación y los ejercicios en datos están en `/sobre_mi#datos`.
- En **Investigación y docencia** (`/articulos`) el recorrido comienza con la formación doctoral y sigue con el aula, los equipos de investigación y las producciones académicas de `PUBLICACIONES` con título, año, autoría y referencia.
- Al actualizar la experiencia, abrí `/cv` en Chromium y guardá la impresión como `static/docs/Santiago_Bonacci_CV.pdf` en A4, a escala 100 %, sin encabezados ni pies del navegador. Revisá que siga entrando en una página y que funcionen los enlaces.
- La portada compartida en redes se guarda en `static/editorial/portfolio.jpg` (1200 × 630). Si cambia la presentación, actualizá también esa imagen.

## Diseño y recursos

La paleta y la tipografía se definen al comienzo de `static/style.css`. La lámina geométrica y el monograma son SVG. Las tres ilustraciones de proyectos son fotomontajes generados con IA para el sitio. Ilustran los temas y no documentan hechos ni edificios específicos. La fotografía de perfil, los logotipos, los certificados y los materiales de trabajo provienen del portfolio anterior.

Space Grotesk, DM Sans y DM Mono se sirven localmente en formato WOFF2. Las licencias SIL Open Font License están en `static/fonts/`.

## Alojamiento

Se conserva el punto de entrada WSGI `from app import app as application` y las direcciones del sitio previo. El dominio de referencia es [sbonacci.pythonanywhere.com](https://sbonacci.pythonanywhere.com/). GitHub y el alojamiento tienen ciclos independientes. Para actualizar PythonAnywhere hay que sincronizar los archivos y las dependencias en el entorno configurado para la aplicación, y recargarla desde Web.

Google Analytics se carga solo en el dominio de producción. La variable de entorno `GA4_ID` permite cambiar el identificador o desactivarlo con una cadena vacía.
