import numpy as np


def plot_data(X, y, ax):
    """Plot binary classification data with different markers."""
    y_flat = np.ravel(y)
    positive = y_flat == 1
    negative = y_flat == 0

    ax.scatter(
        X[positive, 0],
        X[positive, 1],
        marker="x",
        c="red",
        label="y = 1",
    )
    ax.scatter(
        X[negative, 0],
        X[negative, 1],
        marker="o",
        facecolors="none",
        edgecolors="blue",
        label="y = 0",
    )
    ax.legend()
