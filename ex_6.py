class Point:
    """Represents a point in 2D space with geometric operations."""
    def __init__(self, coords=(0, 0)):
        """
        Initializes a point with x and y coordinates.

        Args:
            coords: Tuple (x, y) with default (0, 0).
        """
        self.x = coords[0]
        self.y = coords[1]

    def get_x(self):
        """Returns the x-coordinate."""
        return self.x

    def get_y(self):
        """Returns the y-coordinate."""
        return self.y

    def distance(self, other):
        """
        Calculates Euclidean distance to another point.

        Args:
            other: Another Point object.

        Returns:
            Euclidean distance between points.
       """
        return ((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5

    def sum(self, other):
        """
        Adds coordinates of another point and returns a new Point.

        Args:
            other: Another Point object.

        Returns:
            A new Point at the summed coordinates.
        """
        new_x = self.x + other.x
        new_y = self.y + other.y
        return Point((new_x, new_y))

    def __str__(self):
        """Returns string representation in format (x,y)."""
        return "({},{})".format(self.x, self.y)


point_1 = Point()
point_2 = Point((3, 7))
print(point_1.get_x(), point_1.get_y(), point_1.distance(point_2), point_1.sum(point_2))
