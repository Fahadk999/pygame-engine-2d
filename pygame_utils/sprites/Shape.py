import pygame
from pygame_utils.physics.RigidBody import RigidBody
# later make controler indep of shape class
class Shape:                                                                       # RigibBodyBool 
    def __init__ (self, x, y, width, height, color=pygame.Color("red"), isCircle=False, RB=False, mass=1, isStatic=False):
        self.x, self.y = float(x), float(y)
        self.isCircle = isCircle
        self.color = color
        self.width, self.height = width, height
        self.surface = pygame.Surface((width, height), pygame.SRCALPHA)
        self.rect = self.surface.get_rect(center=(self.x, self.y))
        self.speed = 1000
        self.rigidBody = RigidBody(mass, isStatic) if RB else None

        # Player controller for wasd
        self.playerCtrler = False
        self.isImg = False # will implement later

        if self.isCircle:
            radius = min(width, height)//2
            center = (self.width//2, self.height//2)
            pygame.draw.circle(self.surface, self.color, center, radius)
        else:
            self.surface.fill(self.color)

    @classmethod
    def Circle (cls, x, y, radius, color=pygame.Color("red"), RB=False, mass=1, isStatic=False):
        diameter = radius*2
        return cls(x, y, diameter, diameter, color, isCircle=True, RB=RB, mass=mass, isStatic=isStatic)

    @classmethod
    def Rectangle (cls, x, y, width, height, color=pygame.Color("red"), RB=False, mass=1, isStatic=False):
        return cls(x, y, width, height, color, isCircle=False, RB=RB, mass=mass, isStatic=isStatic)

    @classmethod
    def Square (cls, x, y, sideLength, color=pygame.Color("red"), RB=False, mass=1, isStatic=False):
        return cls(x, y, sideLength, sideLength, color, isCircle=False, RB=RB, mass=mass, isStatic=isStatic)

    def Draw (self, screen):
        screen.blit(self.surface, self.rect)

    def Update (self, dt): 
        # Make sure dt/1000 when using aka its seconds not ms
        if self.playerCtrler:
            self.Contoller(dt)
        if self.rigidBody is not None and not self.rigidBody.isStatic:
            self.y = self.rigidBody.GetLinearVelocityY(self.y, dt)

        self.rect.center = (round(self.x), round(self.y))

    def Contoller (self, dt):
        keys = pygame.key.get_pressed()
        dx, dy = 0, 0
        if (keys[pygame.K_UP] or keys[pygame.K_w]):
            dy = -1
        if (keys[pygame.K_DOWN] or keys[pygame.K_s]):
            dy = 1
        if (keys[pygame.K_LEFT] or keys[pygame.K_a]):
            dx = -1
        if (keys[pygame.K_RIGHT] or keys[pygame.K_d]):
            dx = 1

        self.x += dx * self.speed * dt
        self.y += dy * self.speed * dt

        self.rect.center = (round(self.x), round(self.y))
    
#     def CollideRect(self, other):
#         return self.rect.colliderect(other.rect)
# 
#     def ElasticCollision(self, other):
#         if not self.CollideRect(other):
#             return
#         if self.rigidBody is None:
#             return
# 
#         other_rb = other.rigidBody
# 
#         # Push self above floor if falling downward into it
#         if self.rigidBody.velY > 0 and self.rect.bottom > other.rect.top:
#             self.rect.bottom = other.rect.top
#             self.y = self.rect.centery
# 
#         if other_rb is None or other_rb.isStatic:
#             self.rigidBody.velY = -abs(self.rigidBody.velY)
#         else:
#             total_mass = self.rigidBody.mass + other_rb.mass
#             v1, v2 = self.rigidBody.velY, other_rb.velY
#             m1, m2 = self.rigidBody.mass, other_rb.mass
#             self.rigidBody.velY = ((m1 - m2) * v1 + 2 * m2 * v2) / total_mass
#             other_rb.velY = ((m2 - m1) * v2 + 2 * m1 * v1) / total_mass
