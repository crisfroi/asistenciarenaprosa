from app import db

class Device(db.Model):
    def __init__(self, id=None, serial_num=None, status=None):
        self.id = id
        self.serial_num = serial_num if serial_num is not None else None
        self.status = status

    def __str__(self):
        return f"Device [id={self.id}, serialNum={self.serial_num}, status={self.status}]"
