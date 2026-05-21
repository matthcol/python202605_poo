from geometry import Point


def test_point_distance_345():
    # given
    p2 = Point(2.5, 12.25)
    p3 = Point(x=5.5, y=8.25)
    # when
    d = p2.distance(p3)
    # then
    assert d == 5.0

def test_point_distance_self():
    # given
    p = Point(4.75, 0.1)
    # when
    d = p.distance(p)
    # then
    assert d == 0.0

    