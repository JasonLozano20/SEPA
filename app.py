from flask import Flask, render_template, request

from motor_inferencia import ejecutar_motor

app = Flask(__name__)

CUESTIONARIOS = {

    "quemaduras": {
        "nombre": "Evaluación de quemaduras",
        "preguntas": [
            {
                "variable": "enrojecimiento",
                "texto": "¿La zona presenta enrojecimiento?"
            },
            {
                "variable": "dolor",
                "texto": "¿La persona presenta dolor en la zona?"
            },
            {
                "variable": "ampollas",
                "texto": "¿La quemadura presenta ampollas?"
            },
            {
                "variable": "coloracion_profunda",
                "texto": "¿Presenta coloración blanca, gris, marrón oscura o negra?"
            },
            {
                "variable": "causa_electrica_quimica",
                "texto": "¿Fue causada por electricidad o sustancias químicas?"
            },
            {
                "variable": "zona_riesgo",
                "texto": "¿Afecta una zona delicada, como cara, manos o genitales?"
            }
        ]
    },

    "heridas": {
        "nombre": "Evaluación de cortes y heridas",
        "preguntas": [
            {
                "variable": "sangrado",
                "texto": "¿La herida presenta sangrado?"
            },
            {
                "variable": "herida_profunda",
                "texto": "¿La herida parece profunda?"
            },
            {
                "variable": "objeto_incrustado",
                "texto": "¿Tiene algún objeto incrustado?"
            }
        ]
    },

    "fractura": {
        "nombre": "Evaluación de posible fractura",
        "preguntas": [
            {
                "variable": "lesion",
                "texto": "¿La persona sufrió una caída, golpe o accidente?"
            },
            {
                "variable": "dolor",
                "texto": "¿Presenta dolor en la zona lesionada?"
            },
            {
                "variable": "inflamacion",
                "texto": "¿Existe inflamación?"
            },
            {
                "variable": "hematomas",
                "texto": "¿Se observan hematomas o moretones?"
            },
            {
                "variable": "deformidad",
                "texto": "¿Se observa alguna deformidad?"
            }
        ]
    }
}

@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/evaluacion", methods=["POST"])
def evaluacion():

    emergencia = request.form.get("emergencia")

    if emergencia not in CUESTIONARIOS:
        return "Tipo de emergencia no válido.", 400

    cuestionario = CUESTIONARIOS[emergencia]

    return render_template(
        "preguntas.html",
        emergencia=emergencia,
        nombre_emergencia=cuestionario["nombre"],
        preguntas=cuestionario["preguntas"]
    )


@app.route("/resultado", methods=["POST"])
def resultado():

    emergencia = request.form.get("emergencia")

    if emergencia not in CUESTIONARIOS:
        return "Tipo de emergencia no válido.", 400

    cuestionario = CUESTIONARIOS[emergencia]

    hechos = {}

    # Convertir las respuestas del formulario
    for pregunta in cuestionario["preguntas"]:

        variable = pregunta["variable"]
        respuesta = request.form.get(variable)

        if respuesta not in ["si", "no"]:
            return "Faltan respuestas o existe una respuesta inválida.", 400

        hechos[variable] = (respuesta == "si")

    # Ejecutar el motor de inferencia
    resultado_motor = ejecutar_motor(emergencia, hechos)

    return render_template(
        "resultado.html",
        nombre_emergencia=cuestionario["nombre"],
        resultado=resultado_motor
    )


if __name__ == "__main__":
    app.run(debug=True)
