import uuid
import  jsons
from flask import Flask, request, jsonify
from  flask import render_template
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os
from werkzeug.utils import secure_filename
import base64
os.environ["FLASK_ENV"] = "development"
os.environ["FLASK_DEBUG"] = "1"
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:admin.sun@121.40.201.85/fingerprint'
db = SQLAlchemy(app)

@app.route('/')
def index():  # put application's code here
    print(os.environ["FLASK_ENV"])
    APP_PATH =  request.base_url[:-1]
    print(APP_PATH)
    return render_template("index.html", APP_PATH=APP_PATH)


@app.route('/a')
def index2():
    data = {'key1': 'value1', 'key2': 'value2'}

    # 使用jsonify函数将data转换为JSON格式并返回
    return jsonify(data)

from Models.Device import Device, insert_device, get_all_devices, get_device_by_id, get_device_by_serial_num, update_device
from Models.Person import Person, insert_person, select_person_by_id, delete_person_by_id, update_person_by_id,select_all
from Models.MachineCommand import MachineCommand, insert_machine_command, select_machine_command_by_id
from Models.EnrollInfo import EnrollInfo, insert_enroll_info, get_all_enroll_info
from Models.AccessDay import AccessDay, insert_access_day
from Models.AccessWeek import AccessWeek, insert_access_week
from Models.LockGroup import LockGroup
from Models.UserLock import UserLock
from Models.Records import Record, insert_record
from Models.Msg import Msg
@app.route('/device', methods=['POST'])
def create_device():

    data = request.get_json()  # Get data from JSON body
    serial_num = data.get('serial_num')
    status = data.get('status')
    insert_device(serial_num, status)
    return jsonify({"message": "Device created successfully."}), 201
@app.route('/device', methods=['GET'])
def get_all_device():
    print("get all device")
    device_list = get_all_devices()
    device_list = [device.to_dict() for device in device_list]  # Convert each Device to a dictionary
    return jsons.dump(Msg.success().add("device", device_list))


@app.route('/devices', methods=['GET'])
def fetch_devices():
    device_list = get_all_devices()
    print(device_list)
    return jsonify(success=True, device=[str(device) for device in device_list])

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


@app.route('/enrollInfo', methods=['GET'])
def get_all_enrollinfo():
    enroll_info = get_all_enroll_info() # Person.query.all()
    return jsonify(success=True, enrollInfo=[str(person) for person in enroll_info])


@app.route('/sendWs', methods=['GET'])
def send_ws():
    device_sn = request.args.get('deviceSn')
    message = "{\"cmd\":\"getuserlist\",\"stn\":true}"

    device_list = Device.query.all()
    for device in device_list:
        machine_command = MachineCommand(
            name="getuserlist",
            status=0,
            send_status=0,
            err_count=0,
            serial=device.serial_num,
            gmt_crate=datetime.now(),
            gmt_modified=datetime.now(),
            content=message
        )
        db.session.add(machine_command)
    db.session.commit()

    return jsonify(success=True)





@app.route('/addPerson', methods=['POST'])
def add_person():
    person_temp = request.form
    pic = request.files['pic']
    path = "C:/dynamicface/picture/"
    photo_name = ""
    new_name = ""
    if pic:
        if pic.filename:
            photo_name = secure_filename(pic.filename)
            new_name = str(uuid.uuid4()) + photo_name[photo_name.rfind('.'):]
            photo_file = os.path.join(path, new_name)
            pic.save(photo_file)

    person = {
        'id': person_temp.get('userId'),
        'name': person_temp.get('name'),
        'roll_id': person_temp.get('privilege')
    }
    existing_person = Person.selectByPrimaryKey(person_temp.get('userId'))

    if not existing_person:
        Person.insert(person)

    if person_temp.get('password'):
        enroll_info_temp2 = {
            'backupnum': 10,
            'enroll_id': person_temp.get('userId'),
            'signatures': person_temp.get('password')
        }
        EnrollInfo.insertSelective(enroll_info_temp2)

    if person_temp.get('cardNum'):
        enroll_info_temp3 = {
            'backupnum': 11,
            'enroll_id': person_temp.get('userId'),
            'signatures': person_temp.get('cardNum')
        }
        EnrollInfo.insertSelective(enroll_info_temp3)

    if new_name:
        with open(os.path.join(path, new_name), "rb") as image_file:
            base64_str = base64.b64encode(image_file.read()).decode()

        enroll_info_temp = {
            'backupnum': 50,
            'enroll_id': person_temp.get('userId'),
            'image_path': new_name,
            'signatures': base64_str
        }
        EnrollInfo.insertSelective(enroll_info_temp)

    return jsonify(success=True)


