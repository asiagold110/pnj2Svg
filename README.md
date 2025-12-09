

# PNG to SVG Converter (High Accuracy)

A user-friendly GUI application built with Python and Tkinter to convert PNG images into high-quality SVG vector graphics. This tool uses the powerful `potrace` engine for precise and accurate tracing.

## Features

- **High-Quality Conversion**: Leverages `potrace` for professional-grade vectorization.
- **Adjustable Settings**: Fine-tune conversion parameters for optimal results:
    - **Threshold**: Control the level of detail.
    - **Turdsize**: Suppress small speckles.
    - **Alphamax**: Adjust corner detection sensitivity.
    - **Opticurve**: Optimize curves for smoother output.
- **Simple GUI**: Easy-to-use interface for file selection and conversion.
- **Progress Indicator**: Visual feedback during the conversion process.
- **Cross-Platform**: Works on Windows, macOS, and Linux (requires `potrace`).

## Screenshot

*Add a screenshot of the application here*

## Prerequisites

This application requires two main components:

1.  **Python 3.6+** with the following libraries:
    -   `tkinter` (usually included with Python)
    -   `Pillow` (for image processing)

2.  **Potrace**: A powerful vector tracing utility. You must install it separately.

### Installing Potrace

-   **Windows**: Download the installer from the official website: [potrace.sourceforge.net](http://potrace.sourceforge.net)
-   **Linux (Debian/Ubuntu)**:
    ```bash
    sudo apt-get update
    sudo apt-get install potrace
    ```
-   **macOS (using Homebrew)**:
    ```bash
    brew install potrace
    ```

## Installation

1.  Clone this repository:
    ```bash
    git clone https://github.com/YourUsername/png-to-svg-converter.git
    cd png-to-svg-converter
    ```
2.  Install the required Python package:
    ```bash
    pip install Pillow
    ```

## Usage

1.  Run the application:
    ```bash
    python pnj2Svg.py
    ```
2.  Click **"Select PNG File"** to choose your input image.
3.  Adjust the quality settings as needed.
4.  Click **"Convert to SVG"**.
5.  Choose a name and location to save your SVG file.
6.  Wait for the conversion to complete.

## Requirements

- Python 3.6+
- Pillow (`pip install Pillow`)
- Potrace (install separately based on your OS)

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---



