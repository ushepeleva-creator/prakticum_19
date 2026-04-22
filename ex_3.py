class NotSleeping():
    """Represents a person trying to fall asleep with ability to reset sheep count."""

    def __init__(self, name, first_num=0):
        """
        Initializes a person with a name and an optional starting sheep count.

        Args:
            name: The person's name.
            first_num: Initial number of sheep counted (default 0).
        """
        self.name = name
        self.first_num = first_num

    def add_sheep(self):
        """Increments the sheep count by 1."""
        self.first_num += 1

    def lost(self):
        """Resets the sheep count to 0."""
        self.first_num = 0

    def get_count_sheeps(self):
        """
        Returns the current number of sheep counted.

        Returns:
            The current sheep count.
        """
        return self.first_num


person = NotSleeping('Мистер Смит')
person.add_sheep()
person.add_sheep()
print(person.get_count_sheeps())
person.lost()
person.add_sheep()
person.add_sheep()
person.add_sheep()
print(person.get_count_sheeps())
