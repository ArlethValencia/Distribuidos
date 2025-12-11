from flask import Flask, jsonify
# Ya no necesitamos 'requests', 'os' ni 'time' en este modo de simulación

app = Flask(__name__)

# Simulación: Estos son los datos que el Gateway "devuelve" como si la llamada interna/externa hubiera sido exitosa.
SIMULACION_CLIMA_EXITOSA = {
    "ciudad": "Ciudad de México", 
    "temperatura": 18, 
    "unidad": "C"
}

@app.route('/pronostico/<string:ciudad>', methods=['GET'])
def get_pronostico_usuario(ciudad):
    
    # 🌟 ÉXITO SIMULADO: Asumimos que la llamada al servicio de clima fue exitosa y obtenemos los datos.
    datos_clima = SIMULACION_CLIMA_EXITOSA
    
    # El resto del código es la lógica del Gateway, que ahora se ejecuta exitosamente.
    respuesta_usuario = f"✅ ÉXITO DE SIMULACIÓN LOCAL: El pronóstico para {datos_clima['ciudad']} es de {datos_clima['temperatura']}°{datos_clima['unidad']}."
    return jsonify({
        "status": "OK",
        "pronostico_simulado": respuesta_usuario, 
        "nota": "Simulación Local por bloqueo de red en Azure Container Instances (ACI)"
    })


if __name__ == '__main__':
    print("Iniciando Microservicio Gateway en el puerto 5000...")
    app.run(host='0.0.0.0', port=5000, debug=True)