import math

class Shape:

    def calculate_area(self):
        pass

    def calculate_perimeter(self):
        pass

class Circle(Shape):

    def __init__(self, r):
        self.r = r

    def calculate_area(self):
        return 2 * math.pi * self.r

    def calculate_perimeter(self):
        return math.pi * self.r ** 2

