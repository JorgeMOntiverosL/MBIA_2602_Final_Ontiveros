from inferencia import predecir_texto, predecir_imagen

RESPUESTAS = {
    "horarios": "Nuestro horario de servicio es de 8am a 6pm de lunes a viernes.",
    "facturacion": ("Para cualquier pregunta de tu factura, busca directamente al "
                    "departamento de Facturación al 81 8030 XXXX o a facturacion@xxx.com"),
    "ubicacion": "Estamos ubicados en el Parque Industrial Landus en Santa Catarina, NL",
    "catalogo": ("Manejamos pollo, res y salmón. "
                 "Adjunta una foto del producto que te interese y te digo qué es."),
}

def coordinar(texto, imagen, umbral):
    r = {}
    if texto.strip():
        r["intencion"] = predecir_texto(texto)
    if imagen is not None:
        clase, confianza = predecir_imagen(imagen)
        r.update(clase=clase, confianza=confianza)
        if confianza < umbral:
            r["respuesta"] = ("No tengo suficiente certeza para clasificar la imagen. "
                              "Prueba con otra foto.")
            return r
    if "clase" in r:
        r["respuesta"] = ("Producto probable: " + r["clase"]
                          + ". Verifica con tu ejecutivo de ventas.")
        if r.get("intencion") == "catalogo":
            r["respuesta"] += " ¿Quieres que te hagamos una cotizacion?"
    else:
        r["respuesta"] = RESPUESTAS.get(r.get("intencion"),
                                        "Describe tu consulta con mayor detalle.")
    return r
