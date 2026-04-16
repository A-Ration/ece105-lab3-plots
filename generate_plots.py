"""Generate publication-quality sensor data visualizations.

This script creates synthetic temperature sensor data using NumPy
and produces scatter, histogram, and box plot visualizations saved
as PNG files.

Usage
-----
    python generate_plots.py
"""

import numpy as np
import matplotlib.pyplot as plt

DEFAULT_SEED = 1234
DEFAULT_POINTS = 200

# Intent: Build a reproducible random number generator for synthetic data.
def create_rng(seed: int = DEFAULT_SEED) -> np.random.Generator:
    return np.random.default_rng(seed=seed)

# Intent: Generate 200 timestamps on [0, 10] and two normally distributed
# temperature sensor series with distinct means and standard deviations.
def generate_sensor_data(rng: np.random.Generator, n: int = DEFAULT_POINTS):
    sensor_a = rng.normal(loc=25.0, scale=3.0, size=n)
    sensor_b = rng.normal(loc=27.0, scale=4.5, size=n)
    timestamps = rng.uniform(low=0.0, high=10.0, size=n)
    return timestamps, sensor_a, sensor_b

# Intent: Create a scatter plot of sensor readings over time with axes labels,
# title, and legend.
def plot_scatter(timestamps, sensor_a, sensor_b, output_file: str = "scatter_plot.png"):
    fig, ax = plt.subplots()
    ax.scatter(timestamps, sensor_a, color="blue", label="Sensor A")
    ax.scatter(timestamps, sensor_b, color="orange", label="Sensor B")
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Temperature (°C)")
    ax.set_title("Sensor Temperature vs Time")
    ax.legend()
    fig.tight_layout()
    fig.savefig(output_file)
    plt.close(fig)

# Intent: Create overlaid temperature histograms with transparency and mean lines.
def plot_histograms(sensor_a, sensor_b, output_file: str = "histogram_plot.png"):
    fig, ax = plt.subplots()
    ax.hist(sensor_a, bins=30, alpha=0.5, label="Sensor A")
    ax.hist(sensor_b, bins=30, alpha=0.5, label="Sensor B")
    ax.axvline(sensor_a.mean(), linestyle="dashed", linewidth=2, color="blue", label="Mean A")
    ax.axvline(sensor_b.mean(), linestyle="dashed", linewidth=2, color="orange", label="Mean B")
    ax.set_xlabel("Temperature (°C)")
    ax.set_ylabel("Frequency")
    ax.set_title("Temperature Distribution of Sensor A and B")
    ax.legend()
    fig.tight_layout()
    fig.savefig(output_file)
    plt.close(fig)

# Intent: Create a side-by-side box plot comparing both sensors and mark the combined mean.
def plot_boxplot(sensor_a, sensor_b, output_file: str = "boxplot.png"):
    fig, ax = plt.subplots()
    ax.boxplot([sensor_a, sensor_b], labels=["Sensor A", "Sensor B"])
    overall_mean = np.mean(np.concatenate([sensor_a, sensor_b]))
    ax.axhline(overall_mean, linestyle="dashed", linewidth=2, color="green", label="Overall Mean")
    ax.set_ylabel("Temperature (°C)")
    ax.set_title("Comparison of Sensor Temperature Distributions")
    ax.legend()
    fig.tight_layout()
    fig.savefig(output_file)
    plt.close(fig)

# Intent: Generate data and write all three plots to PNG files.
def main():
    rng = create_rng()
    timestamps, sensor_a, sensor_b = generate_sensor_data(rng)
    plot_scatter(timestamps, sensor_a, sensor_b)
    plot_histograms(sensor_a, sensor_b)
    plot_boxplot(sensor_a, sensor_b)

if __name__ == "__main__":
    main()
