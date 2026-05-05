#  Chatbot en Python

##  Cómo usar

1. Abrí una terminal en la carpeta del proyecto
2. Ejecutá:

```bash
python bot.py
```

3. Escribí mensajes y el bot va a responder
4. Para salir, escribí:

```
salir
```

---

##  Cómo editar respuestas

Abrí el archivo `respuestas.json`.

Cada sección tiene:

* `keywords`: palabras que el bot reconoce
* `respuestas`: lo que el bot puede contestar

###  Ejemplo:

```json
{
  "saludos": {
    "keywords": ["hola", "buenas"],
    "respuestas": ["Hola 👋", "Buenas 😎"]
  }
}
```

---

## ➕ Agregar nuevas respuestas

Podés:

* Agregar palabras en `keywords`
* Agregar frases en `respuestas`
* Crear nuevas categorías copiando el formato

---

##  Aprendizaje automático

Si el bot no entiende algo:

* Te va a pedir una respuesta
* La guarda automáticamente en el JSON
* La próxima vez ya va a saber responder

---
