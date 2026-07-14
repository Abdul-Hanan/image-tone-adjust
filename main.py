import cv2
import numpy as np
import os

def create_synthetic_image(height=250, width=400):
    """
    Generates a simple synthetic image with a gradient and colored shapes
    to clearly show brightness and contrast adjustments.
    """
    img = np.zeros((height, width, 3), dtype=np.uint8)

    # Horizontal gradient from black to white
    for i in range(width):
        intensity = int(255 * (i / width))
        img[:, i, :] = intensity  # Apply to all BGR channels

    # Add a red circle
    cv2.circle(img, (width // 4, height // 2), 40, (0, 0, 255), -1)

    # Add a green rectangle
    cv2.rectangle(img, (width // 2, height // 4), (3 * width // 4, 3 * height // 4), (0, 255, 0), -1)

    # Add some yellow text
    cv2.putText(img, "Test Image", (10, height - 15), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)

    return img

def adjust_brightness_contrast(image, alpha, beta):
    """
    Adjusts the brightness and contrast of an image.
    output = alpha * input + beta
    alpha: contrast control (1.0 for original contrast)
    beta: brightness control (0 for original brightness)
    """
    # cv2.convertScaleAbs does the operation output = alpha * input + beta
    # and then clamps the results to 0-255, converting to 8-bit unsigned integer.
    adjusted_image = cv2.convertScaleAbs(image, alpha=alpha, beta=beta)
    return adjusted_image

if __name__ == "__main__":
    output_dir = "output_images"
    os.makedirs(output_dir, exist_ok=True)

    print("Generating synthetic test image...")
    original_image = create_synthetic_image()
    original_path = os.path.join(output_dir, "original_image.png")
    cv2.imwrite(original_path, original_image)
    print(f"Original image saved to: {original_path}")

    # Define a range of brightness and contrast values to simulate trackbar adjustments
    # Alpha (contrast) values: <1.0 for lower contrast, >1.0 for higher contrast
    contrast_values = [0.7, 1.0, 1.3]

    # Beta (brightness) values: <0 for darker, >0 for brighter
    brightness_values = [-75, 0, 75]

    print("\nApplying brightness and contrast adjustments...")
    for alpha in contrast_values:
        for beta in brightness_values:
            adjusted_image = adjust_brightness_contrast(original_image, alpha, beta)

            # Create a descriptive filename
            filename = f"adjusted_contrast_{alpha:.1f}_brightness_{beta:+d}.png"
            filepath = os.path.join(output_dir, filename)

            cv2.imwrite(filepath, adjusted_image)
            print(f"Saved: {filepath} (Contrast: {alpha:.1f}, Brightness: {beta:+d})")

    print(f"\nProcessing complete. All adjusted images are saved in the '{output_dir}' directory.")
    print("This script ran successfully in a headless environment without any GUI windows.")