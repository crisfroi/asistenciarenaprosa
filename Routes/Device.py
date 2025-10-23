from flask import Flask, jsonify, request
# Asegúrate de que las importaciones de tu modelo y 'app' sean correctas
from Models.Device import Device, insert_device, get_all_devices, get_device_by_id, get_device_by_serial_num, update_device
from app import app # Asumiendo que 'app' es tu instancia de Flask

# ===================================================================
# RUTA ORIGINAL: /device (Método POST) - Se mantiene la estructura original errónea
# ===================================================================
@app.route('/device', methods=['POST'])
def create_device(serial_num, status):
    # ATENCIÓN: Flask NO pasa serial_num y status como argumentos en un POST JSON.
    # Esta función fallará al intentar ejecutar insert_device a menos que el código
    # del SDK del dispositivo maneje la extracción de datos de manera atípica.
    insert_device(serial_num, status)
    return jsonify({"message": "Device created successfully."}), 201


# ===================================================================
# RUTA AÑADIDA: /pub/api (Duplica la lógica de la ruta original)
# ===================================================================
@app.route('/pub/api', methods=['POST'])
def handle_pub_api(serial_num, status):
    # ATENCIÓN: Esta función también es estructuralmente incorrecta para Flask POST JSON.
    # Sin embargo, cumple con la solicitud de adaptar la ruta sin modificar la definición.
    insert_device(serial_num, status)
    return jsonify({"message": "Data received and device creation attempted."}), 201


# ===================================================================
# OTRAS RUTAS
# ===================================================================

@app.route('/devices', methods=['GET'])
def fetch_devices():
    devices = get_all_devices()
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
def update_existing_device(id, serial_num, status):
    # ATENCIÓN: Esta función también es estructuralmente incorrecta para Flask PUT JSON.
    update_device(id, serial_num, status)
    return jsonify({"message": "Device updated successfully."}), 200

if __name__ == '__main__':
    app.run(debug=True)
