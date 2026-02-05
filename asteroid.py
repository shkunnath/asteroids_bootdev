import circleshape, pygame, random
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid (circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20, 50)
            sub_asteroid1_vel = self.velocity.rotate(random_angle)
            sub_asteroid2_vel = self.velocity.rotate(-random_angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            sub_asteroid1= Asteroid(self.position.x, self.position.y, new_radius)
            sub_asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
            sub_asteroid1.velocity = sub_asteroid1_vel * 1.2
            sub_asteroid2.velocity = sub_asteroid2_vel * 1.2
