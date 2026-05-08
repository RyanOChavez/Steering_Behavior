# Ryan Chavez 
# 10/18/25
# Assignment 1 - Steering Behaviors: Writing a steering behavior for leader following. Built atop basic flocking behavior using speration, alignment and cohesion 
# Boid Class
class Boid():
    def __init__(self, x, y, leader = False):
        self.acceleration = PVector(0,0)
        angle = random(TWO_PI)
        self.velocity = PVector(cos(angle), sin(angle))
        self.position = PVector(x,y)
        self.r = 4.0
        self.max_speed = 2.5 #max speed
        self.max_force = 0.1 # max steering force
        self.leader = leader # leader of boids 
        
    def run(self, boids):
        self.flock(boids)
        self.update()
        self.borders()
        self.render()
    
    def apply_force(self, force):
        self.acceleration.add(force)
    
    def flock(self, boids, leader = None): # flocking is based on seperation, alignmnet and cohesion
        #if not self.leader:
        sep = self.separate(boids) # seperation
        ali = self.align(boids) # alignment
        coh = self.cohesion(boids) # cohesion
# had issues with boids spawning on top of eachother with flocking behavior. increaded seperation to help with boids seperate and maneuver correctly      
        sep.mult(3.0) 
        ali.mult(1.0)
        coh.mult(0.1)
        
        self.apply_force(sep)
        self.apply_force(ali)
        self.apply_force(coh)
        # leader following and avoidance 
        if leader and not self.leader:
            follow = self.leading(leader)
            avoid = self.avoidance(leader)
            
            follow.mult(4.0)
            follow.mult(2.0)
            
            follow = self.leading(leader)
            follow.mult(1.5)
            self.apply_force(follow)
            self.apply_force(avoid)
    
    def update(self): # updates all positions 
        self.velocity.add(self.acceleration)
        self.velocity.limit(self.max_speed)
        self.position.add(self.velocity)
        self.acceleration.mult(0)
        
    def seek(self, target): # calculates steering force towrds target 
        desired = PVector.sub(target, self.position)
        desired.normalize()
        desired.mult(self.max_speed)
        steer = PVector.sub(desired, self.velocity)
        return steer
    
    def render(self): # spawns triangles into program
        theta = self.velocity.heading2D() + radians(90)
        fill(200,100)
        stroke(255)
        pushMatrix()
        translate(self.position.x, self.position.y)
        rotate(theta)
        beginShape(TRIANGLES)
        vertex(0, -self.r * 2)
        vertex(-self.r, self.r * 2)
        vertex(self.r, self.r * 2)
        endShape()
        popMatrix()
        
    def borders(self): # border created to follow boids where it may drifts 
        if self.position.x < -self.r:
            self.position.x = width + self.r
        if self.position.y < -self.r:
            self.position.y = height + self.r
        if self.position.x > width + self.r:
            self.position.x = -self.r
        if self.position.y > height + self.r:
            self.position.y = -self.r
    
    def separate(self, boids): # seperate boids 
        desired_separation = 65.0
        steer = PVector(0,0,0)
        count = 0
        
        for other in boids:
            d = PVector.dist(self.position, other.position)
            if d > 0 and d < desired_separation:
                diff = PVector.sub(self.position, other.position)
                diff.normalize()
                diff.div(d)
                steer.add(diff)
                count += 1
        if count > 0:
            steer.div(float(count))
        if steer.mag() > 0:
            steer.normalize()
            steer.mult(self.max_speed)
            steer.sub(self.velocity)
            steer.limit(self.max_force)
        
        return steer
    
    def align(self, boids): # caluclates the average velocity of boids 
        neighbordist = 50
        sum_of_vector = PVector(0,0)
        count = 0
        for other in boids:
            d = PVector.dist(self.position, other.position)
            if d > 0 and d < neighbordist:
                sum_of_vector.add(other.velocity)
                count += 1
        if count > 0:
            sum_of_vector.div(float(count))
            sum_of_vector.normalize()
            sum_of_vector.mult(self.max_speed)
            steer = PVector.sub(sum_of_vector, self.velocity)
            steer.limit(self.max_force)
            return steer
        else:
            return PVector(0,0)
    def cohesion(self, boids): # average position of all boids 
        neighbordist = 50
        sum_of_vector = PVector(0,0)
        count = 0
        for other in boids:
            d = PVector.dist(self.position, other.position)
            if d > 0 and d < neighbordist:
                sum_of_vector.add(other.position)
                count += 1
        if count > 0:
            sum_of_vector.div(count)
            return self.seek(sum_of_vector)
        else:
            return PVector(0,0)

# implementing leading. Leading method will create the leader boid. 
    def leading(self, leader):
        
        desired_velocity = PVector.sub(leader.position, self.position)
        distance = desired_velocity.mag()  
        
        if distance > 0:
            desired_velocity.normalize() # seek behavior 
            desired_velocity.mult(self.max_speed)   # obtaining the desired velocity for the max speed 
            steer = PVector.sub(desired_velocity, self.velocity) # arrival behavior 
            steer.limit(self.max_force)
            return steer # if a boid continues to seek, it will pass the target and turn their approach. The steer will guide boids towrd the leader
        else:
            return PVector(0,0)
    # avoidance added, leader will avoid the flock    
    def avoidance(self, leader):
        leader_seperation = 60 # amount of seperation the leader will have 
        steer = PVector(0,0) 
            
        distance = PVector.dist(self.position, leader.position) # calcualte the distance 
        if 0 < distance < leader_seperation:
            diff = PVector.sub(self.position, leader.position)
            diff.normalize()
            diff.div(distance)
            steer.add(diff)
        # steering mechanics for the leader avoidance 
        if steer.mag() > 0:
            steer.normalize()
            steer.mult(self.max_speed)
            steer.sub(self.velocity)
            steer.limit(self.max_force * 5)
        return steer
