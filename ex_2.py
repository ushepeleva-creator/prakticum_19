class NotSleeping():
    """Represents a person trying to fall asleep"""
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


person = NotSleeping('Мистер Смит')
person.add_sheep()
person.add_sheep()
person.add_sheep()
second_person = NotSleeping('Мистер Бин', 8)
second_person.add_sheep()
second_person.add_sheep()
print(person.first_num, second_person.first_num)
