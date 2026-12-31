class Alien:

    total_aliens_created = 0

    def __init__(self, x_coordinate, y_coordinate, health = 3):

        self.x_coordinate = x_coordinate
        self.y_coordinate = y_coordinate
        self.health = health
        Alien.total_aliens_created += 1

    def hit(self):
        self.health -= 1

    def is_alive(self):

        return True if self.health > 0 else False

    def teleport(self, new_x_coordinate, new_y_coordinate):

        self.x_coordinate, self.y_coordinate = new_x_coordinate, new_y_coordinate

    def collision_detection(self, other):
        return None

def new_aliens_collection(input_array : list) -> tuple:

    empty_list = []

    for i in input_array:

        a,b = i
        empty_list.append(Alien(a, b))
    return empty_list