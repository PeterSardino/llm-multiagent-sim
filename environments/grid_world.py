
class GridWorld:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.state = [[None for _ in range(width)] for _ in range(height)]

    def place_agent(self, agent, x, y):
        self.state[y][x] = agent
        agent.location = (x, y)

    def tick(self):
        for row in self.state:
            for entity in row:
                if entity:
                    print(entity.act())
