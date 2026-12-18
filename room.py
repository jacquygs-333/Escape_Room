
class Room:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.objects = []
        self.exits = {}  
        
    def add_object(self, object):
        self.objects.append(object)
        
    def take_object(self, num):
        return self.objects.pop(num - 1)
    
    def connect(self, direction, other_room):
        self.exits[direction] = other_room
            
    def describe(self):
        print(f"\n === {self.name} ===")
        print(self.description)
        if self.objects:
            names = [object.name for object in self.objects]
            print(f"Objetos en la sala: ', ',".join(names))
        print(f"Salidas: ', '', ".join(self.exits))