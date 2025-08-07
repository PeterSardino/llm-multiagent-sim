
from agents.base_agent import Agent
from environments.grid_world import GridWorld

def run():
    env = GridWorld(5, 5)
    alice = Agent("Alice", "farmer")
    bob = Agent("Bob", "merchant")
    env.place_agent(alice, 1, 1)
    env.place_agent(bob, 3, 3)

    print(alice.think())
    print(bob.communicate(alice))
    env.tick()

if __name__ == '__main__':
    run()
