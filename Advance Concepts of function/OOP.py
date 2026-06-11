import math

class Point:
    def __init__(self, a = 0, b = 0):
        self.x = a
        self.y = b   
    
    def distance_from_orgin(self):
        return math.sqrt(self.x**2 + self.y**2) 
    
    def midpoint(p1 , p2):
        mx = (p1.x + p2.x) / 2
        my = (p1.y + p2.y) / 2
        p3 = Point(mx, my)
        return p3

    def Distance_bet_2Points(p1 , p2):
        return math.sqrt((p2.x - p1.x)**2 + (p2.y - p1.y)**2)


p1 = Point(3,4)
p2 = Point(5,6)

print(p1.Distance_bet_2Points(p2))
