# Ryan Chavez 
# 10/18/25
# Assignment 1 - Steering Behaviors: Writing a steering behavior for leader following. Built atop basic flocking behavior using speration, alignment and cohesion 
# Flock class

class Flock:
    def __init__(self):
        self.boids = [] # creating a list for all boids 
        self.leader = None # creating the leader for all boids
    
    def run(self):
        for b in self.boids:
            b.flock(self.boids, self.leader)
            b.update()
            b.borders()
            b.render()
        
    def add_boid(self, boid):
        self.boids.append(boid)
        if boid.leader:
            self.leader = boid



        
