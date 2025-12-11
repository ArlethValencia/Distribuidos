from flask import Flask, jsonify

app = Flask(__name__)

db_clima = {
    "mexico": {"ciudad": "Ciudad de México", "temperatura": 18, "unidad": "C"},
    "bogota": {"ciudad": "Bogotá", "temperatura": 14, "unidad": "C"},
    "lima": {"ciudad": "Lima", "temperatura": 20, "unidad": "C"},
    "buenosaires": {"ciudad": "Buenos Aires", "temperatura": 25, "unidad": "C"},
    "santiago": {"ciudad": "Santiago de Chile", "temperatura": 23, "unidad": "C"},
    "nuevayork": {"ciudad": "Nueva York", "temperatura": 8, "unidad": "C"},
    "losangeles": {"ciudad": "Los Ángeles", "temperatura": 19, "unidad": "C"},
    "saopaulo": {"ciudad": "São Paulo", "temperatura": 27, "unidad": "C"},

    "londres": {"ciudad": "Londres", "temperatura": 12, "unidad": "C"},
    "madrid": {"ciudad": "Madrid", "temperatura": 15, "unidad": "C"},
    "paris": {"ciudad": "París", "temperatura": 11, "unidad": "C"},
    "berlin": {"ciudad": "Berlín", "temperatura": 9, "unidad": "C"},
    "roma": {"ciudad": "Roma", "temperatura": 17, "unidad": "C"},
    "moscu": {"ciudad": "Moscú", "temperatura": -5, "unidad": "C"},

    "tokio": {"ciudad": "Tokio", "temperatura": 22, "unidad": "C"},
    "pekin": {"ciudad": "Pekín", "temperatura": 10, "unidad": "C"},
    "dubai": {"ciudad": "Dubái", "temperatura": 31, "unidad": "C"},
    "sidney": {"ciudad": "Sídney", "temperatura": 26, "unidad": "C"}
}

@app.route('/clima/<string:ciudad>', methods=['GET'])
def get_clima(ciudad):
    ciudad_key = ciudad.lower()
    if ciudad_key in db_clima:
        return jsonify(db_clima[ciudad_key])
    else:
        return jsonify({"error": "Ciudad no encontrada"}), 404

if __name__ == '__main__':
    print("Iniciando Microservicio de Clima en el puerto 5001...")
    app.run(host='0.0.0.0', port=5001, debug=True)

    