REGLAS = {
    "R1": {
        "nombre": "Quemadura superficial",
        "recomendacion": (
            "Enfriar la zona con agua corriente fresca. "
            "No aplicar hielo directamente."
        )
    },

    "R2": {
        "nombre": "Quemadura con ampollas",
        "recomendacion": (
            "No reventar las ampollas y valorar la necesidad de atención médica según la extensión y ubicación."
        )
    },

    "R3": {
        "nombre": "Quemadura de riesgo",
        "recomendacion": (
            "Solicitar atención médica urgente. "
            "No intentar tratar una quemadura grave por cuenta propia."
        )
    },

    "R4": {
        "nombre": "Herida con sangrado",
        "recomendacion": (
            "Aplicar presión directa con un material limpio "
            "para intentar controlar el sangrado."
        )
    },

    "R5": {
        "nombre": "Herida profunda u objeto incrustado",
        "recomendacion": (
            "Buscar atención médica y evitar retirar "
            "cualquier objeto incrustado de manera improvisada."
        )
    },

    "R6": {
        "nombre": "Posible fractura",
        "recomendacion": (
            "Mantener la zona afectada en reposo y evitar movimientos que aumenten el dolor "
        )
    },
    "R7": {
        "nombre": "Posible fractura con signos de mayor riesgo",
        "recomendacion": (
            "Mantener la zona afectada inmóvil y apoyada. "
            "No manipular ni intentar corregir la deformidad. "
            "Solicitar valoración médica."
        )
    }
}

# MOTOR DE INFERENCIA
def inferir_quemadura(hechos):
    resultados = []

    if (
        hechos["coloracion_profunda"]
        or hechos["causa_electrica_quimica"]
        or hechos["zona_riesgo"]
    ):
        resultados.append("R3")

    else:
        if (
            hechos["enrojecimiento"]
            and hechos["dolor"]
            and not hechos["ampollas"]
        ):
            resultados.append("R1")

        if hechos["ampollas"]:
            resultados.append("R2")

    return resultados


def inferir_herida(hechos):
    resultados = []

    if hechos["sangrado"] and not hechos["objeto_incrustado"]:
        resultados.append("R4")

    if hechos["herida_profunda"] or hechos["objeto_incrustado"]:
        resultados.append("R5")

    return resultados


def inferir_fractura(hechos):
    resultados = []

    lesion = hechos["lesion"]
    dolor = hechos["dolor"]
    inflamacion = hechos["inflamacion"]
    hematomas = hechos["hematomas"]
    deformidad = hechos["deformidad"]

    if deformidad or (
        lesion and dolor and (inflamacion or hematomas)
    ):
        resultados.append("R7")

    elif lesion and dolor:
        resultados.append("R6")

    return resultados


def ejecutar_motor(tipo_emergencia, hechos):

    reglas_aplicadas = []

    if tipo_emergencia == "quemaduras":
        reglas_aplicadas = inferir_quemadura(hechos)

    elif tipo_emergencia == "heridas":
        reglas_aplicadas = inferir_herida(hechos)

    elif tipo_emergencia == "fractura":
        reglas_aplicadas = inferir_fractura(hechos)

    else:
        raise ValueError("Tipo de emergencia no válido.")

    resultados = []

    for codigo in reglas_aplicadas:
        resultados.append({
            "codigo": codigo,
            "nombre": REGLAS[codigo]["nombre"],
            "recomendacion": REGLAS[codigo]["recomendacion"]
        })

    return {
        "emergencia": tipo_emergencia,
        "reglas_aplicadas": reglas_aplicadas,
        "resultados": resultados,
        "hay_resultado": len(resultados) > 0
    }