@app.route('/getUserInfo', methods=['GET'])
def get_user_info():
    device_sn = request.args.get('deviceSn')
    persons = Person.query.all()
    enrolls_prepared = []
    for person in persons:
        enroll_infos = EnrollInfo.query.filter_by(enroll_id=person.id).all()
        for enroll_info in enroll_infos:
            if enroll_info.enroll_id and enroll_info.backupnum:
                enrolls_prepared.append(enroll_info)
    print("Collecting user data: ", enrolls_prepared)
    Person.getSignature2(enrolls_prepared, device_sn)

    return jsonify(success=True)


@app.route('/sendGetUserInfo', methods=['GET'])
def send_get_user_info():
    enroll_id = request.args.get('enrollId', type=int)
    backup_num = request.args.get('backupNum', type=int)
    device_sn = request.args.get('deviceSn')

    device_list = Device.query.all()
    print("Device info: ", device_list)

    message = {"cmd": "getuserinfo", "enrollid": enroll_id, "backupnum": backup_num}

    MachineCommand.add_get_one_user_command(enroll_id, backup_num, device_sn)

    return jsonify(success=True)


@app.route('/setPersonToDevice', methods=['GET'])
def send_set_user_info():
    device_sn = request.args.get('deviceSn')

    Person.set_user_to_device2(device_sn)

    return jsonify(success=True)


@app.route('/setUsernameToDevice', methods=['GET'])
def set_username_to_device():
    device_sn = request.args.get('deviceSn')

    Person.set_username_to_device(device_sn)

    return jsonify(success=True)


@app.route('/getDeviceInfo', methods=['GET'])
def get_device_info():
    device_sn = request.args.get('deviceSn')

    message = {"cmd": "getdevinfo"}

    machine_command = MachineCommand(content=message, name="getdevinfo", status=0, send_status=0, err_count=0,
                                     serial=device_sn, gmt_create=datetime.now(), gmt_modified=datetime.now())

    MachineCommand.add_machine_command(machine_command)

    return jsonify(success=True)





@app.route('/setOneUser', methods=['GET'])
def set_one_user_to():
    enroll_id = request.args.get('enrollId', type=int)
    backup_num = request.args.get('backupNum', type=int)
    device_sn = request.args.get('deviceSn')

    person = Person.selectByPrimaryKey(enroll_id)
    enroll_info = EnrollInfo.selectByBackupnum(enroll_id, backup_num)
    if enroll_info is not None:
        Person.setUserToDevice(enroll_id, person.name, backup_num, person.roll_id, enroll_info.signatures,
                                       device_sn)
        return jsonify(success=True)
    elif backup_num == -1:
        Person.setUserToDevice(enroll_id, person.name, backup_num, 0, "", device_sn)
        return jsonify(success=True)
    else:
        return jsonify(success=False)


@app.route('/deletePersonFromDevice', methods=['GET'])
def delete_device_user_info():
    enroll_id = request.args.get('enrollId', type=int)
    device_sn = request.args.get('deviceSn')

    print("Deleting user devicesn: ", device_sn)
    Person.deleteUserInfoFromDevice(enroll_id, device_sn)

    return jsonify(success=True)


@app.route('/initSystem', methods=['GET'])
def init_system():
    device_sn = request.args.get('deviceSn')

    print("Initialization request")
    # 创建消息
    message = {"cmd": "enabledevice"}
    message2 = {"cmd": "settime", "cloudtime": "2020-12-23 13:49:30"}
    s4 = {"cmd": "settime", "cloudtime": "2016-03-25 13:49:30"}
    s2 = {"cmd": "setdevinfo", "deviceid": 1, "language": 0, "volume": 0, "screensaver": 0, "verifymode": 0, "sleep": 0,
          "userfpnum": 3, "loghint": 1000, "reverifytime": 0}
    s5 = {"cmd": "enableuser", "enrollid": 1, "enflag": 0}
    s6 = {"cmd": "getusername", "enrollid": 1}
    message = {"cmd": "initsys"}

    machine_command = MachineCommand(content=message, name="initsys", status=0, send_status=0, err_count=0,
                                     serial=device_sn, gmt_create=datetime.now(), gmt_modified=datetime.now())

    MachineCommand.addMachineCommand(machine_command)

    return jsonify(success=True)




@app.route('/getNewLog', methods=['GET'])
def get_new_log():
    device_sn = request.args.get('deviceSn')
    message = {"cmd": "getnewlog", "stn": True}
    machine_command = MachineCommand(content=message, name="getnewlog", status=0, send_status=0, err_count=0,
                                     serial=device_sn, gmt_create=datetime.now(), gmt_modified=datetime.now())
    MachineCommand.add_machine_command(machine_command)
    return jsonify(success=True)


