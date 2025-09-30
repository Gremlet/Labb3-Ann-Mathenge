import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


DATA_PATH = "./data/unlabelled_data.csv"


def read_and_plot_unlabelled_data():
    filepath = DATA_PATH
    data = pd.read_csv(filepath, header=None, names=["x", "y"])

    plt.scatter(data["x"], data["y"], marker=".", alpha=0.6)
    plt.grid(True)

    # y = -1x + 0.2
    k = -1  # slope
    m = 0.2  # intercept

    x_vals = np.linspace(data["x"].min(), data["x"].max())

    y_vals = k * x_vals + m

    plt.plot(x_vals, y_vals, color="red")
    plt.show()


def main():
    read_and_plot_unlabelled_data()


if __name__ == "__main__":
    main()
