from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():

    resultado = []
    suma_porcentajes = 0
    advertencia = ""

    if request.method == "POST":

        dinero_total = float(request.form["dinero_total"])
        porcentaje_empresa = float(request.form["porcentaje_empresa"])

        dinero_empresa = dinero_total * (porcentaje_empresa / 100)
        dinero_repartir = dinero_total - dinero_empresa

        nombres = request.form.getlist("nombre")
        porcentajes = request.form.getlist("porcentaje")

        for i in range(len(nombres)):

            porcentaje = float(porcentajes[i])

            pago = dinero_repartir * (porcentaje / 100)

            resultado.append({
                "nombre": nombres[i],
                "porcentaje": porcentaje,
                "pago": pago
            })

        suma_porcentajes = sum(
            float(p) for p in porcentajes
        )

        if suma_porcentajes > 100:
            advertencia = "⚠ Los porcentajes superan el 100%"
        elif suma_porcentajes < 100:
            advertencia = "⚠ Los porcentajes no llegan al 100%"
        else:
            advertencia = "✅ Los porcentajes están correctos"

        return render_template(
            "index.html",
            resultado=resultado,
            dinero_total=dinero_total,
            dinero_empresa=dinero_empresa,
            dinero_repartir=dinero_repartir,
            advertencia=advertencia,
            suma=suma_porcentajes
        )

    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)