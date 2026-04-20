from State import State

class Idle(State):
    def on_event(self, inputs, machine):
        #startSignal = 1 -> StartUp
        if inputs.get("startSignal") == 1:
            return StartUp()

        #Negative test -> remain Idle
        return self

    def print_state(self):
        return print("Idle")

class StartUp(State):
    def on_event(self, inputs, machine):
        #findPath = 1 AND screenInactive30s = 0 -> Pathfinding
        if inputs.get("findPath") == 1 and inputs.get("screenInactive30s") == 0:
            return Pathfinding()

        #screenInactive30s = 1 -> Idle
        if inputs.get("screenInactive30s") == 1:
            return Idle()

        return self

    def print_state(self):
        print("StartUp")

class Pathfinding(State):
    def on_event(self, inputs, machine):
        #readyToMove = 1 AND batteryLow = 0 -> Navigate
        if inputs.get("readyToMove") == 1 and inputs.get("batteryLow") == 0:
            return Navigate()

        #batteryLow = 1 -> LowPower
        if inputs.get("batteryLow") == 1:
            return LowPower()

        return self

    def print_state(self):
        print("Pathfinding")

class Navigate(State):
    def on_event(self, inputs, machine):
        #cancelSignal = 1 -> Cancel
        if inputs.get("cancelSignal") == 1:
            return Cancel()

        #destinationReached = 1 -> Reached
        if inputs.get("destinationReached") == 1:
            return Reached()

        #objectFound = 1 -> Obstructed
        if inputs.get("objectFound") == 1:
            return Obstructed()

        return self

    def print_state(self):
        print("Navigate")

class Obstructed(State):
    def on_event(self, inputs, machine):
        #mapUpdated = 1 -> Pathfinding
        if inputs.get("mapUpdated") == 1:
            return Pathfinding()

        return self

    def print_state(self):
        print("Obstructed")

class Cancel(State):
    def on_event(self, inputs, machine):
        #findPath = 1 -> Pathfinding
        if inputs.get("findPath") == 1:
            return Pathfinding()

        return self

    def print_state(self):
        print("Cancel")

class Reached(State):
    def on_event(self, inputs, machine):
        #atChargingStation=0 AND findPath=1 -> Pathfinding
        if inputs.get("atChargingStation") == 0 and inputs.get("findPath") == 1:
            return Pathfinding()

        #atChargingStation = 1 -> Idle
        if inputs.get("atChargingStation") == 1:
            return Idle()

        return self

    def print_state(self):
        print("Reached")

class LowPower(State):
    def on_event(self, inputs, machine):
        #readyToMove = 1 -> Navigate
        if inputs.get("readyToMove") == 1:
            return Navigate()
        return self

    def print_state(self):
        print("LowPower")
