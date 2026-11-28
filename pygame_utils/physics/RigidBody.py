import pygame

# maybe return velocity
class RigidBody:
    def __init__ (self, x, y):
        self.x = x
        self.y = y
        self.mass = 1
        self.velY = 0
        # add velY to self.y exponentially accelerate
        # until hits max sheight-self.height
        # now to calculate velY??
        # a = gravity, v 
        self.gravity = 10
        # accenleration

    # return velocity 
    def GetVelocity (self, y, dt) -> float:
        # fix this shi
        self.velY += y + self.gravity * dt
        return self.velY
