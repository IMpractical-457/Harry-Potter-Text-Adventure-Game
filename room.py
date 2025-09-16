class Room():
    def __init__(self, room_name):
        self.name = room_name
        self.description = None
        self.linked_rooms = {}
        self.entry_messages = {}
        self.character = None
        self.item = None
        self.actions = []

    def set_allowed_actions(self, actions):
        self.actions = list(actions)
        
    def get_actions(self):
        return list(self.actions)

    def set_description(self, room_description):
        self.description = room_description

    def get_description(self):
        return self.description

    def get_name(self):
        return self.name

    def get_details(self):
        print("\n" + self.name)
        print("------------------------------")
        print(self.description)
        for direction in self.linked_rooms:
            room = self.linked_rooms[direction]
            print("The " + room.get_name() + " is " + direction.capitalize())

    def link_room(self, room_to_link, direction, entry_message=None):
        self.linked_rooms[direction] = room_to_link
        if entry_message:
            self.entry_messages[direction] = entry_message

    def move(self, direction):
        return self.linked_rooms.get(direction, None)

    def set_item(self, item):
        self.item = item

    def get_item(self):
        return self.item