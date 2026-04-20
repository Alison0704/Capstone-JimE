import numpy as np
import matplotlib.pyplot as plt


class Node:
    def __init__(self, x, y, parent=None, cost=0.0):
        self.x = float(x)
        self.y = float(y)
        self.parent = parent
        self.cost = float(cost)


class RRTStar:
    def __init__(self, grid, start, goal,
                 step_size=8, max_iter=5000, search_radius=30):

        self.grid = grid
        self.start = Node(start[0], start[1])
        self.goal = Node(goal[0], goal[1])

        self.step_size = step_size
        self.max_iter = max_iter
        self.search_radius = search_radius

        # ensure start/goal are free (or try to snap)
        if self.grid.is_occupied(self.start.x, self.start.y):
            print("Warning: start appears occupied. Attempting to snap to nearest free pixel.")
            self._snap_to_free(self.start)

        if self.grid.is_occupied(self.goal.x, self.goal.y):
            print("Warning: goal appears occupied. Attempting to snap to nearest free pixel.")
            self._snap_to_free(self.goal)

        self.node_list = [self.start]

    # sample only free points
    def sample(self):
        h, w = self.grid.height, self.grid.width
        # try a bounded number of times to find a free sample
        for _ in range(500):
            x = np.random.randint(0, w)
            y = np.random.randint(0, h)
            if self.grid.is_free(x, y):
                return Node(x, y)
        # fallback: return goal if sampling failed (still OK)
        return Node(self.goal.x, self.goal.y)

    def is_collision_point(self, x, y):
        return self.grid.is_occupied(int(x), int(y))

    def is_collision_line(self, n1, n2):
        # use BinaryGrid.line_is_free for robust check
        return not self.grid.line_is_free(n1, n2)

    def steer(self, from_node, to_node):
        dx = to_node.x - from_node.x
        dy = to_node.y - from_node.y
        dist = np.hypot(dx, dy)
        if dist <= self.step_size:
            return Node(to_node.x, to_node.y)
        scale = self.step_size / dist
        return Node(from_node.x + dx * scale, from_node.y + dy * scale)

    def get_nearest_node(self, node_list, rand_node):
        distances = [np.hypot(n.x - rand_node.x, n.y - rand_node.y) for n in node_list]
        return node_list[np.argmin(distances)]

    def find_neighbors(self, node):
        neighbors = []
        for n in self.node_list:
            d = np.hypot(n.x - node.x, n.y - node.y)
            if d < self.search_radius:
                # ensure connection is possible
                if self.grid.line_is_free(n, node):
                    neighbors.append(n)
        return neighbors

    def choose_parent(self, neighbors, nearest, new_node):
        best = nearest
        best_cost = nearest.cost + np.hypot(new_node.x - nearest.x, new_node.y - nearest.y)
        for n in neighbors:
            d = np.hypot(new_node.x - n.x, new_node.y - n.y)
            new_cost = n.cost + d
            if new_cost < best_cost:
                best = n
                best_cost = new_cost
        new_node.parent = best
        new_node.cost = best_cost
        return new_node

    def rewire(self, new_node, neighbors):
        for n in neighbors:
            d = np.hypot(new_node.x - n.x, new_node.y - n.y)
            new_cost = new_node.cost + d
            if new_cost < n.cost and self.grid.line_is_free(new_node, n):
                n.parent = new_node
                n.cost = new_cost

    def extract_path(self, end):
        path = []
        node = end
        while node is not None:
            path.append((node.x, node.y))
            node = node.parent
        return path[::-1]

    def plan(self):
        for i in range(self.max_iter):
            rand = self.sample()
            nearest = self.get_nearest_node(self.node_list, rand)
            new = self.steer(nearest, rand)

            # collision checks
            if self.is_collision_point(new.x, new.y):
                continue
            if self.is_collision_line(nearest, new):
                continue

            neighbors = self.find_neighbors(new)
            new = self.choose_parent(neighbors, nearest, new)
            self.node_list.append(new)
            self.rewire(new, neighbors)

            # goal reached?
            if np.hypot(new.x - self.goal.x, new.y - self.goal.y) < self.step_size:
                # check final connection to true goal
                if self.grid.line_is_free(new, self.goal):
                    return self.extract_path(new)

        print("Failed after iterations.")
        return None

    def _snap_to_free(self, node, max_radius=20):
        cx, cy = int(node.x), int(node.y)
        for r in range(1, max_radius + 1):
            for dx in range(-r, r + 1):
                for dy in range(-r, r + 1):
                    x = cx + dx
                    y = cy + dy
                    if 0 <= x < self.grid.width and 0 <= y < self.grid.height and self.grid.is_free(x, y):
                        node.x = x
                        node.y = y
                        return True
        return False

    def show_tree(self, path=None):
        plt.figure(figsize=(7, 7))
        plt.imshow(self.grid.grid, cmap="gray_r")
        plt.title("RRT* Tree and Final Path")

        for n in self.node_list:
            if n.parent:
                plt.plot([n.x, n.parent.x], [n.y, n.parent.y], linewidth=0.3)

        plt.scatter([self.start.x], [self.start.y], c='blue', s=90, label='start', zorder=6)
        plt.scatter([self.goal.x], [self.goal.y], c='red', s=90, label='goal', zorder=6)

        if path:
            xs, ys = zip(*path)
            plt.plot(xs, ys, linewidth=3, c='lime', label='path')

        plt.legend()
        plt.gca().invert_yaxis()
        plt.show()
