from app import db
class AccessDay(db.Model):
    def __init__(self, id=None, serial=None, name=None,
                 start_time1=None, end_time1=None,
                 start_time2=None, end_time2=None, 
                 start_time3=None, end_time3=None,
                 start_time4=None, end_time4=None,
                 start_time5=None, end_time5=None):
        self.id = id
        self.serial = serial if serial is not None else None
        self.name = name if name is not None else None
        self.start_time1 = start_time1 if start_time1 is not None else None
        self.end_time1 = end_time1 if end_time1 is not None else None
        self.start_time2 = start_time2 if start_time2 is not None else None
        self.end_time2 = end_time2 if end_time2 is not None else None
        self.start_time3 = start_time3 if start_time3 is not None else None
        self.end_time3 = end_time3 if end_time3 is not None else None
        self.start_time4 = start_time4 if start_time4 is not None else None
        self.end_time4 = end_time4 if end_time4 is not None else None
        self.start_time5 = start_time5 if start_time5 is not None else None
        self.end_time5 = end_time5 if end_time5 is not None else None

    def __str__(self):
        return f"AccessDay [id={self.id}, serial={self.serial}, name={self.name}, " \
               f"startTime1={self.start_time1}, endTime1={self.end_time1}, " \
               f"startTime2={self.start_time2}, endTime2={self.end_time2}, " \
               f"startTime3={self.start_time3}, endTime3={self.end_time3}, " \
               f"startTime4={self.start_time4}, endTime4={self.end_time4}, " \
               f"startTime5={self.start_time5}, endTime5={self.end_time5}]"
