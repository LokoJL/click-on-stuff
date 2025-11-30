import pgzrun
import random

WIDTH = 800
HEIGHT = 600
CENTER = (WIDTH // 2, HEIGHT // 2)

required_object = None
num_objects = 25
objects = []
gameover = False
gamecomplete = False

class GameObject:
    def __init__(self, kind, x, y):
        self.kind = kind
        try:
            self.actor = Actor(kind + "img")
            self.actor.x = x
            self.actor.y = y
            self.using_image = True
            self.width = self.actor.width
            self.height = self.actor.height
        except:
            self.actor = None
            self.using_image = False
            self._x = x
            self._y = y
            self.width = 60
            self.height = 60
        self.clicked = False

    @property
    def x(self):
        return self.actor.x if self.using_image else self._x

    @x.setter
    def x(self, v):
        if self.using_image:
            self.actor.x = v
        else:
            self._x = v

    @property
    def y(self):
        return self.actor.y if self.using_image else self._y

    @y.setter
    def y(self, v):
        if self.using_image:
            self.actor.y = v
        else:
            self._y = v

    def draw(self):
        if self.using_image:
            self.actor.draw()
        else:
            screen.draw.filled_circle((self.x, self.y), 28, "white")
            screen.draw.text(self.kind, (self.x - 20, self.y - 8), color="black")


    def collidepoint(self, pos):
        if self.using_image:
            return self.actor.collidepoint(pos)

        px, py = pos
        dx = px - self.x
        dy = py - self.y
        return dx*dx + dy*dy <= 30*30   


def create_objects():
    global objects, required_object

    all_types = ["paper", "bottle", "bag", "chips", "battery"]
    required_object = random.choice(all_types)

    objects = []
    for _ in range(num_objects):
        k = random.choice(all_types)
        x = random.randint(40, WIDTH - 40)
        y = random.randint(100, HEIGHT - 40)
        objects.append(GameObject(k, x, y))


def draw():
    screen.clear()
    screen.blit("/Users/apple/Desktop/python 2/recycle/images/recycling.jpg", (0, 0))
    screen.draw.text(f"Click every: {required_object}", (20, 20), fontsize=40)

    for o in objects:
        o.draw()

    if gameover:
        screen.draw.text("GAME OVER", center=CENTER, fontsize=70, color="red")
    if gamecomplete:
        screen.draw.text("YOU WIN!", center=CENTER, fontsize=70, color="yellow")


def update():
    global gamecomplete
    if gameover or gamecomplete:
        return

    if all(o.clicked or o.kind != required_object for o in objects):
        gamecomplete = True


def on_mouse_down(pos):
    global gameover

    if gameover or gamecomplete:
        return

    for o in objects:
        if not o.clicked and o.collidepoint(pos):
            if o.kind == required_object:
                o.clicked = True
            else:
                gameover = True
            return


create_objects()
pgzrun.go()
