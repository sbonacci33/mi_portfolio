"""Portfolio de Santiago Bonacci. Las rutas previas permanecen disponibles."""

import os

from flask import Flask, abort, render_template, request, url_for

import contenido as sitio

app = Flask(__name__)
app.config["GA4_ID"] = os.environ.get("GA4_ID", "G-N8V35DFP2X")


@app.context_processor
def globales():
    # Evitar registrar pruebas locales y vistas previas en la cuenta de producción.
    dominio = request.host.partition(":")[0]
    return {
        "sitio": sitio,
        "ga_id": app.config["GA4_ID"] if dominio == "sbonacci.pythonanywhere.com" else None,
    }


@app.template_global()
def enlace(destino):
    if destino.startswith(("https://", "mailto:")):
        return destino
    if destino in (sitio.MENSUAL, sitio.CV, sitio.PDF_BALANCE, sitio.AGENDA, sitio.COMENTARIOS):
        return url_for("static", filename=destino, v="5")
    if destino.startswith(("docs/", "assets/", "editorial/")):
        return url_for("static", filename=destino)
    if destino == "inicio":
        return url_for("index")
    slug, _, ancla = destino.partition("#")
    return url_for("pagina", slug=slug, _anchor=ancla or None)


def vista(slug):
    if slug not in sitio.PAGINAS:
        abort(404)
    titulo, descripcion, seccion = sitio.PAGINAS[slug]
    plantilla = "balance" if slug == sitio.BALANCE else slug
    return render_template(
        plantilla + ".html",
        titulo=titulo,
        descripcion=descripcion,
        seccion=seccion,
        slug=slug,
    )


@app.get("/")
def index():
    return vista("inicio")


@app.get("/<path:slug>")
def pagina(slug):
    if slug == "inicio":
        abort(404)
    return vista(slug)


@app.errorhandler(404)
def not_found(_):
    return render_template(
        "404.html", titulo="Página no encontrada", descripcion="Página no encontrada", seccion=""
    ), 404


if __name__ == "__main__":
    app.run()
