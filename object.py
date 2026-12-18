class Object:
     def __init__(self, name, description):
         self.name = name
         self.description = description
    
     def examine(self):
           print(f"{self.name}: {self.description}")