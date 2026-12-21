"""Pruebas de navegación, separación de contenidos y descargas de la web."""

from html.parser import HTMLParser
import unittest
from unittest.mock import patch
from urllib.parse import unquote, urlsplit

from app import app
from contenido import (
    AGENDA, BALANCE, COMENTARIOS, CUCHA_IG, CUCHA_WEB, CV, DESTACADOS,
    HISTORICO, INFORMES, MENSUAL, NOTAS, PAGINAS, SINTESIS,
    PDF_BALANCE, PRODUCCIONES, PUBLICACIONES, TRIMESTRAL,
)


class Documento(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.enlaces = []
        self.descargas = set()
        self.identificadores = []
        self.titulos = 0
        self.texto = []
        self.feed(html)

    def handle_data(self, data):
        self.texto.append(data)

    def handle_starttag(self, tag, attrs):
        atributos = dict(attrs)
        if "id" in atributos:
            self.identificadores.append(atributos["id"])
        if tag == "h1":
            self.titulos += 1
        if tag == "a":
            self.enlaces.append(atributos["href"])
            if "download" in atributos:
                self.descargas.add(unquote(urlsplit(atributos["href"]).path))


class Portfolio(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_vistas_y_navegacion(self):
        rutas = {"/" if slug == "inicio" else "/" + slug for slug in PAGINAS}
        destinos = set()
        for ruta in rutas:
            with self.subTest(ruta=ruta):
                respuesta = self.client.get(ruta)
                self.assertEqual(respuesta.status_code, 200)
                documento = Documento(respuesta.text)
                self.assertEqual(documento.titulos, 1)
                ids = documento.identificadores
                self.assertEqual(len(ids), len(set(ids)))
                self.assertNotIn("googletagmanager.com", respuesta.text)
                self.assertNotRegex(" ".join(documento.texto).lower(), r"\bcasos?\b")
                for href in documento.enlaces:
                    self.assertTrue(href)
                    if href.startswith("#"):
                        self.assertIn(href[1:], ids)
                    elif not href.startswith(("https://", "mailto:", "/static/")):
                        destino, _, ancla = href.partition("#")
                        self.assertIn(destino, rutas)
                        if ancla:
                            pagina = Documento(self.client.get(destino).text)
                            self.assertIn(ancla, pagina.identificadores)
                        destinos.add(destino)
        # Los enlaces de archivo se conservan para marcadores externos.
        self.assertEqual(destinos | {"/escritos", "/producciones"}, rutas)

    def test_enlaces_anteriores(self):
        for ruta in ("trabajos", "sintesis", "cucha", "articulos", "sobre_mi",
                     "cv", "contacto", "producciones", "escritos", "menciones", BALANCE):
            self.assertEqual(self.client.get("/" + ruta).status_code, 200)

    def test_portada(self):
        html = self.client.get("/").text
        self.assertNotIn('class="directory"', html)
        self.assertNotIn("Estrategia y análisis", html)
        self.assertNotIn("Comparé 94 publicaciones", html)
        self.assertEqual(html.count('class="project"'), 3)
        for ruta in DESTACADOS:
            self.assertIn(f'class="project" href="/{ruta}"', html)
        self.assertIn("Investigación y docencia", html)
        self.assertNotIn('class="reel"', html)

    def test_audiovisuales_por_equipo(self):
        archivo = self.client.get("/producciones").text
        urls = set()
        for slug, grupo in PRODUCCIONES.items():
            pagina = self.client.get("/" + slug).text
            for pieza in grupo["piezas"]:
                url = f'https://www.instagram.com/{grupo["cuenta"]}/reel/{pieza["reel"]}/'
                self.assertNotIn(url, urls)
                urls.add(url)
                self.assertEqual(pagina.count(url), 1)
                self.assertEqual(archivo.count(url), 1)
                if pieza["vistas"]:
                    self.assertIn(pieza["vistas"] + " reproducciones", pagina)
        self.assertGreaterEqual(len(urls), 9)

    def test_comunicacion_publica(self):
        html = self.client.get("/comunicacion-publica").text
        for texto in ("Ministerio de Vinculación", "Legislatura de Córdoba",
                      "Campaña legislativa", "Buscador de menciones", "Balance de campaña"):
            self.assertLess(html.index(texto), html.index('id="videos"'))
        self.assertIn("/" + BALANCE, Documento(html).enlaces)
        self.assertIn("/menciones", Documento(html).enlaces)

    def test_editorial_e_investigacion(self):
        notas = self.client.get("/cucha").text
        obras = self.client.get("/articulos").text
        self.assertIn("Cofundador", notas)
        self.assertIn(CUCHA_WEB, notas)
        self.assertIn(CUCHA_IG, notas)
        self.assertIn("Seguimientos registrados", notas)
        self.assertLess(obras.index('id="en-curso"'), obras.index('id="publicaciones"'))
        for nota in NOTAS:
            self.assertIn(nota["url"], notas)
            self.assertIn(nota["aporte"], notas)
            self.assertNotIn(nota["url"], obras)
        for obra in PUBLICACIONES:
            self.assertIn(obra["enlace"], obras)
            self.assertIn(obra["credito"], obras)
            self.assertNotIn(obra["enlace"], notas)

    def test_informes_y_cv(self):
        for archivo, rutas in [(CV, ("/", "/sobre_mi", "/cv")),
                               (MENSUAL, ("/", "/trabajos")),
                               (AGENDA, ("/", "/trabajos")),
                               (COMENTARIOS, ("/", "/trabajos")),
                               (PDF_BALANCE, ("/" + BALANCE,))]:
            for ruta in rutas:
                pagina = Documento(self.client.get(ruta).text)
                self.assertIn("/static/" + archivo, pagina.descargas)
        for archivo in (MENSUAL, PDF_BALANCE, CV, TRIMESTRAL, AGENDA, COMENTARIOS):
            with self.client.get("/static/" + archivo) as respuesta:
                self.assertEqual(respuesta.mimetype, "application/pdf")
                self.assertTrue(respuesta.data.startswith(b"%PDF"))

    def test_muestras_y_acceso_directo(self):
        portada = Documento(self.client.get("/").text)
        detalle = self.client.get("/trabajos").text
        for slug, ficha in INFORMES.items():
            ruta = "/trabajos#" + slug
            self.assertIn(ruta, portada.enlaces)
            self.assertIn(ficha["titulo"], detalle)
            self.assertIn(ficha["periodo"], detalle)
            self.assertIn("/static/" + ficha["archivo"], portada.descargas)
        for frase in ("Cada semana", "equipo de comunicación", "1.186 notas", "144 medios",
                      "1.251 comentarios", "70 publicaciones", "datos ilustrativos"):
            self.assertIn(frase, detalle)
        for destino in ("agenda", "comentarios", "mensual"):
            self.assertIn("/trabajos#" + destino,
                          Documento(self.client.get("/comunicacion-publica").text).enlaces)

    def test_muestras_fechadas_y_modelo(self):
        html = self.client.get("/trabajos").text
        self.assertIn("solo extractos", html)
        for slug, ficha in INFORMES.items():
            with self.subTest(slug=slug):
                seccion = html.split(f'id="{slug}"', 1)[1].split("</section>", 1)[0]
                if slug == "mensual":
                    rotulo = "Modelo con datos ilustrativos"
                    self.assertNotIn("Muestra del", seccion)
                    self.assertIn("Período de ejemplo", seccion)
                else:
                    rotulo = "Muestra del 20 de diciembre de 2026"
                    self.assertIn("Período analizado", seccion)
                orden = [ficha["texto"], rotulo, ficha["ejemplo"], ficha["periodo"]]
                posiciones = [seccion.index(texto) for texto in orden]
                self.assertEqual(posiciones, sorted(posiciones))
                for ruta in ("/", "/sintesis", "/comunicacion-publica"):
                    self.assertIn(rotulo, self.client.get(ruta).text)

    def test_aviso_y_enlace_del_sitio_de_analisis(self):
        aviso = "Estoy preparando un sitio"
        with patch("contenido.SITIO_ANALISIS", None):
            html = self.client.get("/trabajos").text
            self.assertIn(aviso, html)
            self.assertNotIn("Ver los informes completos", html)
        url = "https://example.org/informes"
        with patch("contenido.SITIO_ANALISIS", url):
            html = self.client.get("/trabajos").text
            self.assertNotIn(aviso, html)
            self.assertIn(url, Documento(html).enlaces)
            self.assertIn("Ver los informes completos", html)

    def test_recorrido_academico_y_trabajo_editorial(self):
        doc = Documento(self.client.get("/articulos").text)
        ids = ["en-curso", "docencia", "equipos", "publicaciones"]
        self.assertEqual([i for i in doc.identificadores if i in ids], ids)
        self.assertEqual([u[1:] for u in doc.enlaces if u[1:] in ids], ids)
        for tema in ("Doctorado en Estudios Sociales", "Teorías Sociológicas",
                     "Tramas narrativas", "Proyectos anteriores", "Producciones académicas"):
            self.assertIn(tema, " ".join(doc.texto))
        intro = self.client.get("/cucha").text.split('<header class="title">')[1].split("</header>")[0]
        for tarea in ("cofundé", "Escribo y edito", "entrevistas", "produzco"):
            self.assertIn(tarea, intro)

    def test_formacion_y_portal(self):
        for ruta in ("/", "/trabajos", "/sobre_mi"):
            pagina = Documento(self.client.get(ruta).text)
            self.assertIn("/sintesis", pagina.enlaces)
            self.assertIn("Sobre mí", " ".join(pagina.texto))
        perfil = self.client.get("/sobre_mi").text
        for termino in ("Mundos E", "Coderhouse", "Comunicación Social",
                        "Doctorado", "Ministerio", "Cuchá", "UNC", "SQL"):
            self.assertIn(termino, perfil)
        self.assertEqual(perfil.count('aria-label="Ver certificado de '), 4)
        portal = Documento(self.client.get("/sintesis").text)
        self.assertIn(SINTESIS, portal.enlaces)
        self.assertIn("consulta", portal.identificadores)
        urls = {unquote(urlsplit(url).path) for url in portal.enlaces}
        for pdf in (AGENDA, COMENTARIOS, MENSUAL, TRIMESTRAL, PDF_BALANCE):
            self.assertIn("/static/" + pdf, urls)

    def test_audiencias_cucha(self):
        pagina = self.client.get("/cucha").text
        self.assertIn("informes periódicos", pagina)
        self.assertIn("Muestras", pagina)
        for dato in ("40 mil", "Diciembre de 2026", "Cifra aproximada", "Abril a junio de 2025",
                     "Junio de 2023 a julio de 2025", "Primer trimestre de 2025", "último de 2024"):
            self.assertIn(dato, pagina)
        self.assertIn("40 mil seguidores", self.client.get("/").text)
        self.assertLess(pagina.index("40 mil"), pagina.index("+140 %"))
        urls = {unquote(urlsplit(url).path) for url in Documento(pagina).enlaces}
        for pdf in (TRIMESTRAL, HISTORICO):
            self.assertIn("/static/" + pdf, urls)

    def test_404(self):
        respuesta = self.client.get("/no-existe")
        self.assertEqual(respuesta.status_code, 404)
        self.assertIn("/", Documento(respuesta.text).enlaces)


if __name__ == "__main__":
    unittest.main()
