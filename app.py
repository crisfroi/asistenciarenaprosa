from flask import Flask,request
from  flask import render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:admin.sun@121.40.201.85/fingerprint'
db = SQLAlchemy(app)

@app.route('/')
def index():  # put application's code here
    APP_PATH = request.base_url

    return render_template("index.html", APP_PATH=APP_PATH)


from flask import Flask, jsonify
from Models.Device import Device, insert_device, get_all_devices, get_device_by_id, get_device_by_serial_num, update_device
@app.route('/device', methods=['POST'])
def create_device():

    data = request.get_json()  # Get data from JSON body
    serial_num = data.get('serial_num')
    status = data.get('status')
    insert_device(serial_num, status)
    return jsonify({"message": "Device created successfully."}), 201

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
def update_existing_device(id,serial_num, status):
    # 这里假设您已经从请求中获取了新的 serial_num 和 status
    update_device(id, serial_num, status)
    return jsonify({"message": "Device updated successfully."}), 200


if __name__ == '__main__':
    app.run()
