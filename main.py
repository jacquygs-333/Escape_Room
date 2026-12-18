from room import Room
from object import Object

print ("== ESCAPE ROOM ==")
print ("Te encuentras en una sala maldita")

living_room = Room("Sala", "Un sillon viejo y un reloj que no deja de sonar a las 3:15")
kitchen= Room("Cocina", "Una cocina con un olor extraño, hay un cuchillo en la mesa")
atic= Room("Atico", "Un atico oscuro, con una ventana rota y un cofre cerrado")

living_room.connect("norte", kitchen)
kitchen.connect("sur", living_room)
kitchen.connect("abajo", atic)
atic.connect("arriba", kitchen)

living_room.add_object(Object("Llave", "Una llave oxidada que parece abrir algo"))
kitchen.add_object(Object("Cuchillo", "Un cuchillo afilado con manchas de sangre"))  

living_room.describe()
kitchen.describe()