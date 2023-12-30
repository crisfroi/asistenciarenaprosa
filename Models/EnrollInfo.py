class EnrollInfo:
    def __init__(self, id=None, enroll_id=None, backupnum=None, image_path=None, signatures=None):
        self.id = id
        self.enroll_id = enroll_id
        self.backupnum = backupnum
        self.image_path = image_path
        self.signatures = signatures if signatures is not None else None

    def __str__(self):
        return f"EnrollInfo [id={self.id}, enrollId={self.enroll_id}, backupnum={self.backupnum}, imagePath={self.image_path}, signatures={self.signatures}]"
