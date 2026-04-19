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
def plot_boxplot(sensor_a, sensor_b, ax):
    """Draw a side-by-side box plot for Sensor A and Sensor B.

    Parameters
    ----------
    sensor_a : numpy.ndarray
        Temperature readings from sensor A in Celsius.
    sensor_b : numpy.ndarray
        Temperature readings from sensor B in Celsius.
    ax : matplotlib.axes.Axes
        Axes object to modify in place.

    Returns
    -------
    None
    """
    ax.boxplot([sensor_a, sensor_b], tick_labels=["Sensor A", "Sensor B"])
    overall_mean = np.mean(np.concatenate([sensor_a, sensor_b]))
    ax.axhline(overall_mean, linestyle="dashed", linewidth=2, color="green", label="Overall Mean")
    ax.set_ylabel("Temperature (deg C)")
    ax.set_title("Comparison of Sensor Temperature Distributions")
    ax.legend()

# Create a function generate_data(seed) that returns sensor_a, sensor_b,
# and timestamps arrays with the same parameters as in the notebook.
# Use NumPy-style docstring with Parameters and Returns sections.

def generate_data(seed):
    """Generate synthetic temperature sensor readings.

    Parameters
    ----------
    seed : int
        Random number generator seed for reproducibility.

    Returns
    -------
    sensor_a : numpy.ndarray
        Temperature readings from sensor A in Celsius, shape (200,).
    sensor_b : numpy.ndarray
        Temperature readings from sensor B in Celsius, shape (200,).
    timestamps : numpy.ndarray
        Measurement timestamps in seconds, shape (200,).
    """
    rng = np.random.default_rng(seed=seed)
    sensor_a = rng.normal(loc=25.0, scale=3.0, size=200)
    sensor_b = rng.normal(loc=27.0, scale=4.5, size=200)
    timestamps = rng.uniform(low=0.0, high=10.0, size=200)
    return sensor_a, sensor_b, timestamps

# Create plot_scatter(sensor_a, sensor_b, timestamps, ax) that draws
# the scatter plot from the notebook onto the given Axes object.
# NumPy-style docstring. Modifies ax in place, returns None.

def plot_scatter(sensor_a, sensor_b, timestamps, ax):
    """Draw the sensor temperature scatter plot on an existing Axes.

    Parameters
    ----------
    sensor_a : numpy.ndarray
        Temperature readings from sensor A in Celsius.
    sensor_b : numpy.ndarray
        Temperature readings from sensor B in Celsius.
    timestamps : numpy.ndarray
        Measurement timestamps in seconds.
    ax : matplotlib.axes.Axes
        Axes object to modify in place.

    Returns
    -------
    None
    """
    ax.scatter(timestamps, sensor_a, color="blue", label="Sensor A")
    ax.scatter(timestamps, sensor_b, color="orange", label="Sensor B")
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Temperature (°C)")
    ax.set_title("Sensor Temperature vs Time")
    ax.legend()


def plot_histogram(sensor_a, sensor_b, ax):
    """Draw overlaid sensor temperature histograms on an existing Axes.

    Parameters
    ----------
    sensor_a : numpy.ndarray
        Temperature readings from sensor A in Celsius.
    sensor_b : numpy.ndarray
        Temperature readings from sensor B in Celsius.
    ax : matplotlib.axes.Axes
        Axes object to modify in place.

    Returns
    -------
    None
    """
    ax.hist(sensor_a, bins=30, alpha=0.5, label="Sensor A")
    ax.hist(sensor_b, bins=30, alpha=0.5, label="Sensor B")
    ax.axvline(sensor_a.mean(), linestyle="dashed", linewidth=2, color="blue", label="Mean A")
    ax.axvline(sensor_b.mean(), linestyle="dashed", linewidth=2, color="orange", label="Mean B")
    ax.set_xlabel("Temperature (°C)")
    ax.set_ylabel("Frequency")
    ax.set_title("Temperature Distribution of Sensor A and B")
    ax.legend()

def main():
    """Generate synthetic sensor data and render all plots in a 2x2 grid.

    The function creates a 2x2 subplot layout, draws the scatter,
    histogram, and boxplot using existing Axes-based helpers, and places
    summary statistics in the fourth cell. Saves the figure as
    ``sensor_analysis.png`` at 150 DPI.

    Returns
    -------
    None
    """
    rng = create_rng()
    timestamps, sensor_a, sensor_b = generate_sensor_data(rng)

    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    axes_flat = axes.flatten()

    plot_scatter(sensor_a, sensor_b, timestamps, axes_flat[0])
    plot_histogram(sensor_a, sensor_b, axes_flat[1])
    plot_boxplot(sensor_a, sensor_b, axes_flat[2])

    # Summary statistics in the fourth cell
    ax_stats = axes_flat[3]
    ax_stats.axis("off")
    stats_text = (
        f"Summary Statistics\n"
        f"─" * 30 + "\n\n"
        f"Sensor A:\n"
        f"  Mean: {sensor_a.mean():.2f}°C\n"
        f"  Std Dev: {sensor_a.std():.2f}°C\n"
        f"  Min: {sensor_a.min():.2f}°C\n"
        f"  Max: {sensor_a.max():.2f}°C\n\n"
        f"Sensor B:\n"
        f"  Mean: {sensor_b.mean():.2f}°C\n"
        f"  Std Dev: {sensor_b.std():.2f}°C\n"
        f"  Min: {sensor_b.min():.2f}°C\n"
        f"  Max: {sensor_b.max():.2f}°C\n\n"
        f"Time Range: {timestamps.min():.2f}–{timestamps.max():.2f} s"
    )
    ax_stats.text(0.1, 0.5, stats_text, fontsize=10, verticalalignment="center",
                  family="monospace", bbox=dict(boxstyle="round", facecolor="wheat", alpha=0.5))

    fig.tight_layout()
    fig.savefig("sensor_analysis.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()

