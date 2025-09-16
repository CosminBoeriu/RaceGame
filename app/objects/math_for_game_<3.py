import math

class Vector2d:
    def __init__(self, x: float = 0, y: float = 0):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector2d(self.x + other.x, self.y + other.y)

    def __sub__(self, other): # kiss
        return Vector2d(self.x - other.x, self.y - other.y)

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __mul__(self, other: float):
        return Vector2d(self.x * other, self.y * other)

    def length(self):
        return math.sqrt(self.x ** 2 + self.y ** 2)

# sens trigonometric
class Matrix2d:
    def __init__(self, angle: float = 0):
        self.angle = angle
        self.cos_a = math.cos(angle)
        self.sin_a = math.sin(angle)

    def transform(self, v: Vector2d):
        x_new = v.x * self.cos_a - v.y * self.sin_a
        y_new = v.x * self.sin_a + v.y * self.cos_a
        return Vector2d(x_new, y_new)


# buna seara eu nu am multe lucruri in minte dar uhhhh nu stiu sa stii ca ma strivesti outin also veeau sa merg la baie dar mi e lene sa ma ridic hihi :3


myV = Vector2d(1, 2)
otherV = Vector2d(3, 4)

s = str(myV)

print((myV + otherV).x, myV)


