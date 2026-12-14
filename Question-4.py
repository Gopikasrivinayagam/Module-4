import math

class cse:
    def mech(self, r):
        area = math.pi * r * r
        print("Area of the circle:", round(area, 2))

radius = float(input("Enter the radius of the circle: "))
obj = cse()
obj.mech(radius)
