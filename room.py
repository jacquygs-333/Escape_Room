class Room:
    def __init__(self, name, description):
        self.name = name
        self.description = description
            
    def describe(self):
        print(f"\n === {self.name} ===")
        print(self.description)