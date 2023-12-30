class AccessWeek:
    def __init__(self, id=None, serial=None, name=None,
                 monday=None, tuesday=None,
                 wednesday=None, thursday=None,
                 friday=None, saturday=None,
                 sunday=None):
        self.id = id
        self.serial = serial if serial is not None else None
        self.name = name if name is not None else None
        self.monday = monday
        self.tuesday = tuesday
        self.wednesday = wednesday
        self.thursday = thursday
        self.friday = friday
        self.saturday = saturday
        self.sunday = sunday

    def __str__(self):
        return f"AccessWeek [id={self.id}, serial={self.serial}, name={self.name}, " \
               f"monday={self.monday}, tuesday={self.tuesday}, " \
               f"wednesday={self.wednesday}, thursday={self.thursday}, " \
               f"friday={self.friday}, saturday={self.saturday}, " \
               f"sunday={self.sunday}]"
