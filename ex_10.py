class Point:
    """Represents a point in 2D space with x and y coordinates."""
    def __init__(self, x, y):
        """
        Initializes a point with given coordinates.

        Args:
            x: X-coordinate.
            y: Y-coordinate.
        """
        self.x = x
        self.y = y

    def __str__(self):
        """Returns string representation in format (x; y)."""
        return f'({self.x}; {self.y})'

    def __repr__(self):
        """Returns string representation for debugging."""
        return f'({self.x}; {self.y})'


class Segment:
    """Represents a line segment defined by two points."""
    def __init__(self, point1, point2):
        """
        Initializes a segment with two endpoints.

        Args:
            point1: First endpoint (Point object).
            point2: Second endpoint (Point object).
        """
        self.point1 = point1
        self.point2 = point2

    @property
    def one_intersection(self):
        """
        Checks if segment crosses exactly one axis (X or Y but not both).

        Returns:
            True if segment crosses exactly one axis, False otherwise.
        """
        crosses_x = (self.point1.y > 0) != (self.point2.y > 0)
        crosses_y = (self.point1.x > 0) != (self.point2.x > 0)
        return crosses_x != crosses_y

    def __str__(self):
        """Returns string representation of the segment."""
        return f'({self.point1}, {self.point2})'

    def __repr__(self):
        """Returns string representation for debugging."""
        return f'({self.point1}, {self.point2})'


class CoordinateSystem:
    """Manages a collection of segments and counts axis intersections."""

    def __init__(self):
        """Initializes an empty list to store segments."""
        self.segments = []

    def add_segment(self, segment):
        """
        Adds a segment to the coordinate system.

        Args:
            segment: Segment object to add.
        """
        self.segments.append(segment)

    def axis_intersection(self):
        """
        Counts segments that intersect either X or Y axis.

        Returns:
            Number of segments that cross at least one axis.
        """
        intersections = 0
        for segment in self.segments:
            crosses_x = (segment.point1.y > 0) != (segment.point2.y > 0)
            crosses_y = (segment.point1.x > 0) != (segment.point2.x > 0)
            if crosses_x or crosses_y:
                intersections += 1
        return intersections

    def __str__(self):
        """Returns string representation of all segments."""
        return f'{self.segments}'


p1 = Point(-2, 7)
print(p1)
p2 = Point(3, 4)
print(p2)
s1 = Segment(p1, p2)
print(s1)
print(s1.one_intersection)
xy = CoordinateSystem()
xy.add_segment(s1)
p3 = Point(2, -8)
p4 = Point(4, 16)
s2 = Segment(p3, p4)
xy.add_segment(s2)
xy.add_segment(Segment(p4, p2))
xy.add_segment(Segment(Point(-5, 3), Point(-13, -6)))
print(xy.segments)
print(xy)
print(xy.axis_intersection())
