# Santiago Bonacci · Comunicación y estrategia

Portfolio en español de Argentina. Flask y Jinja renderizan las páginas en el servidor. La navegación, los casos y el CV funcionan sin JavaScript. El menú compacto se activa cuando el navegador admite JavaScript.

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

- En `contenido.py` se editan los trabajos, el contacto y la experiencia. El índice de portada calcula las cantidades y lleva a cada sección. Los trabajos completos se abren desde la portada y desde las páginas por área.
- En **Estrategia** (`/trabajos`), la tupla `DESTACADOS` determina los casos principales. Cada caso tiene un identificador estable que también define su dirección. Los informes y ejercicios de formación van en secciones separadas.
- En **Periodismo** (`/escritos`), agregá las notas de Cuchá a `NOTAS` con género, fecha, título, enlace y una explicación del trabajo periodístico.
- En **Audiovisuales** (`/producciones`), `PRODUCCIONES` agrupa los videos por equipo. Cargá el identificador del reel y, si hay una cifra relevada, escribila en `vistas` sin la palabra "reproducciones". Si falta el dato, usá `None`. La portada muestra todas las piezas. Usá `en_caso: True` para destacar una también en el caso relacionado. Los afiches son motivos geométricos de `templates/componentes/afiche.html`.
- En **Investigación** (`/articulos`), agregá a `PUBLICACIONES` el tipo, año, título, aporte, crédito, enlace y acción de lectura de cada trabajo académico. Si la referencia es extensa, reservá `titulo_completo` para la página de detalle y usá `titulo` para la portada.
- Las plantillas de `templates/` contienen la presentación y los textos de las secciones. Las páginas individuales de proyecto comparten `caso.html`.
- El gráfico de Cuchá usa los promedios de alcance por formato del informe del segundo trimestre de 2025. Al cambiar el período, revisá los valores, la escala, el texto y la fuente.
- Al actualizar la experiencia, abrí `/cv` en Chromium y guardá la impresión como `static/docs/Santiago_Bonacci_CV.pdf` en A4, a escala 100 %, sin encabezados ni pies del navegador. Revisá que siga entrando en una página y que funcionen los enlaces.
- La portada compartida en redes se guarda en `static/editorial/portfolio.jpg` (1200 × 630). Si cambia la presentación, actualizá también esa imagen.

## Diseño y recursos

La paleta y la tipografía se definen al comienzo de `static/style.css`. La lámina geométrica y el monograma son SVG. Las tres ilustraciones de proyectos son fotomontajes generados con IA para el sitio. Ilustran los temas y no documentan hechos ni edificios específicos. La fotografía de perfil, los logotipos, los certificados y los materiales de trabajo provienen del portfolio anterior.

Space Grotesk, DM Sans y DM Mono se sirven localmente en formato WOFF2. Las licencias SIL Open Font License están en `static/fonts/`.

## Alojamiento

Se conserva el punto de entrada WSGI `from app import app as application` y las direcciones del sitio previo. El dominio de referencia es [sbonacci.pythonanywhere.com](https://sbonacci.pythonanywhere.com/). GitHub y el alojamiento tienen ciclos independientes. Para actualizar PythonAnywhere hay que sincronizar los archivos y las dependencias en el entorno configurado para la aplicación, y recargarla desde Web.

Google Analytics se carga solo en el dominio de producción. La variable de entorno `GA4_ID` permite cambiar el identificador o desactivarlo con una cadena vacía.
