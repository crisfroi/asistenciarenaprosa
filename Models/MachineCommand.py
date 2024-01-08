from datetime import datetime
from app import db
# class MachineCommand:
#     def __init__(self, id=None, serial=None, name=None, content=None,
#                  status=None, send_status=None, err_count=None,
#                  run_time=None, gmt_crate=None, gmt_modified=None):
#         self.id = id
#         self.serial = serial if serial is not None else None
#         self.name = name if name is not None else None
#         self.content = content if content is not None else None
#         self.status = status
#         self.send_status = send_status
#         self.err_count = err_count
#         self.run_time = run_time  # should be a datetime object
#         self.gmt_crate = gmt_crate  # should be a datetime object
#         self.gmt_modified = gmt_modified  # should be a datetime object
#
#     def __str__(self):
#         return f"MachineCommand [id={self.id}, serial={self.serial}, name={self.name}, content={self.content}, " \
#                f"status={self.status}, sendStatus={self.send_status}, errCount={self.err_count}, runTime={self.run_time}, " \
#                f"gmtCrate={self.gmt_crate}, gmtModified={self.gmt_modified}]"

#
# from flask import Flask
# from flask_sqlalchemy import SQLAlchemy
#
# app = Flask(__name__)
# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:////tmp/test.db'  # 需要修改为您的数据库连接
# db = SQLAlchemy(app)


class MachineCommand(db.Model):
    __tablename__ = 'machine_command'
    id = db.Column(db.Integer, primary_key=True)
    serial = db.Column(db.String(80), nullable=False)
    name = db.Column(db.String(80), nullable=False)
    content = db.Column(db.String(255), nullable=False)
    status = db.Column(db.Integer, nullable=False)
    send_status = db.Column(db.Integer, nullable=False)
    err_count = db.Column(db.Integer, nullable=False)
    run_time = db.Column(db.DateTime, nullable=False)
    gmt_crate = db.Column(db.DateTime, nullable=False)
    gmt_modified = db.Column(db.DateTime, nullable=False)



    def __init__(self, content=None, name=None, status=None, send_status=None, err_count=None, serial=None, run_time=None, gmt_crate=None, gmt_modified=None):
        self.content = content
        self.name = name
        self.status = status
        self.send_status = send_status
        self.err_count = err_count
        self.serial = serial
        self.run_time = datetime.now() if run_time is None else datetime.strptime(run_time, "%Y-%m-%d %H:%M:%S")
        self.gmt_crate = datetime.now() if gmt_crate is None else datetime.strptime(gmt_crate, "%Y-%m-%d %H:%M:%S")
        self.gmt_modified = datetime.now() if gmt_modified is None else datetime.strptime(gmt_modified, "%Y-%m-%d %H:%M:%S")

    def __str__(self):
        return f"MachineCommand [id={self.id}, serial={self.serial}, name={self.name}, content={self.content}, " \
               f"status={self.status}, sendStatus={self.send_status}, errCount={self.err_count}, runTime={self.run_time}, " \
               f"gmtCrate={self.gmt_crate}, gmtModified={self.gmt_modified}]"

    # 插入数据

    def insert_machine_command(self,machine_command):
        db.session.add(machine_command)
        db.session.commit()
    def insert(self,machine_command):
        db.session.add(machine_command)
        db.session.commit()

    # 查询数据
    def select_machine_command_by_id(self,id):
        return MachineCommand.query.get(id)

    # 删除数据
    def delete_machine_command_by_id(self,id):
        machine_command = select_machine_command_by_id(id)
        db.session.delete(machine_command)
        db.session.commit()

    # 更新数据
    def update_machine_command_by_id(self,id, **kwargs):
        machine_command = select_machine_command_by_id(id)
        for key, value in kwargs.items():
            setattr(machine_command, key, value)
        db.session.commit()

    # 查找待处理的命令
    def find_pending_command(self,send_status, serial):
        def find_pending_command(send_status, serial):
            return MachineCommand.query.filter(
                MachineCommand.status == 0,
                MachineCommand.send_status == send_status,
                MachineCommand.serial == serial,
                MachineCommand.err_count != 3
            ).all()

    @staticmethod
    def add_get_one_user_command(enroll_id, backup_num, serial_num):
        message = f'{{"cmd":"getuserinfo","enrollid":{enroll_id},"backupnum":{backup_num}}}'
        machine_command = MachineCommand(message, "getuserinfo", 0, 0, 0, serial_num)
        db.session.add(machine_command)
        db.session.commit()


def insert_machine_command(machine_command):
    db.session.add(machine_command)
    db.session.commit()


# 查询数据
def select_machine_command_by_id(id):
    return MachineCommand.query.get(id)


# 删除数据
def delete_machine_command_by_id(id):
    machine_command = select_machine_command_by_id(id)
    db.session.delete(machine_command)
    db.session.commit()


# 更新数据
def update_machine_command_by_id(id, **kwargs):
    machine_command = select_machine_command_by_id(id)
    for key, value in kwargs.items():
        setattr(machine_command, key, value)
    db.session.commit()


# 查找待处理的命令
def find_pending_command(send_status, serial):
    def find_pending_command(send_status, serial):
        return MachineCommand.query.filter(
            MachineCommand.status == 0,
            MachineCommand.send_status == send_status,
            MachineCommand.serial == serial,
            MachineCommand.err_count != 3
        ).all()
