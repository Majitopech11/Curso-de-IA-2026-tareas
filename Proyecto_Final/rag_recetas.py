import json
import re
import unicodedata
from pathlib import Path
import pandas as pd
import streamlit as st

RUTA_JSON = Path(__file__).resolve().parent / "recetas_postres.json"


def _normalizar(texto: str) -> str:
    texto = unicodedata.normalize("NFD", str(texto).lower())
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn")
    return texto


def _variantes_palabra(palabra: str) -> set[str]:
    variantes = {palabra}
    if len(palabra) > 3 and palabra.endswith("es"):
        variantes.add(palabra[:-2])
    elif len(palabra) > 2 and palabra.endswith("s"):
        variantes.add(palabra[:-1])
    else:
        variantes.add(palabra + "s")
        variantes.add(palabra + "es")
    return variantes


@st.cache_data
def cargar_recetas(ruta_json: str = str(RUTA_JSON)) -> pd.DataFrame:
    with open(ruta_json, "r", encoding="utf-8") as f:
        datos = json.load(f)
    df = pd.DataFrame(datos)
    if df.empty:
        return pd.DataFrame(
            columns=[
                "nombre",
                "categoria",
                "tipo_postre",
                "sabor",
                "tiempo_minutos",
                "ingredientes",
                "preparacion",
                "texto_titulo_sabor",
                "texto_busqueda",
            ]
        )
    df["texto_titulo_sabor"] = (
        df["nombre"].fillna("").astype(str)
        + " "
        + df["tipo_postre"].fillna("").astype(str)
        + " "
        + df["sabor"].fillna("").astype(str)
    ).apply(_normalizar)
    df["texto_busqueda"] = (
        df["nombre"].fillna("").astype(str)
        + " "
        + df["tipo_postre"].fillna("").astype(str)
        + " "
        + df["sabor"].fillna("").astype(str)
        + " "
        + df["ingredientes"].fillna("").astype(str)
        + " "
        + df["preparacion"].fillna("").astype(str)
    ).apply(_normalizar)
    return df


def busca_contexto(prompt: str, top_k: int = 10) -> str:
    df = cargar_recetas()
    palabras = [p for p in re.findall(r"[a-z0-9]+", _normalizar(prompt)) if len(p) > 2]

    if not palabras:
        st.session_state.contexto_rag = ""
        return ""

    puntajes = []
    for idx, fila in df.iterrows():
        cuerpo = fila["texto_busqueda"]
        titulo_sabor = fila["texto_titulo_sabor"]
        score = 0
        for p in palabras:
            vars_p = _variantes_palabra(p)
            if any(v in cuerpo for v in vars_p):
                score += 1
            if any(v in titulo_sabor for v in vars_p):
                score += 2
        if score > 0:
            puntajes.append((score, idx, fila))

    puntajes.sort(key=lambda item: (-item[0], item[1]))
    seleccionadas = [item[2] for item in puntajes[:top_k]]

    bloques = []
    for r in seleccionadas:
        bloques.append(
            f"- {r['nombre']} ({r['categoria']}, {r['tiempo_minutos']} min): "
            f"Ingredientes: {r['ingredientes']}. Preparación: {r['preparacion']}"
        )

    contexto = "\n".join(bloques)
    st.session_state.contexto_rag = contexto
    return contexto
