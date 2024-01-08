import datetime
from abc import ABC, abstractmethod

from Models.MachineCommand import MachineCommand
from web_socket.WebSocketPool import WebSocketPool
from Models.EnrollInfo import EnrollInfo
import asyncio
class PersonService(ABC):
    @abstractmethod
    def updateByPrimaryKeySelective(self, record):
        pass

    @abstractmethod
    def updateByPrimaryKey(self, record):
        pass

    @abstractmethod
    def insertSelective(self, person):
        pass

    @abstractmethod
    def insert(self, person):
        pass

    @abstractmethod
    def deleteByPrimaryKey(self, id):
        pass

    @abstractmethod
    def selectByPrimaryKey(self, id):
        pass

    @abstractmethod
    def selectAll(self):
        pass


class PersonServiceImpl():
    def __init__(self, person, enroll_info, machine_command):
        self.person = person
        self.enroll_info = enroll_info
        self.machine_command = machine_command

    def updateByPrimaryKeySelective(self, record):
        return self.person.updateByPrimaryKeySelective(record)

    # Similar methods for other abstract methods...

    def setUserToDevice(self, enrollId, name, backupnum, admin, records, deviceSn):
        if backupnum != -1:
            machineCommand = {
                "name": "setuserinfo",
                "status": 0,
                "sendStatus": 0,
                "errCount": 0,
                "serial": deviceSn,
                "gmtCrate": datetime.datetime.now(),
                "gmtModified": datetime.datetime.now(),
                "content": {
                    "cmd": "setuserinfo",
                    "enrollid": enrollId,
                    "name": name,
                    "backupnum": backupnum,
                    "admin": admin,
                    "record": records
                }
            }

            self.machine_command.insert(machineCommand)

    def setUserToDevice2(self, deviceSn):
        userInfos = self.enroll_info.usersToSendDevice()
        print(len(userInfos))
        for i in range(len(userInfos)):
            userInfo = userInfos[i]
            enrollId = userInfo.get("enrollId")
            name = userInfo.get("name")
            backupnum = userInfo.get("backupnum")
            admin = userInfo.get("admin")
            record = userInfo.get("record")
            machineCommand = {
                "name": "setuserinfo",
                "status": 0,
                "sendStatus": 0,
                "errCount": 0,
                "serial": deviceSn,
                "gmtCrate": datetime.datetime.now(),
                "gmtModified": datetime.datetime.now(),
                "content": {
                    "cmd": "setuserinfo",
                    "enrollid": enrollId,
                    "name": name,
                    "backupnum": backupnum,
                    "admin": admin,
                    "record": record
                }
            }
            self.machine_command.insert(machineCommand)
        # Continue writing similar Python code for the rest of your Java methods...

    def get_signature(self, enroll_id, device_sn, backupnum):
        asyncio.sleep(0.4)
        message = f'{{"cmd":"getuserinfo","enrollid":{enroll_id},"backupnum":0}}'
        message1 = f'{{"cmd":"getuserinfo","enrollid":{enroll_id},"backupnum":{backupnum}}}'
        device_status = WebSocketPool.get_device_status(device_sn)
        print(f'socket connection {WebSocketPool.get_device_socket_by_sn(device_sn)}')
        if device_status.status == 1:
            device_status.status = 0
            self.update_device(device_sn, device_status)
            if device_status.websocket is not None:
                device_status.websocket.send(message1)
        else:
            asyncio.sleep(0.4)
            device_status.status = 0
            self.update_device(device_sn, device_status)
            if device_status.websocket is not None:
                asyncio.run(WebSocketPool.send_message_to_device_status(device_sn, message))

    def get_signature2(self, enrolls, device_sn):
        for enroll in enrolls:
            message1 = f'{{"cmd":"getuserinfo","enrollid":{enroll.enroll_id},"backupnum":{enroll.backupnum}}}'
            machine_command = MachineCommand(content=message1, name='getuserinfo', status=0, send_status=0, err_count=0, serial=device_sn)
            machine_command.insert(machine_command)  # Insert machine_command to the database

    def update_device(self, sn, device_status):
        if WebSocketPool.get_device_status(sn) is not None:
            WebSocketPool.remove_device_status(sn)
            WebSocketPool.add_device_and_status(sn, device_status)
        else:
            WebSocketPool.add_device_and_status(sn, device_status)