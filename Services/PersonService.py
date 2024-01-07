import datetime
from abc import ABC, abstractmethod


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


class PersonServiceImpl(PersonService):
    def __init__(self, person_mapper, enroll_info_service, machine_command_mapper):
        self.person_mapper = person_mapper
        self.enroll_info_service = enroll_info_service
        self.machine_command_mapper = machine_command_mapper

    def updateByPrimaryKeySelective(self, record):
        return self.person_mapper.updateByPrimaryKeySelective(record)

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

            self.machine_command_mapper.insert(machineCommand)

    def setUserToDevice2(self, deviceSn):
        userInfos = self.enroll_info_service.usersToSendDevice()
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
            self.machine_command_mapper.insert(machineCommand)
        # Continue writing similar Python code for the rest of your Java methods...
