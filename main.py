#pgzero

WIDTH = 600
HEIGHT = 450
background = Actor("background")
play = Actor("play",(300,200))
car = Actor("car",(350,360))
pista = Actor("pista")
mode = "game"

def draw():
    if mode == "menu":
        background.draw()
        play.draw()
    elif mode == "game":
        pista.draw()
        car.draw()

def update(dt):
    if keyboard.up:
        car.y -= 1
    elif keyboard.down:
        car.y += 1
    elif keyboard.right:
        car.x += 1
    elif keyboard.left:
        car.x -= 1
