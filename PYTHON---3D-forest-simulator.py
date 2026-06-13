from ursina import *
import random

app = Ursina()

window.title = "3D Forest Simulator"

# Ground
ground = Entity(
    model='plane',
    scale=(100,1,100),
    texture='grass',
    collider='box'
)

# Trees
trees = []

for i in range(100):
    x = random.randint(-45,45)
    z = random.randint(-45,45)

    trunk = Entity(
        model='cube',
        color=color.brown,
        position=(x,1,z),
        scale=(0.5,2,0.5)
    )

    leaves = Entity(
        model='sphere',
        color=color.green,
        position=(x,3,z),
        scale=2
    )

    trees.append((trunk, leaves))

# Animals
animals = []

for i in range(20):
    animal = Entity(
        model='cube',
        color=color.white,
        position=(
            random.randint(-40,40),
            0.5,
            random.randint(-40,40)
        ),
        scale=0.5
    )

    animals.append(animal)

# Sun
sun = DirectionalLight()
sun.look_at(Vec3(1,-1,-1))

Sky()

camera.position = (0,20,-40)
camera.rotation_x = 20

time_of_day = 0

def update():
    global time_of_day

    # Day/night cycle
    time_of_day += time.dt * 10

    sun.rotation_y = time_of_day

    # Animal movement
    for animal in animals:
        animal.x += random.uniform(-0.03,0.03)
        animal.z += random.uniform(-0.03,0.03)

app.run()
