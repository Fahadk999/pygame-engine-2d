import pygame

# maybe return velocity
class RigidBody:
    def __init__ (self, mass, isStatic):
        self.velX = 0
        self.velY = 0
        self.mass = mass
        # until hits max sheight-self.height
        # a = gravity, v 
        self.gravity = 981
        # self.drag = 0.0005
        self.isStatic = isStatic
        # accenleration

    # Euler Integration
    def GetLinearVelocityY (self, y, dt) -> float:
        if not self.isStatic:
            # fix this shi
            # dragForceY = -self.drag * self.velY * abs(self.velY)
            accelY = self.gravity #* (dragForceY/self.mass)
            self.velY += accelY * dt 
            y += self.velY * dt
            return y
        return 0
    # same for air resistance

    def ElasticCollision (self, other):
        # snap to ground when vle approaces 0
        otherRB = other.rigidBody
        if otherRB is not None and not otherRB.isStatic:
            totalMass = otherRB.mass + self.mass
            newVelY1 = ((self.mass - otherRB.mass)*self.velY + (2*otherRB.mass*otherRB.velY))/ totalMass
            newVelY2 = ((otherRB.mass - self.mass)*otherRB.velY + (2*self.mass*self.velY))/ totalMass
            self.velY = newVelY1
            otherRB.velY = newVelY2
        else:
            self.velY = -self.velY

