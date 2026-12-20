"""Comprobaciones de navegación y contenidos con el cliente de Flask."""

from html.parser import HTMLParser
import unittest

from app import app
from contenido import (
    AREAS, BALANCE, CV, DESTACADOS, NOTAS, PAGINAS, PRODUCCIONES, PUBLICACIONES,
)


class Documento(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.enlaces = set()
        self.identificadores = []
        self.titulos = 0
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        atributos = dict(attrs)
        if "id" in atributos:
            self.identificadores.append(atributos["id"])
        if tag == "h1":
            self.titulos += 1
        if tag == "a":
            self.enlaces.add(atributos["href"])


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
        self.assertEqual(destinos, rutas)

    def test_enlaces_anteriores(self):
        for ruta in ("trabajos", "sintesis", "cucha", "articulos", "sobre_mi",
                     "cv", "contacto", BALANCE):
            self.assertEqual(self.client.get("/" + ruta).status_code, 200)

    def test_producciones(self):
        pagina = self.client.get("/producciones").text
        portada = self.client.get("/").text
        enlaces = Documento(pagina).enlaces
        reels = []
        con_cifra = 0
        for slug, grupo in PRODUCCIONES.items():
            caso = Documento(self.client.get("/" + slug).text)
            self.assertIn("/producciones#" + slug, caso.enlaces)
            for pieza in grupo["piezas"]:
                url = f'https://www.instagram.com/{grupo["cuenta"]}/reel/{pieza["reel"]}/'
                self.assertIn(url, enlaces)
                self.assertEqual(pagina.count(url), 1)
                self.assertEqual(portada.count(url), 1)
                if pieza.get("en_caso"):
                    self.assertIn(url, caso.enlaces)
                reels.append(url)
                if pieza["vistas"]:
                    con_cifra += 1
                    self.assertIn(pieza["vistas"] + " reproducciones", pagina)
        self.assertEqual(len(reels), len(set(reels)))
        self.assertEqual(pagina.count(" reproducciones</small>"), con_cifra)
        self.assertEqual(len(reels), AREAS["producciones"][2])

    def test_indice_de_trabajos(self):
        portada = self.client.get("/").text
        enlaces = Documento(portada).enlaces
        for ruta, (ancla, titulo, cantidad, unidad) in AREAS.items():
            with self.subTest(area=titulo):
                self.assertIn("#" + ancla, enlaces)
                self.assertIn("/" + ruta, enlaces)
                self.assertIn(f"{cantidad} {unidad}", portada)
        for caso in DESTACADOS:
            self.assertIn("/" + caso, enlaces)

    def test_periodismo_e_investigacion(self):
        portada = self.client.get("/").text
        notas = self.client.get("/escritos").text
        obras = self.client.get("/articulos").text
        videos = Documento(self.client.get("/producciones").text)
        for nota in NOTAS:
            with self.subTest(nota=nota["titulo"]):
                self.assertEqual(portada.count(nota["url"]), 1)
                self.assertIn(nota["url"], notas)
                self.assertIn(nota["aporte"], notas)
                self.assertNotIn(nota["url"], obras)
                self.assertNotIn(nota["url"], videos.enlaces)
        for obra in PUBLICACIONES:
            with self.subTest(obra=obra["titulo"]):
                self.assertEqual(portada.count(obra["enlace"]), 1)
                self.assertIn(obra["enlace"], obras)
                self.assertIn(obra["credito"], obras)
                self.assertIn(obra["tipo"], obras)
                self.assertNotIn(obra["enlace"], notas)
                self.assertNotIn(obra["enlace"], videos.enlaces)

    def test_cv(self):
        path = "/static/" + CV
        for url in ("/", "/sobre_mi", "/cv"):
            self.assertIn(path, Documento(self.client.get(url).text).enlaces)
        with self.client.get(path) as respuesta:
            self.assertEqual(respuesta.mimetype, "application/pdf")
            self.assertTrue(respuesta.data.startswith(b"%PDF"))

    def test_404(self):
        respuesta = self.client.get("/no-existe")
        self.assertEqual(respuesta.status_code, 404)
        self.assertIn("/", Documento(respuesta.text).enlaces)


if __name__ == "__main__":
    unittest.main()
