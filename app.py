import json
import random

def cargar():
    with open("respuestas.json", "r", encoding="utf-8") as f:
        return json.load(f)

def guardar(data):
    with open("respuestas.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def responder(mensaje, data):
    mensaje = mensaje.lower()

    for categoria in data.values():
        for keyword in categoria["keywords"]:
            if keyword in mensaje:
                return random.choice(categoria["respuestas"])

    return None  # no entiende

def aprender(mensaje, data):
    print("🤖 No entendí eso...")
    nueva_resp = input("¿Qué debería responder? 👉 ")

    # guardar como nueva categoría simple
    nombre = f"auto_{len(data)}"

    data[nombre] = {
        "keywords": [mensaje],
        "respuestas": [nueva_resp]
    }

    guardar(data)
    print("🧠 Aprendido!")

def main():
    data = cargar()

    while True:
        user = input("Vos: ")

        if user.lower() == "salir":
            break

        resp = responder(user, data)

        if resp:
            print("Bot:", resp)
        else:
            aprender(user, data)

if __name__ == "__main__":
    main()