class User:
    """Manages user data with ID, nickname, name components, and gender."""
    def __init__(self, id, nick_name, first_name, last_name='', middle_name='', gender=''):
        """
        Initializes a user with required and optional fields.

        Args:
            id: User's unique identifier.
            nick_name: User's login/nickname.
            first_name: User's first name.
            last_name: User's last name (optional).
            middle_name: User's middle name (optional).
            gender: User's gender (optional).
        """
        self.id = id
        self.nick_name = nick_name
        self.first_name = first_name
        self.last_name = last_name
        self.middle_name = middle_name
        self.gender = gender

    def update(self, id=0, last_name='', middle_name='', gender=''):
        """
        Updates user's optional fields if new non-empty values are provided.

        Args:
           id: New ID (if non-zero).
           last_name: New last name (if non-empty).
           middle_name: New middle name (if non-empty).
           gender: New gender (if non-empty).
        """
        if id:
            self.id = id
        if last_name:
            self.last_name = last_name
        if middle_name:
            self.middle_name = middle_name
        if gender:
            self.gender = gender

    def __str__(self):
        """
        Returns formatted string with user's ID, login, full name, and gender.

        Returns:
            A formatted string containing user information.
        """
        person = []
        if self.last_name:
            person.append(self.last_name)
        if self.first_name:
            person.append(self.first_name)
        if self.middle_name:
            person.append(self.middle_name)
        name = ' '.join(person)
        result = f'ID:{self.id}, LOGIN:{self.nick_name}, NAME:{name}'
        if self.gender:
            result += f', GENDER:{self.gender}'
        return result


user_1 = User(9, 'list', 'Filipp')
user_2 = User(3, 'abc', 'Polina', gender='Female')
user_1.update(id=1, last_name='Darac', middle_name='', gender='Male')
print(user_1)
print(user_2)
