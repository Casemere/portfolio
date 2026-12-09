class Player: #Player character
    def __init__(self, pnum=1):
        """Initialize the player object args: pnum [int] the player's id"""
        self.player_num = pnum
        self.lives = 3 # players always start with 3 lives
        self.is_large = False # player always starts small
        self.x_position = 0
        self.y_position = 0

class Entity: #Enemies
        def __init__(self, enemy_type):
            self.enemy_type = enemy_type
            self.x_position = 0
            self.y_position = 0
            self.lives = 1 

class Item: #Collectible items
    def __init__(self, item_type):
        self.item_type = item_type
        self.x_position = 0
        self.y_position = 0
        self.is_collected = False
        
