class Dog:
    """A class representing a dog"""
    def __init__(self, name):
        """Initializes a dog instance with a given name."""
        self.name = name

    def say(self):
        """Prints the dog's bark sound ('Гаф') to the console."""
        print('Гаф')

    def __str__(self):
        """Returns the dog's name as its string representation."""
        return self.name


dogs = Dog('Шарик')
dogs.say()
print(dogs.name)
print(dogs)
