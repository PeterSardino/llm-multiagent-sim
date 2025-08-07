
import uuid
from typing import List

class Agent:
    def __init__(self, name: str, role: str, memory: List[str] = None):
        self.id = str(uuid.uuid4())
        self.name = name
        self.role = role
        self.memory = memory or []
        self.goals = []
        self.tools = []
        self.location = None

    def perceive(self, environment_state):
        pass

    def think(self):
        return f"{self.name} reflects on their goals."

    def act(self):
        return f"{self.name} performs an action."

    def communicate(self, other_agent):
        return f"{self.name} says hello to {other_agent.name}"
