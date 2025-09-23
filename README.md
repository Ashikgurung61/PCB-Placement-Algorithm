# PCB Component Placement Solver

This project is a Python application that automatically determines the optimal placement of electronic components on a printed circuit board (PCB) based on a set of predefined constraints.

## Algorithm

The component placement algorithm is implemented in the `algorithm.py` file and follows a sequential, rule-based approach to find a valid and balanced layout. The process is as follows:

1.  **USB Connector Placement:** The algorithm first determines the position of the USB connector. It evaluates all possible positions along the four edges of the PCB and selects the one that is closest to the geometric center of the board.

2.  **Microcontroller (MCU) Placement:** With the USB connector in place, the algorithm searches for the best position for the microcontroller. It iterates through all possible coordinates on the board and calculates the board's center of mass for each potential placement. The position that results in a center of mass closest to the board's geometric center is chosen.

3.  **Crystal Placement:** The crystal is placed next. The algorithm searches for a position that is within a specified proximity radius of the microcontroller, while also further improving the overall balance of the board's center of mass.

4.  **MikroBUS Connectors Placement:** Finally, the two MikroBUS connectors are placed. The algorithm searches for a pair of positions on opposite edges of the board that are parallel to each other and that best balance the final center of mass of the entire board.

This multi-step process, which combines direct constraint satisfaction with optimization for a balanced center of mass, allows the algorithm to derive the final component coordinates logically.

## Installation

1.  **Create a virtual environment:**
    ```bash
    python3 -m venv venv
    ```

2.  **Activate the virtual environment:**
    *   On Windows:
        ```bash
        venv\Scripts\activate
        ```
    *   On macOS and Linux:
        ```bash
        source venv/bin/activate
        ```

3.  **Install the required libraries:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

To run the solver and generate the placement, execute the `main.py` script:

```bash
python main.py
```

The script will print the validation results to the console and save a visual representation of the final placement as `placement.png`.
