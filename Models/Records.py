class Records:
    def __init__(self, id=None, enroll_id=None, records_time=None, mode=None,
                 intout=None, event=None, device_serial_num=None, temperature=None, image=None):
        self.id = id
        self.enroll_id = enroll_id
        self.records_time = records_time if records_time is not None else None
        self.mode = mode
        self.intout = intout
        self.event = event
        self.device_serial_num = device_serial_num if device_serial_num is not None else None
        self.temperature = temperature
        self.image = image if image is not None else None
