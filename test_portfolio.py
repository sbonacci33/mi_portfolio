"""Comprobaciones de navegación y contenidos con el cliente de Flask."""

from html.parser import HTMLParser
import unittest

from app import app
from contenido import BALANCE, CV, PAGINAS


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
                        self.assertIn(href, rutas)
                        destinos.add(href)
        self.assertEqual(destinos, rutas)

    def test_enlaces_anteriores(self):
        for ruta in ("trabajos", "sintesis", "cucha", "articulos", "sobre_mi",
                     "cv", "contacto", BALANCE):
            self.assertEqual(self.client.get("/" + ruta).status_code, 200)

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
