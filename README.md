<!-- Create a README.md with these sections:
     1. Project title and one-sentence description
     2. Installation (activate ece105 conda env, pip install numpy matplotlib)
     3. Usage (python generate_plots.py)
     4. Example output (describe the three plots briefly)
     5. AI tools used and disclosure -->

# ECE 105 Lab 3: Sensor Data Plots

Generate publication-quality visualizations of synthetic temperature sensor readings using NumPy and Matplotlib.

## Installation

1. Activate the `ece105` conda environment:
   ```bash
   conda activate ece105
   ```

2. Install required dependencies:
   ```bash
   conda install numpy matplotlib
   ```
   Or if using mamba:
   ```bash
   mamba install numpy matplotlib
   ```

## Usage

Run the script from the command line:

```bash
python generate_plots.py
```

The script will generate synthetic temperature data and create a combined visualization.

## Example Output

The script produces **`sensor_analysis.png`**, a figure with three subplots:

- **Scatter plot** (left): Temperature readings from both sensors plotted over time (0–10 seconds).
  - Sensor A: blue points (mean 25°C, std 3°C)
  - Sensor B: orange points (mean 27°C, std 4.5°C)

- **Histogram** (center): Overlaid frequency distributions of temperature readings from both sensors.
  - Dashed lines mark the mean of each sensor's readings.
  - Alpha transparency (0.5) allows both histograms to be visible.

- **Box plot** (right): Side-by-side comparison of the two sensors' temperature distributions.
  - Green dashed line indicates the overall mean across both sensors.

All plots include axis labels, titles, and legends for clarity.

## AI Tools Used and Disclosure

<!-- Please describe your use of AI tools in developing and testing this script. -->