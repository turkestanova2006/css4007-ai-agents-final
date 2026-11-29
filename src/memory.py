
class TravelMemory:

    def __init__(self):
        self.state = {
            "destination": None,
            "budget": None,
            "interests": [],
            "last_plan": None,
            "status": "waiting"
        }

    def update(self, **changes):
        self.state.update(changes)

    def get_state(self):
        return self.state.copy()

    def reset(self):
        self.__init__()
