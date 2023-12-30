from datetime import datetime

class MachineCommand:
    def __init__(self, id=None, serial=None, name=None, content=None,
                 status=None, send_status=None, err_count=None,
                 run_time=None, gmt_crate=None, gmt_modified=None):
        self.id = id
        self.serial = serial if serial is not None else None
        self.name = name if name is not None else None
        self.content = content if content is not None else None
        self.status = status
        self.send_status = send_status
        self.err_count = err_count
        self.run_time = run_time  # should be a datetime object
        self.gmt_crate = gmt_crate  # should be a datetime object
        self.gmt_modified = gmt_modified  # should be a datetime object

    def __str__(self):
        return f"MachineCommand [id={self.id}, serial={self.serial}, name={self.name}, content={self.content}, " \
               f"status={self.status}, sendStatus={self.send_status}, errCount={self.err_count}, runTime={self.run_time}, " \
               f"gmtCrate={self.gmt_crate}, gmtModified={self.gmt_modified}]"
