from flask import Flask, jsonify, request
# Asegúrate de que las importaciones de tu modelo y 'app' sean correctas
from Models.Device import Device, insert_device, get_all_devices, get_device_by_id, get_device_by_serial_num, update_device
from app import app # Asumiendo que 'app' es tu instancia de Flask

# ===================================================================
# RUTA ORIGINAL: /device (Método POST)
# ===================================================================
@app.route('/device', methods=['POST'])
def create_device():
    # 1. Obtener el cuerpo de la petición como JSON
    data = request.get_json()
    
    # 2. Verificar que se hayan enviado los datos necesarios
    if not data or 'serial_num' not in data or 'status' not in data:
        return jsonify({"message": "Error: Missing serial_num or status in JSON body."}), 400

    # 3. Extraer los datos
    serial_num = data['serial_num']
    status = data['status']
    
    # 4. Insertar en la base de datos
    insert_device(serial_num, status)
    
    return jsonify({"message": "Device created successfully."}), 201

# ===================================================================
# NUEVA RUTA ADAPTADA: /pub/api (Para manejar la petición fallida 404)
# ===================================================================
@app.route('/pub/api', methods=['POST'])
def handle_device_api():
    """
    Adapta la petición fallida POST /pub/api para que use la misma lógica de creación.
    Asume que el dispositivo de asistencia envía la misma estructura JSON.
    """
    # Llama a la misma función de creación de dispositivo
    return create_device()

# ===================================================================
# OTRAS RUTAS (Se mantienen igual, pero con la corrección de importación 'request')
# ===================================================================

@app.route('/devices', methods=['GET'])
def fetch_devices():
    devices = get_all_devices()
    # Asegurarse de que el objeto 'device' se pueda serializar correctamente si es necesario
    return jsonify([str(device) for device in devices]), 200

@app.route('/device/<int:id>', methods=['GET'])
def fetch_device(id):
    device = get_device_by_id(id)
    if device:
        return jsonify(str(device)), 200
    else:
        return jsonify({"message": "Device not found."}), 404

@app.route('/device/<string:serial_num>', methods=['GET'])
def fetch_device_by_serial_num(serial_num):
    device = get_device_by_serial_num(serial_num)
    if device:
        return jsonify(str(device)), 200
    else:
        return jsonify({"message": "Device not found."}), 404

@app.route('/device/<int:id>', methods=['PUT'])
def update_existing_device(id):
    # En una petición PUT, los datos también vienen en el cuerpo JSON, no en argumentos de la función
    data = request.get_json()
    
    if not data or 'serial_num' not in data or 'status' not in data:
        return jsonify({"message": "Error: Missing data for update."}), 400
        
    serial_num = data['serial_num']
    status = data['status']
    
    update_device(id, serial_num, status)
    return jsonify({"message": "Device updated successfully."}), 200

if __name__ == '__main__':
    # Nota: En Render, Gunicorn se encarga de ejecutar la app, por lo que 
    # esta línea de 'app.run' solo se usa para pruebas locales.
    app.run(debug=True)
