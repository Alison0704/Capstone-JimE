import cv2
import torch
import math
import os
import warnings
warnings.filterwarnings("ignore", category=UserWarning, message=".*CUDA.*")


class ObjectDetection:
    def __init__(
        self,
        folder="images",
        fov_deg=65,
        assumed_object_height_cm=20,
        distance_threshold_cm=30
    ):
        self.folder = folder
        self.fov_deg = fov_deg
        self.assumed_height = assumed_object_height_cm
        self.distance_threshold = distance_threshold_cm

        print("Loading YOLOv5...")
        self.model = torch.hub.load("ultralytics/yolov5", "yolov5s", pretrained=True)
        print("YOLO loaded.\n")

    # -----------------------------------------------------
    # Geometry helpers
    # -----------------------------------------------------
    def compute_focal_length_px(self, image_width):
        fov_rad = math.radians(self.fov_deg)
        return (image_width / 2) / math.tan(fov_rad / 2)

    def estimate_distance_cm(self, real_height_cm, focal_px, pixel_height):
        return (real_height_cm * focal_px) / pixel_height

    def estimate_real_width_cm(self, pixel_width, distance_cm, focal_px):
        return (pixel_width * distance_cm) / focal_px

    # -----------------------------------------------------
    # Perform YOLO on a frame
    # -----------------------------------------------------
    def analyze_single_frame(self, image_path):
        img = cv2.imread(image_path)
        if img is None:
            print(f"Error: Image not found: {image_path}")
            return

        h, w = img.shape[:2]
        focal_px = self.compute_focal_length_px(w)

        results = self.model(img)
        df = results.pandas().xyxy[0]

        # Pick nearest object (largest pixel height)
        df["pixel_height"] = df["ymax"] - df["ymin"]
        nearest = df.loc[df["pixel_height"].idxmax()]

        obj_class = nearest["name"]
        pixel_height = nearest["pixel_height"]
        pixel_width = nearest["xmax"] - nearest["xmin"]

        # Distance estimation
        distance_cm = self.estimate_distance_cm(
            self.assumed_height, focal_px, pixel_height
        )

        # Width estimation
        width_cm = self.estimate_real_width_cm(pixel_width, distance_cm, focal_px)

        # Print results
        print("\n===== YOLO ANALYSIS =====")
        print(f"Image: {os.path.basename(image_path)}")
        print(f"Estimated distance: {distance_cm:.2f} cm")
        print(f"Estimated width: {width_cm:.2f} cm")

        if distance_cm <= self.distance_threshold:
            print("✔ Object is within 30 cm")
        else:
            print("✘ Object is farther than 30 cm")

        # Save annotated image instead of displaying it
        annotated = results.render()[0]
        save_path = os.path.join(self.folder, "annotated_" + os.path.basename(image_path))
        cv2.imwrite(save_path, annotated)
        print(f"Annotated image saved to: {save_path}")

    # -----------------------------------------------------
    # UI selection
    # -----------------------------------------------------
    def select_and_run(self):
        files = [
            f for f in os.listdir(self.folder)
            if f.lower().endswith((".png", ".jpg", ".jpeg"))
        ]

        if not files:
            print("No images found in folder:", self.folder)
            return

        print("=== Select an image ===")
        for i, file in enumerate(files):
            print(f"{i+1}. {file}")

        try:
            choice = int(input("Enter number: ")) - 1
        except ValueError:
            print("Invalid input.")
            return

        if choice < 0 or choice >= len(files):
            print("Invalid selection.")
            return

        image_path = os.path.join(self.folder, files[choice])
        self.analyze_single_frame(image_path)


# ---------------------------------------------------------
# Script entry point
# ---------------------------------------------------------
if __name__ == "__main__":
    detector = ObjectDetection(
        folder="images",
        fov_deg=65,
        assumed_object_height_cm=20,
        distance_threshold_cm=30,
    )
    detector.select_and_run()
