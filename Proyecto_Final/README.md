# Postres fríos sin horno

**Alumnos:** MARIA JOSE PECH MAY Y ELIZABETH ABAN DURAN  
**Lic**

---

Este proyecto consiste en el desarrollo de un chatbot asistente especializado en la recomendación y preparación 
de postres fríos sin horno, implementado en Python mediante una interfaz web creada con Streamlit. El objetivo 
principal del sistema es ayudar al usuario a encontrar opciones de postres de forma rápida y personalizada a 
partir de los ingredientes que tiene disponibles, sus preferencias de sabor, el tipo de postre que desea o el
tiempo con el que cuenta, evitando que el modelo invente recetas fuera de la base de datos establecida.

Para lograr respuestas precisas y confiables, el chatbot integra una arquitectura de Generación Aumentada por 
Recuperación (RAG) conectada a una base de conocimiento estructurada en Excel que nombramos `recetas_postres.xlsx`, la 
cual reúne un catálogo variado de recetas como carlotas, pays fríos, mousses, gelatinas, flanes, pasteles fríos 
y vasitos. Cuando el usuario envía una consulta, el módulo de recuperación normaliza el texto, contempla 
variantes de singular y plural y calcula una puntuación de relevancia dando prioridad a coincidencias en 
el nombre, tipo y sabor del postre. De este modo, el sistema selecciona las recetas más pertinentes y las envía
como contexto al modelo de lenguaje para generar una respuesta clara, natural y fiel a la información del catálogo.
