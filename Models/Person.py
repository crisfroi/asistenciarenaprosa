class Person:
    def __init__(self, id=None, name=None, roll_id=None):
        self.id = id
        self.name = name if name is not None else None
        self.roll_id = roll_id

    def __str__(self):
        return f"Person [id={self.id}, name={self.name}, rollId={self.roll_id}]"
