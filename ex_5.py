class Game:
    """Simulates a two-team game where points can be thrown and a winner determined."""
    def __init__(self, commands):
        """
        Initializes the game with two team names and sets scores to zero.

        Args:
            commands: Dictionary with keys 'command_1' and 'command_2' containing team names.
        """
        self.commands_1 = commands['command_1']
        self.commands_2 = commands['command_2']
        self.score_1 = 0
        self.score_2 = 0

    def ball_thrown(self, command, points):
        """
        Adds points to the specified team.

        Args:
            command: Team identifier (1 for first team, 2 for second team).
            points: Number of points to add.
        """
        if command == 1:
            self.score_1 += points
        else:
            self.score_2 += points

    def get_score(self):
        """
        Returns current scores for both teams.

        Returns:
            A tuple (score_1, score_2).
        """
        return (self.score_1, self.score_2)

    def get_winner(self):
        """
        Determines the winning team based on scores.

        Returns:
            Name of the winning team, or 'ничья' (tie) if scores are equal.
        """
        if self.score_1 > self.score_2:
            return self.commands_1
        elif self.score_2 > self.score_1:
            return self.commands_2
        else:
            return 'ничья'


game = Game({'command_1': 'Ютаджаз', 'command_2': 'Маями хит'})
game.ball_thrown(1, 3)
game.ball_thrown(2, 2)
game.ball_thrown(2, 3)
print(game.get_score())
game.ball_thrown(1, 3)
game.ball_thrown(1, 2)
print(game.get_score())
print(game.get_winner())
