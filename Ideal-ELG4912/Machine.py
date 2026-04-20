from States import *
from ObjectDetection import ObjectDetection
from PathfinderRunner import PathfinderRunner

class Machine:
    def __init__(self):
        self.state = Idle()

    def print_transition_event(self, inputs):
        print(f"[STATE] {self.state.__class__.__name__}")
        self.state = self.state.on_event(inputs, self)
        print(f"[NEXT ] {self.state.__class__.__name__}\n")

    def event(self, inputs):
        self.state = self.state.on_event(inputs, self)

    def get_state_name(self):
        return self.state.print_state()

    def run_object_detection(self):
        if isinstance(self.state, Navigate):
            detector = ObjectDetection(
                folder="images",
                fov_deg=65,
                assumed_object_height_cm=20,
                distance_threshold_cm=30,
            )
            detector.select_and_run()
        else:
            print("This is not the correct state to run object detection.")

    def run_path_finding(self):
        if isinstance(self.state, Pathfinding):
            PathfinderRunner().run()
        else:
            print("This is not the correct state to run path finding.")

def case1():
    #region Case: Idle -> StartUp -> Pathfinding -> Navigate -> Reached
    m = Machine()
    print("--------------------")
    #Idle
    m.get_state_name()
    print("--------------------")

    #Idle -> expected: StartUp
    m.event({"startSignal": 1})
    m.get_state_name()
    print("--------------------")

    # StartUp -> expected: Pathfinding
    m.event({"findPath": 1, "screenInactive30s": 0})
    m.get_state_name()
    m.run_object_detection()
    m.run_path_finding()
    print("--------------------")

    # Pathfinding -> expected: Navigate
    m.event({"batteryLow": 0, "readyToMove": 1})
    m.get_state_name()
    m.run_object_detection()
    m.run_path_finding()
    print("--------------------")

    # Navigate -> expected: Reached
    m.event({"destinationReached": 1})
    m.get_state_name()
    m.run_object_detection()
    m.run_path_finding()
    # endregion

def case2():
    #region Case: Idle -> StartUp -> Pathfinding -> LowBattery -> Pathfinding -> Navigate -> Idle
    m = Machine()
    print("--------------------")
    #Idle
    m.get_state_name()
    print("--------------------")

    #Idle -> expected: StartUp
    m.event({"startSignal": 1})
    m.get_state_name()
    print("--------------------")

    # StartUp -> expected: Pathfinding
    m.event({"findPath": 1, "screenInactive30s": 0})
    m.get_state_name()
    m.run_object_detection()
    m.run_path_finding()
    print("--------------------")

    # Pathfinding -> expected: LowBattery
    m.event({"batteryLow": 1, "readyToMove": 1})
    m.get_state_name()
    m.run_object_detection()
    m.run_path_finding()
    print("--------------------")

    # LowBattery -> expected: Navigate
    m.event({"readyToMove": 1})
    m.get_state_name()
    m.run_object_detection()
    m.run_path_finding()
    print("--------------------")

    # Navigate -> expected: Reached
    m.event({"destinationReached": 1})
    m.get_state_name()
    m.run_object_detection()
    m.run_path_finding()
    print("--------------------")

    # Reached -> expected: Idle
    m.event({"atChargingStation": 1})
    m.get_state_name()
    m.run_object_detection()
    m.run_path_finding()
    print("--------------------")


def main():
    case2()
if __name__ == "__main__":
    main()
