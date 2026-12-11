from room import Room

print ("== ESCAPE ROOM ==")
print ("Te encuentras en una sala maldita")

iving_room = Room("Sala", "Un sillon viejo y un reloj que no deja de sonar a las 3:15")
kitchen= Room("Cocina", "Una cocina con un olor extraño, hay un cuchillo en la mesa")

iving_room.description()
kitchen.description()