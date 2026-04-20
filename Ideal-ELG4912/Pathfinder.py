from Destination import Destination
from BinaryGrid import BinaryGrid
from RRTStar import RRTStar

#TODO Fetch destination from user in Machine Class base
#only these states can change the destination: StartUp, Cancel, Reached, LowBatter

class Pathfinder:
    def __init__(self, grid: BinaryGrid | None = None):
        self.grid = grid
        self.target = None
        self.currentLocation = Destination.CHARGING
        self.destinationReached = False

        self.readyToMove = False
        self.findPath = False
        self.path = None
        self.rrt = None

    def set_target(self, dest: Destination):
        self.target = dest

        start = self.currentLocation.coord.to_tuple()
        goal = dest.coord.to_tuple()

        self.rrt = RRTStar(
            grid=self.grid,
            start=self.currentLocation.coord.to_tuple(),
            goal=goal,
            max_iter=30000,
            step_size=35,
            search_radius=80
        )

        path = self.rrt.plan()

        if path is None:
            print("No Path found!")
            self.readyToMove = False
            self.path = None
            return

        print("Path found!")
        self.path = path
        self.readyToMove = True
