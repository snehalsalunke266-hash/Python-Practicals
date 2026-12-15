rooms = {'A': 'Dirty', 'B': 'Dirty'}
location = 'A'

while 'Dirty' in rooms.values():
    if rooms[location] == 'Dirty':
        print("Clean room", location)
        rooms[location] = 'Clean'
    else:
        location = 'B' if location == 'A' else 'A'
        print("Move to room", location)

print(rooms)
