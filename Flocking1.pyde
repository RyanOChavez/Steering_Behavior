# Ryan Chavez 
# 10/18/25
# Assignment 1 - Steering Behaviors: Writing a steering behavior for leader following. Built atop basic flocking behavior using speration, alignment and cohesion 
# Flocking - Simulates the flocking behavior of birds. Boids will steer itself based on the rules given on avoidence, alignment, and coherance

# importing both the boid and flock classes
from Boid1 import Boid
from Flock1 import Flock


flock = Flock()  # initalzing the flock class
def setup():
    size(640,360)
    leader_boid = Boid(width/2, height/2, leader = True) # creates leader of the boid 
    flock.add_boid(leader_boid) 
    for i in range(20): # creating 20 boids
        flock.add_boid(Boid(random(width), random(height))) # randomizing the position of the leader boid
        
def draw():
    background(50)
    flock.run()
    
def mousePressed():   
    flock.add_boid(Boid(mouseX, mouseY, leader = True)) # when teh user cicks, a new leader is created and then followed
