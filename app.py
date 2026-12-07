import streamlit as st
import requests

st.title("Asistente de servicio a cliente")
st.caption("Orientación inicial para clientes; verifica el resultado con tu ejecutivo.")
texto = st.text_input("Escribe tu consulta")
img = st.file_uploader("Adjunta una foto", type=["jpg","jpeg","png"])
if img:
    st.image(img, width=250)
if st.button("Analizar"):
    if not texto.strip() and img is None:
        st.warning("Escribe una consulta o adjunta una foto.")
    elif img and img.size > 4 * 1024 * 1024:
        st.warning("Usa una imagen menor de 4 MB.")
    else:
        archivos = {"imagen": (img.name, img.getvalue(), img.type)} \
            if img else None
        try:
            with st.spinner("Analizando..."):
                r = requests.post(st.secrets["API_URL"] + "/predecir",
                    data={"texto": texto}, files=archivos,
                    headers={"X-API-Key": st.secrets["API_TOKEN"]},
                    timeout=30)
                r.raise_for_status()
                d = r.json()
            st.success(d["respuesta"])
            if "intencion" in d: st.write(d["intencion"])
            if "clase" in d: st.write(d["clase"], d["confianza"])
        except (requests.RequestException, ValueError, KeyError):
            st.error("No se pudo analizar. Verifica la entrada o API.")
