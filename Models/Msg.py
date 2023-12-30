class Msg:
    def __init__(self, code=0, msg='', extend=None):
        self.code = code
        self.msg = msg
        self.extend = extend if extend is not None else {}

    @staticmethod
    def success():
        return Msg(100, "Success!")

    @staticmethod
    def fail():
        return Msg(200, "Fail!")

    def add(self, key, value):
        self.extend[key] = value
        return self
