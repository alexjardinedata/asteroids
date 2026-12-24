from constants import PLAYER_RADIUS
from circleshape import CircleShape

class Player(CircleShape):
    def __init__(self, x: float, y: float)-> None:
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0.0 