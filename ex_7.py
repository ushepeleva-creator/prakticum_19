class TrafficLight:
    """Simulates a traffic light with sequential signal changes."""    permissible_values = ['зелёный', 'жёлтый', 'красный', 'жёлтый']

    def __init__(self):
        """Initializes traffic light with green signal at index 0."""
        self.current_signal = 'зелёный'
        self.index = 0

    def next_signal(self):
        """Changes to the next signal in the predefined sequence."""
        self.index = (self.index + 1) % len(self.permissible_values)
        self.current_signal = self.permissible_values[self.index]


traffic_light = TrafficLight()
for _ in range(5):
    traffic_light.next_signal()

print(traffic_light.current_signal)
