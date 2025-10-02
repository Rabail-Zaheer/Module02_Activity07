import cv2
import numpy as np

# ---------------- Utility Function ---------------- #
def apply_color_filter(image, filter_type, intensity=50):
    """
    Apply the specified color filter to the image.
    Args:
        image (np.array): The input image.
        filter_type (str): Type of filter ('red_tint', 'increase_red', etc.).
        intensity (int): Value to increase or decrease channel intensity.
    Returns:
        np.array: The filtered image.
    """
    filtered_image = image.copy()

    if filter_type == "red_tint":
        filtered_image[:, :, 0] = 0  # Blue
        filtered_image[:, :, 1] = 0  # Green

    elif filter_type == "blue_tint":
        filtered_image[:, :, 1] = 0  # Green
        filtered_image[:, :, 2] = 0  # Red

    elif filter_type == "green_tint":
        filtered_image[:, :, 0] = 0  # Blue
        filtered_image[:, :, 2] = 0  # Red

    elif filter_type == "increase_red":
        filtered_image[:, :, 2] = cv2.add(filtered_image[:, :, 2], intensity)

    elif filter_type == "decrease_blue":
        filtered_image[:, :, 0] = cv2.subtract(filtered_image[:, :, 0], intensity)

    elif filter_type == "increase_green":
        filtered_image[:, :, 1] = cv2.add(filtered_image[:, :, 1], intensity)

    elif filter_type == "decrease_red":
        filtered_image[:, :, 2] = cv2.subtract(filtered_image[:, :, 2], intensity)

    return filtered_image


# ---------------- Save Image Function ---------------- #
def save_image(image):
    """
    Allow the user to save the filtered image.
    Saves with a safe filename in the same folder.
    """
    filename = input("Enter a name for the image (without extension): ")
    filename = "".join(c for c in filename if c.isalnum() or c in ('_', '-'))

    if not filename:
        filename = "filtered_image"

    cv2.imwrite(f"{filename}.png", image)
    print(f"✅ Image saved as {filename}.png in the current folder")


# ---------------- Main Interactive Function ---------------- #
def interactive_color_filter(image_path):
    """
    Interactive activity for real-time color filter application.
    Students press keys to apply filters dynamically.
    """
    image = cv2.imread(image_path)

    if image is None:
        print(f"❌ Error: Could not load image '{image_path}'")
        return

    print("\n--- Real-Time Color Filter Controls ---")
    print("r - Apply Red Tint")
    print("b - Apply Blue Tint")
    print("g - Apply Green Tint")
    print("i - Increase Red Intensity")
    print("d - Decrease Blue Intensity")
    print("↑ (up arrow) - Increase Green Intensity")
    print("↓ (down arrow) - Decrease Red Intensity")
    print("s - Save current image")
    print("q - Quit\n")

    filter_type = None

    while True:
        if filter_type:
            filtered_image = apply_color_filter(image, filter_type)
        else:
            filtered_image = image.copy()

        cv2.imshow("Filtered Image", filtered_image)

        key = cv2.waitKey(0) & 0xFF

        if key == ord('r'):
            filter_type = "red_tint"
        elif key == ord('b'):
            filter_type = "blue_tint"
        elif key == ord('g'):
            filter_type = "green_tint"
        elif key == ord('i'):
            filter_type = "increase_red"
        elif key == ord('d'):
            filter_type = "decrease_blue"
        elif key == 82:  # Up arrow
            filter_type = "increase_green"
        elif key == 84:  # Down arrow
            filter_type = "decrease_red"
        elif key == ord('s'):
            save_image(filtered_image)
        elif key == ord('q'):
            print("👋 Exiting program...")
            break
        else:
            print("⚠️ Invalid key! Use r, b, g, i, d, ↑, ↓, s, or q.")

    cv2.destroyAllWindows()


# ---------------- Run ---------------- #
# Make sure you have example.jpg in the SAME folder as this script
interactive_color_filter("example.jpg")
