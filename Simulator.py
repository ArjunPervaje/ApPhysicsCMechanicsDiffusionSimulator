import turtle
import random
import math

# Physics constants
boltzmann_constant = 1.380649e-23
temperature = 300           # Kelvin
dynamic_viscosity = 0.001   # Pa·s (water at room temp)
radius = 1e-8               # particle radius in meters (10 nm)
diffusion_coefficient = boltzmann_constant * temperature / (6 * math.pi * dynamic_viscosity * radius)

# Simulation parameters
NUM_PARTICLES = 1000
dt = 0.0000075               # time step in seconds (increase for larger steps)
SCALE = 1e9                 # conversion: 1 pixel = 1 nm
FRAME_DELAY_MS = 200        # milliseconds between frames (Increase for slower animation)
show_trails = False         # set to True to show particle trails

# Calculated step length
step_sigma = math.sqrt(2 * diffusion_coefficient * dt) * SCALE

# Screen settings
screen = turtle.Screen()
screen.title("Diffusion Simulator")
screen.bgcolor("white")
screen.tracer(0)

# particle setup
particles = []
for _ in range(NUM_PARTICLES):
    t = turtle.Turtle()
    t.shape("circle")
    t.shapesize(0.25)
    t.penup()
    t.color("blue")
    t.goto(0, 0) # start at the center
    particles.append(t)

# Simulation loop
def step():
    for p in particles:
        if show_trails:
            p.pendown()
        x, y = p.position()
        p.goto(x + random.gauss(0, step_sigma), y + random.gauss(0, step_sigma))
    screen.update()
    screen.ontimer(step, FRAME_DELAY_MS)

step()
screen.mainloop()
