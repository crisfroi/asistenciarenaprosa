# class EnrollInfo:
#     def __init__(self, id=None, enroll_id=None, backupnum=None, image_path=None, signatures=None):
#         self.id = id
#         self.enroll_id = enroll_id
#         self.backupnum = backupnum
#         self.image_path = image_path
#         self.signatures = signatures if signatures is not None else None
#
#     def __str__(self):
#         return f"EnrollInfo [id={self.id}, enrollId={self.enroll_id}, backupnum={self.backupnum}, imagePath={self.image_path}, signatures={self.signatures}]"
from app import db
#
# from sqlalchemy import create_engine, Column, Integer, String, Text
# from sqlalchemy.orm import sessionmaker
# from sqlalchemy.ext.declarative import declarative_base
#
# engine = create_engine('sqlite:///database.db')
# Session = sessionmaker(bind=engine)
# Base = declarative_base()


class EnrollInfo(db.Model):
    __tablename__ = 'enrollinfo'

    id = db.Column(db.Integer, primary_key=True)
    enroll_id = db.Column(db.Integer)
    backupnum = db.Column(db.Integer)
    imagepath = db.Column(db.String)
    signatures = db.Column(db.Text)

    def __str__(self):
        return "EnrollInfo [id={}, enroll_id={}, backupnum={}, imagepath={}, signatures={}]".format(self.id,
                                                                                                    self.enroll_id,
                                                                                                    self.backupnum,
                                                                                                    self.imagepath,
                                                                                                    self.signatures)

    # 插入新的记录


def insert_enroll_info(enroll_id, backupnum, imagepath, signatures):
    info = EnrollInfo(enroll_id=enroll_id, backupnum=backupnum, imagepath=imagepath, signatures=signatures)
    session = db.Session()
    session.add(info)
    session.commit()


# 查询所有记录
# def get_all_enroll_info():
#     session = db.Session()
#     return session.query(EnrollInfo).all()
def get_all_enroll_info():
    return EnrollInfo.query.all()

# 根据主键查询记录
def get_enroll_info_by_id(id):
    session = db.Session()
    return session.query(EnrollInfo).get(id)


# 根据enroll_id查询记录
def get_enroll_info_by_enroll_id(enroll_id):
    session = db.Session()
    return session.query(EnrollInfo).filter_by(enroll_id=enroll_id).first()


# 更新记录
def update_enroll_info(id, enroll_id, backupnum, imagepath, signatures):
    session = db.Session()
    info = session.query(EnrollInfo).get(id)
    if info:
        info.enroll_id = enroll_id
        info.backupnum = backupnum
        info.imagepath = imagepath
        info.signatures = signatures
        session.commit()

    # 删除记录


def delete_enroll_info(id):
    session = db.Session()
    info = session.query(EnrollInfo).get(id)
    if info:
        session.delete(info)
        session.commit()