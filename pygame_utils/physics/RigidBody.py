import pygame

# maybe return velocity
class RigidBody:
    def __init__ (self, mass, isStatic):
        self.velX = 0
        self.velY = 0
        self.mass = mass
        # until hits max sheight-self.height
        # a = gravity, v 
        self.gravity = 1581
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

    def ElasticCollision (self, selfRect, other):
        otherRB = other.rigidBody
        if self.velY > 0 and selfRect.bottom > other.rect.top:
            selfRect.bottom = other.rect.top
            self.y = selfRect.centery

        if otherRB is not None and not otherRB.isStatic:
            v1, v2 = self.velY, otherRB.velY
            m1, m2 = self.mass, otherRB.mass
            totalMass = otherRB.mass + self.mass
            self.velY = ((m1 - m2)*v1 + (2*m2*v2))/ totalMass
            otherRB.velY = ((m2 - m1)*v2 + (2*m1*v1))/ totalMass
        else:
            self.velY = -self.velY

