import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

class BinaryGrid:
    def __init__(self, grid: np.ndarray):
        if grid.ndim != 2:
            raise ValueError("BinaryGrid expects a 2D array")

        # grid values: 0 = free, 1 = occupied
        self.grid = grid.astype(np.uint8)
        self.height, self.width = self.grid.shape

    # -------------- GETTERS ----------------
    def is_free(self, x: float, y: float) -> bool:
        ix, iy = int(x), int(y)

        if ix < 0 or iy < 0 or ix >= self.width or iy >= self.height:
            return False

        return self.grid[iy, ix] == 0

    def is_occupied(self, x: float, y: float) -> bool:
        return not self.is_free(x, y)

    #-------------- OBSTACLE UPDATE --------------
    def set_obstacle(self, x: float, y: float, radius: int = 0):
        cx, cy = int(x), int(y)

        if radius <= 0:
            if 0 <= cy < self.height and 0 <= cx < self.width:
                self.grid[cy, cx] = 1
            return

        r2 = radius * radius
        for iy in range(cy - radius, cy + radius + 1):
            for ix in range(cx - radius, cx + radius + 1):
                if 0 <= iy < self.height and 0 <= ix < self.width:
                    if (ix - cx)**2 + (iy - cy)**2 <= r2:
                        self.grid[iy, ix] = 1

    def clear_obstacle(self, x: float, y: float, radius: int = 0):
        cx, cy = int(x), int(y)
        if radius <= 0:
            if 0 <= cy < self.height and 0 <= cx < self.width:
                self.grid[cy, cx] = 0
            return
        r2 = radius * radius
        for iy in range(cy - radius, cy + radius + 1):
            for ix in range(cx - radius, cx + radius + 1):
                if 0 <= iy < self.height and 0 <= ix < self.width:
                    if (ix - cx)**2 + (iy - cy)**2 <= r2:
                        self.grid[iy, ix] = 0

    def add_rect_obstacle(self, x1: int, y1: int, x2: int, y2: int):
        xmin, xmax = sorted((int(x1), int(x2)))
        ymin, ymax = sorted((int(y1), int(y2)))

        xmin = max(0, xmin)
        xmax = min(self.width - 1, xmax)
        ymin = max(0, ymin)
        ymax = min(self.height - 1, ymax)

        self.grid[ymin:ymax + 1, xmin:xmax + 1] = 1


    # -------------- LINE OF SIGHT ----------------
    def line_is_free(self, p1, p2) -> bool:
        if hasattr(p1, "x"):
            x1, y1 = int(p1.x), int(p1.y)
        else:
            x1, y1 = map(int, p1)

        if hasattr(p2, "x"):
            x2, y2 = int(p2.x), int(p2.y)
        else:
            x2, y2 = map(int, p2)

        dx = abs(x2 - x1)
        dy = abs(y2 - y1)
        sx = 1 if x1 < x2 else -1
        sy = 1 if y1 < y2 else -1
        err = dx - dy

        while True:
            if not self.is_free(x1, y1):
                return False
            if x1 == x2 and y1 == y2:
                break

            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x1 += sx
            if e2 < dx:
                err += dx
                y1 += sy

        return True

    # -------------- LOADING ----------------
    @staticmethod
    def load_png(path: str, invert: bool | None = None, threshold: int = 200):
        im = Image.open(path).convert("RGBA")
        arr = np.array(im).astype(np.uint8)

        R = arr[:, :, 0].astype(np.float32)
        G = arr[:, :, 1].astype(np.float32)
        B = arr[:, :, 2].astype(np.float32)
        A = arr[:, :, 3].astype(np.float32)

        luminance = 0.2126 * R + 0.7152 * G + 0.0722 * B

        occupied_guess = (A > 0) & (luminance < threshold)

        grid = occupied_guess.astype(np.uint8)
        if invert is None:
            if grid.mean() > 0.6:
                grid = 1 - grid  # invert
        elif invert:
            grid = 1 - grid
        print(f"BinaryGrid: size={grid.shape}")

        return BinaryGrid(grid)

    # -------------- VISUALIZATION ----------------
    def show_map(self, cmap: str = "gray_r", title: str = "Map (white=free)"):
        plt.figure(figsize=(6, 6))
        plt.imshow(self.grid, cmap=cmap)
        plt.gca().invert_yaxis()
        plt.title(title)
        plt.show()

    def show_map_with_points(self, points, cmap: str = "gray_r", title: str = "Map with points"):
        plt.figure(figsize=(6, 6))
        plt.imshow(self.grid, cmap=cmap)
        plt.gca().invert_yaxis()
        if points:
            xs, ys = zip(*points)
            plt.scatter(xs, ys, c='red', s=80, edgecolors='black', linewidths=1.2, zorder=5)
        plt.title(title)
        plt.show()
