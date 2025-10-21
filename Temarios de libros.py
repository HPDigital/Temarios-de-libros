"""
Temarios de libros
"""

#!/usr/bin/env python
# coding: utf-8

# In[12]:


import docx
import openai
from dotenv import load_dotenv
import os

# Cargar las variables de entorno desde el archivo .env
load_dotenv()

# Obtener la clave de API desde las variables de entorno
openai.api_key = os.getenv('OPENAI_API_KEY')

# Función para leer el documento de Word y extraer el contenido
def extraer_contenido(doc_path):
    doc = docx.Document(doc_path)
    contenido = []

    titulo_libro = "Innovación de Productos con Jobs to Be Done: Transformando Ideas en Soluciones de Valor"
    seccion_actual = ""
    capitulo_actual = ""

    for para in doc.paragraphs:
        texto = para.text.strip()
        if texto.startswith("Capítulo"):
            capitulo_actual = texto
        elif texto.startswith("Parte") or texto.startswith("Introducción"):
            seccion_actual = texto
        elif texto:  # Para líneas que no sean vacías
            contenido.append({
                "titulo_libro": titulo_libro,
                "seccion": seccion_actual,
                "capitulo": capitulo_actual,
                "tema": texto
            })

    return contenido

# Función para enviar consultas a ChatGPT
def enviar_consulta_chatgpt(contenido):
    respuestas = []
    for item in contenido:
        prompt = f"""
        El siguiente texto forma parte del libro titulado "{item['titulo_libro']}".
        La sección es: {item['seccion']}.
        El capítulo es: {item['capitulo']}.
        El tema es: {item['tema']}.
        Proporciona una explicación detallada sobre este tema y cómo se puede aplicar en el contexto de la metodología Jobs to Be Done.
        """

        response = openai.chat.completions.create(
            model="gpt-4",  # o "gpt-4" si tienes acceso
            messages=[
                {"role": "system", "content": "Eres un asistente experto en innovación y metodología JTBD."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=300
        )

        respuesta = response.choices[0].message.content
        respuestas.append({
            "seccion": item['seccion'],
            "capitulo": item['capitulo'],
            "tema": item['tema'],
            "respuesta": respuesta
        })

    return respuestas

# Función principal
def main():
    doc_path = r"C:\Users\HP\Downloads\Libro de Jobs to be done.docx"  # Ruta del documento subido
    contenido = extraer_contenido(doc_path)
    respuestas = enviar_consulta_chatgpt(contenido)

    # Imprimir respuestas (o puedes guardarlas en un archivo)
    for respuesta in respuestas:
        print(f"Sección: {respuesta['seccion']}")
        print(f"Capítulo: {respuesta['capitulo']}")
        print(f"Tema: {respuesta['tema']}")
        print(f"Respuesta de ChatGPT:\n{respuesta['respuesta']}\n")
        print("="*80)

if __name__ == "__main__":
    main()


# In[18]:


import json
import openai
from dotenv import load_dotenv
import os

# Cargar las variables de entorno desde el archivo .env
load_dotenv()

# Obtener la clave de API desde las variables de entorno
openai.api_key = os.getenv('OPENAI_API_KEY')

# Función para leer el archivo JSON y extraer el contenido del temario
def extraer_contenido_json(json_path):
    with open(json_path, 'r', encoding='utf-8') as file:
        data = json.load(file)

    contenido = []
    titulo_libro = data.get("titulo", "")

    for seccion in data.get("temario", []):
        seccion_titulo = seccion.get("seccion", "")
        for capitulo in seccion.get("capitulos", []):
            capitulo_num = capitulo.get("numero", "")
            capitulo_titulo = capitulo.get("titulo", "")
            for tema in capitulo.get("contenido", []):
                contenido.append({
                    "titulo_libro": titulo_libro,
                    "seccion": seccion_titulo,
                    "capitulo": f"Capítulo {capitulo_num}: {capitulo_titulo}",
                    "tema": tema
                })

    return contenido

# Función para enviar consultas a ChatGPT
def enviar_consulta_chatgpt(contenido):
    respuestas = []
    for item in contenido:
        prompt = f"""
        El siguiente texto forma parte del libro titulado "{item['titulo_libro']}".
        La sección es: {item['seccion']}.
        El capítulo es: {item['capitulo']}.
        El tema es: {item['tema']}.
        Proporciona una explicación detallada sobre este tema y cómo se puede aplicar en el contexto de la metodología Jobs to Be Done.
        """

        response = openai.chat.completions.create(
            model="gpt-4",  # o "gpt-4" si tienes acceso
            messages=[
                {"role": "system", "content": "Eres un asistente experto en innovación y metodología JTBD."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=300
        )

        respuesta = response.choices[0].message.content
        respuestas.append({
            "seccion": item['seccion'],
            "capitulo": item['capitulo'],
            "tema": item['tema'],
            "respuesta": respuesta
        })

    return respuestas

# Función principal
def main():
    json_path = r"C:\Users\HP\Downloads\libro_jobs_to_be_done.json"  # Ruta del documento JSON subido
    contenido = extraer_contenido_json(json_path)
    respuestas = enviar_consulta_chatgpt(contenido)

    # Imprimir respuestas (o puedes guardarlas en un archivo)
    for respuesta in respuestas:
        print(f"Sección: {respuesta['seccion']}")
        print(f"Capítulo: {respuesta['capitulo']}")
        print(f"Tema: {respuesta['tema']}")
        print(f"Respuesta de ChatGPT:\n{respuesta['respuesta']}\n")
        print("="*80)

if __name__ == "__main__":
    main()


# In[ ]:




