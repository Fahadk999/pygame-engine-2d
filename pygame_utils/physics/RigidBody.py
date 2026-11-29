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
        self.velY += self.gravity * dt * self.mass
        y += self.velY * dt
        return y

    def GetLinearVelocityX (self, x, dt) -> float:
        pass
    # same for air resistance

    def ElasticCollision (self, other):
        otherRB = other.rigidBody
        if otherRB is not None:
            totalMass = otherRB.mass + self.mass
            newVelY1 = ((self.mass - otherRB.mass)*self.velY + (2*otherRB.mass*otherRB.velY))/ totalMass
            newVelY2 = ((otherRB.mass - self.mass)*otherRB.velY + (2*self.mass*self.velY))/ totalMass
            self.velY = newVelY1
            otherRB.velY = newVelY2
        else:
            self.velY = -self.velY

