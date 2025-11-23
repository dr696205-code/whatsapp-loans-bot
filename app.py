from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/", methods=["POST"])
def recibir_mensaje():
    data = request.json

    numero = data["from"]
    mensaje = data["message"]

    # Si el mensaje es un número, calcular préstamo
    if mensaje.isdigit():
        monto = int(mensaje)
        interes = monto * 0.10
        total = monto + interes

        respuesta = (
            f"📌 Monto solicitado: RD${monto}\n"
            f"💰 Interés (10%): RD${interes}\n"
            f"💵 Total a pagar: RD${total}\n"
            f"¿Desea confirmar este préstamo? (sí/no)"
        )
    else:
        respuesta = "Hola 👋, envíame el monto que deseas pedir prestado."

    return jsonify({"to": numero, "message": respuesta})

@app.route("/", methods=["GET"])
def home():
    return "Bot funcionando"
