# Postres frios sin horno

**Alumnos:** MARIA JOSE PECH MAY Y ELIZABETH ABAN DURAN
**Lic**

Este proyecto implementa un chatbot que da recomendaciones de postres frios sin horno a partir de los ingredientes
o preferencias que el usuario tenga. Está desarrollado en Python con **Streamlit**, un modelo de lenguaje y una 
arquitectura de **recuperación aumentada por generación (RAG)**.

El catálogo de **68 recetas** se obtuvo originalmente de una base en Excel (`recetas_postres.xlsx`) y se exportó al 
archivo `recetas_postres.json`, desde donde el módulo `rag_recetas.py` carga la información en caché, normaliza los 
textos en minúsculas y sin acentos, contempla variantes en singular y plural, asigna mayor puntaje a las coincidencias 
en **nombre**, **tipo de postre** y **sabor**, y selecciona hasta las **10 recetas más relevantes (`top_k = 10`)** 
como contexto. Finalmente, `app.py` envía ese contexto recuperado junto con el historial de la conversación al modelo 
de lenguaje para generar respuestas útiles y apegadas al catálogo de recetas disponible.

## Archivos incluidos en `Proyecto_Final`

* `app.py`: Interfaz web en Streamlit, diseño visual, botones de sugerencias rápidas, barra lateral de configuración/nuevo chat,
  historial de conversación y comunicación con el módulo RAG y el LLM.
* `rag_recetas.py`: Carga y caché de `recetas_postres.json`, normalización de texto y recuperación de las recetas más relevantes
   (`top_k = 10`).
* `recetas_postres.json`: Catálogo estructurado de las 68 recetas de postres fríos sin horno consultado por el chatbot.
* `recetas_postres.xlsx`: Archivo original en Excel con el dataset base de las recetas.
* `requirements.txt`: Dependencias de Python necesarias para ejecutar el proyecto.
.

## Funcionamiento del sistema

1. **Carga y caché:** Al iniciar, se lee el catálogo de 68 recetas desde `recetas_postres.json` y se mantiene en caché para
    evitar recargas innecesarias.
2. **Normalización y búsqueda (`rag_recetas.py`):** La consulta del usuario se limpia (minúsculas, sin acentos y manejo de
    singular/plural) y se evalúa frente a las recetas, priorizando coincidencias en nombre, tipo de postre y sabor.
3. **Selección de contexto:** Se eligen las mejores coincidencias con un límite de hasta `top_k = 10` recetas.
4. **Generación en la interfaz (`app.py`):** El contexto recuperado y el historial del chat se envían al modelo seleccionado
   para responder de forma coherente y enfocada en los postres del catálogo.

## Ejecución local

1. Instalar dependencias:
   ```bash
   pip install -r requirements.txt

   ------

## Video demostrativo

El video es este: (https://alumnosuady-my.sharepoint.com/:v:/r/personal/a24216424_alumnos_uady_mx/_layouts/15/stream.aspx?id=%2Fpersonal%2Fa24216424%5Falumnos%5Fuady%5Fmx%2FDocuments%2FVideo%5Fchatbot%2Emp4&share=cQoJZXpSQiLsRLwfj1d8zK0gEgUDTluxJYpN7tlIZ3ggYLHWOA) 
