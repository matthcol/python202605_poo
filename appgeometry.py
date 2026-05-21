from geometry import Point


p1 = Point()
p2 = Point(2.5, 12.25)
p3 = Point(x=5.5, y=8.25)

points = [p1, p2, p3]

for p in points:
    print(p)

d = p2.distance(p3)
print("distance :", d)

# p2.distance("pas un point")