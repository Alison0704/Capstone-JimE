from Pathfinder import Pathfinder
from Destination import Destination
from BinaryGrid import BinaryGrid

class PathfinderRunner:
    def __init__(self, map_path="./images/map.png"):
        self.map_path = map_path
        self.grid = None
        self.pf = None

    def load_map(self):
        print("LOADING MAP. . .")
        self.grid = BinaryGrid.load_png(self.map_path)

    def show_obstacles(self):
        print("OBSTACLE SETUP. . .")
        points = [(d.coord.x, d.coord.y) for d in Destination]
        self.grid.show_map_with_points(points, title="Loaded map with destinations")

    def initialize_pathfinder(self):
        print("INITIALIZING PATHFINDER. . .")
        self.pf = Pathfinder(self.grid)

    def set_start(self, start_destination):
        self.pf.currentLocation = start_destination
        print(f"Start location: {self.pf.currentLocation}")

    def set_target(self, target_destination):
        print(f"Setting target: {target_destination}")
        self.pf.set_target(target_destination)

    def attempt_pathfinding(self):
        start_t = self.pf.currentLocation.to_tuple()
        goal_t = self.pf.target.coord.to_tuple()

        print("Start occupied?", self.grid.is_occupied(*start_t))
        print("Goal occupied?", self.grid.is_occupied(*goal_t))

        if self.pf.path:
            print(f"Path found! Length = {len(self.pf.path)} points")
            return True
        else:
            print("No path was found.")
            return False

    def show_tree(self):
        self.pf.rrt.show_tree(self.pf.path)

    def run(self):
        print("==========RUNNING PATHFINDER==========")
        self.load_map()
        self.show_obstacles()
        self.initialize_pathfinder()

        self.set_start(Destination.CHARGING)
        self.set_target(Destination.TABLE2)

        if self.attempt_pathfinding():
            self.show_tree()
        print("======================================")



if __name__ == "__main__":
    PathfinderRunner().run()
