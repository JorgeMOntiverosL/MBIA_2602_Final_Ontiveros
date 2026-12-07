import joblib, json, numpy as np, pandas as pd
from pathlib import Path
from PIL import Image
from tensorflow import keras
import preprocesamiento  # necesario para deserializar el pipeline de texto

BASE = Path(__file__).resolve().parent
texto_modelo = joblib.load(BASE / "modelos/pipeline.joblib")
vision = keras.models.load_model(BASE / "modelos/vision.keras")
clases = json.loads((BASE / "clases.json").read_text(encoding="utf-8"))

def predecir_texto(texto):
    return str(texto_modelo.predict(pd.Series([texto]))[0])

def predecir_imagen(archivo):
    with Image.open(archivo) as im:
        im = im.convert("RGB").resize((224, 224))
        lote = np.asarray(im, dtype=np.float32)[None, ...]
    p = vision.predict(lote, verbose=0)[0]
    i = int(np.argmax(p))
    return clases[i], float(p[i])
