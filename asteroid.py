
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from circleshape import CircleShape
import pygame
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity*dt

    def split(self):
        self.kill()
        if ASTEROID_MIN_RADIUS >= self.radius:
            return
        else:
            log_event("asteroid_split")
            rnd_angl = random.uniform(20, 50)
            ast1 = self.velocity.rotate(rnd_angl)
            ast2 = self.velocity.rotate(-rnd_angl)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            ast11 = Asteroid(self.position.x, self.position.y,new_radius)
            ast22 = Asteroid(self.position.x, self.position.y, new_radius)
            ast11.velocity = ast1 *1.2
            ast22.velocity = ast2*1.2
