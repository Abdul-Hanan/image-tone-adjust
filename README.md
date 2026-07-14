# image-tone-adjust

Applies brightness and contrast adjustments to an image and saves the results.

This project demonstrates how to modify the brightness and contrast of an image using OpenCV and NumPy. Due to the requirement to run on a headless server without a GUI, interactive trackbars are simulated by applying a predefined set of brightness and contrast values and saving the resulting images to disk.

## How to Run

1.  **Install dependencies:**
    It's recommended to use a virtual environment.
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: `venv\Scripts\activate`
    pip install -r requirements.txt
    ```

2.  **Run the script:**
    ```bash
    python main.py
    ```

## Output

The script will generate a synthetic test image and then produce several variations of it, each with different brightness and contrast settings. These images will be saved in an `output_images/` directory created by the script.

Example output files will look like:
- `output_images/original_image.png`
- `output_images/adjusted_contrast_1.0_brightness_+0.png`
- `output_images/adjusted_contrast_0.7_brightness_-75.png`
- `output_images/adjusted_contrast_1.3_brightness_+75.png`
...and so on, covering various combinations.