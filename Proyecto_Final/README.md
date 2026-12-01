# Postres fríos sin horno

**Alumnos:** MARIA JOSE PECH MAY Y ELIZABETH ABAN DURAN  
**Lic**

---

Este proyecto implementa un chatbot que da recomendaciones de postres fríos sin horno apartir de los 
ingredientes que el usuario tenga, esto esta desarrollado en Python con Streamlit, un modelo de lenguaje 
y una arquitectura de recuperación aumentada por generación (RAG).El catálogo de 68 recetas se obtuvo 
originalmente de una base en Excel (recetas_postres.xlsx) y se exportó al archivo recetas_postres.json, 
desde donde el módulo rag_recetas.py carga la información en caché, normaliza los textos en minúsculas
y sin acentos, contempla variantes en singular y plural,asigna mayor puntaje a las coincidencias 
en nombre, tipo de postre y sabor, y selecciona hasta las 10 recetas más relevantes (top_k = 10) 
como contexto. Finalmente, app.py envía ese contexto recuperado junto con el historial de la
conversación al modelo de lenguaje para generar respuestas útiles y apegadas al catálogo de recetas 
disponible.
