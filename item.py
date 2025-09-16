class Item():
    def __init__(self, name):
        self.name = name
        self.description = None
        self.read_text = None

    def set_description(self, description):
        self.description = description

    def get_description(self):
        return self.description

    def set_read_text(self, text):
        self.read_text = text

    def read(self):
        if self.read_text:
            return self.read_text
        return f"There's nothing to read in the {self.name}."

    def get_name(self):
        return self.name