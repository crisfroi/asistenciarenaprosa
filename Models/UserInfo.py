class UserInfo:
    def __init__(self, enroll_id=None, name=None, backupnum=None, admin=None, image_path=None, record=None):
        self.enroll_id = enroll_id
        self.name = name
        self.backupnum = backupnum
        self.admin = admin
        self.image_path = image_path
        self.record = record

    def __str__(self):
        return f"UserInfo [enrollId={self.enroll_id}, name={self.name}, backupnum={self.backupnum}, admin={self.admin}, imagePath={self.image_path}, record={self.record}]"
