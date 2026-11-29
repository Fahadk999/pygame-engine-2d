import pygame

# maybe return velocity
class RigidBody:
    def __init__ (self, mass):
        self.velX = 0
        self.velY = 0
        self.mass = mass
        # until hits max sheight-self.height
        # a = gravity, v 
        self.gravity = 9.81
        # accenleration

    # Euler Integration
    def GetLinearVelocityY (self, y, dt) -> float:
        # fix this shi
        self.velY += self.gravity * dt * self.mass
        y += self.velY * dt
        return y

    # same for air resistance
