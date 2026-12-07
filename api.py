import os, logging, time, hmac
from flask import Flask, request, jsonify
from PIL import UnidentifiedImageError
from agente import coordinar

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024
logging.basicConfig(level=logging.INFO)

@app.get("/salud")
def salud():
    return jsonify(estado="ok")

@app.post("/predecir")
def predecir():
    clave = os.environ.get("API_TOKEN", "")
    if not clave or not hmac.compare_digest(
            request.headers.get("X-API-Key", ""), clave):
        return jsonify(error="No autorizado"), 401
    t = time.perf_counter()
    texto = request.form.get("texto", "").strip()
    img = request.files.get("imagen")
    if not texto and not img:
        return jsonify(error="Falta una entrada"), 400
    try:
        r = coordinar(texto, img, float(os.environ["UMBRAL"]))
        app.logger.info("Inferencia %.3fs", time.perf_counter()-t)
        return jsonify(r)
    except (UnidentifiedImageError, OSError):
        return jsonify(error="Imagen invalida"), 400
    except Exception:
        app.logger.exception("Error de inferencia")
        return jsonify(error="Servicio no disponible"), 500

@app.errorhandler(413)
def demasiado_grande(e):
    return jsonify(error="Archivo demasiado grande"), 413