@app.route('/setAccessDay', methods=['POST'])
def set_access_day():
    access_day = request.get_json()  # assumes you're receiving JSON data in the request body
    if AccessDay.selectByPrimaryKey(access_day['id']):
        return jsonify(success=False)
    AccessDay.insert(access_day)
    AccessDay.set_access_day()
    return jsonify(success=True)


@app.route('/setAccessWeek', methods=['POST'])
def set_access_week():
    access_week = request.get_json()  # assumes you're receiving JSON data in the request body
    if AccessWeek.selectByPrimaryKey(access_week['id']):
        return jsonify(success=False)
    AccessWeek.insert(access_week)
    AccessWeek.set_access_week()
    return jsonify(success=True)


@app.route('/setLocckGroup', methods=['POST'])
def set_lock_group():
    lock_group = request.get_json()  # assumes you're receiving JSON data in the request body
    LockGroup.set_lock_group(lock_group)
    return jsonify(success=True)




@app.route('/setUserLock', methods=['POST'])
def set_user_lock():
    user_lock = request.get_json()  # assumes you're receiving JSON data in the request body
    UserLock.set_user_lock(user_lock, user_lock['starttime'], user_lock['endtime'])
    return jsonify(success=True)

from Models.Page import PageInfo
@app.route('/emps', methods=['GET'])
def get_all_person_from_db():
    pn = request.args.get('pn', default=1, type=int)
    person_list = select_all()
    enroll_list = get_all_enroll_info()  #EnrollInfo.select_all()
    emps = []
    for person in person_list:
        for enroll_info in enroll_list:
            if person.id == enroll_info.enroll_id and enroll_info.backupnum == 50:
                emps.append({
                    'enrollId': person.id,
                    'admin': person.roll_id,
                    'name': person.name,
                    'imagePath': enroll_info.imagepath
                })
    page=PageInfo(emps,5)
    # return jsons.dump(success=True, pageInfo={'emps': emps, 'pn': pn})  # you'll need to implement your own paging
    return jsons.dump(Msg.success().add("pageInfo", page))
#Msg.success().add("device", device_list)

@app.route('/records', methods=['GET'])
def get_all_log_from_db():
    pn = request.args.get('pn', default=1, type=int)
    records = Record.select_all_records()
    return jsonify(success=True, pageInfo={'records': records, 'pn': pn})  # you'll need to implement your own paging


@app.route('/accessDays', methods=['GET'])
def get_access_day_from_db():
    access_days = AccessDay.select_all()
    return jsonify(success=True, accessdays=access_days)


@app.route('/uploadUserToDevice', methods=['POST'])
def upload_user_to_device():
    enroll_id = request.args.get('enrollId', type=int)
    person = Person.selectByPrimaryKey(enroll_id)
    # you'll need to implement the actual upload function
    return jsonify(success=True)




@app.route('/openDoor', methods=['GET'])
def open_door():
    door_num = request.args.get('doorNum', type=int)
    device_sn = request.args.get('deviceSn')
    message = {"cmd": "opendoor", "doornum": door_num}
    machine_command = MachineCommand(content=message, name="opendoor", status=0, send_status=0, err_count=0,
                                     serial=device_sn, gmt_create=datetime.now(), gmt_modified=datetime.now())
    MachineCommand.add_machine_command(machine_command)
    return jsonify(success=True)


@app.route('/getDevLock', methods=['GET'])
def get_dev_lock():
    device_sn = request.args.get('deviceSn')
    message = {"cmd": "getdevlock"}
    machine_command = MachineCommand(content=message, name="getdevlock", status=0, send_status=0, err_count=0,
                                     serial=device_sn, gmt_create=datetime.now(), gmt_modified=datetime.now())
    MachineCommand.add_machine_command(machine_command)
    return jsonify(success=True)


@app.route('/getUserLock', methods=['GET'])
def get_user_lock():
    enroll_id = request.args.get('enrollId', type=int)
    device_sn = request.args.get('deviceSn')
    message = {"cmd": "getuserlock", "enrollid": enroll_id}
    machine_command = MachineCommand(content=message, name="getuserlock", status=0, send_status=0, err_count=0,
                                     serial=device_sn, gmt_create=datetime.now(), gmt_modified=datetime.now())
    MachineCommand.add_machine_command(machine_command)
    return jsonify(success=True)


@app.route('/cleanAdmin', methods=['GET'])
def clean_admin():
    device_sn = request.args.get('deviceSn')
    message = {"cmd": "cleanadmin"}
    machine_command = MachineCommand(content=message, name="cleanadmin", status=0, send_status=0, err_count=0,
                                     serial=device_sn, gmt_create=datetime.now(), gmt_modified=datetime.now())
    MachineCommand.add_machine_command(machine_command)
    return jsonify(success=True)
# python.exe -m flask run --port=7700

if __name__ == '__main__':
    app.run(debug=True)
