class State:
    def on_event(self, event, machine):
        return self

    def enter(self):
        pass

    def exit(self):
        pass

    def print_state(self):
        print(self.__class__.__name__)