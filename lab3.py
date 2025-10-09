import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

DATA_PATH = "./data/unlabelled_data.csv"
OUTPUT_PATH = "./data/labelled_data.csv"

# my line is y = -x + 0.2


def y_line(x, k, m):
    return k * x + m


def classify_point(x, y, k, m):
    if y > y_line(x, k, m):
        return 1
    else:
        return 0


def read_unlabelled_data():
    filepath = DATA_PATH
    return pd.read_csv(filepath, header=None, names=["x", "y"])


def classify_all_points(df, k, m):
    # add a column, "label" for each row (axis=1) using pandas apply method
    # and use classify_point func for each row's x and y, as well as k and m of my line
    df["label"] = df.apply(lambda row: classify_point(row.x, row.y, k, m), axis=1)
    return df


def save_labelled_data(df):
    # save to csv without the index column
    df.to_csv(OUTPUT_PATH, index=False)


def plot_labelled_data(df, k, m):
    plt.scatter(df["x"], df["y"], c=df["label"], cmap="coolwarm", marker=".")
    x_vals = np.linspace(df["x"].min(), df["x"].max(), 100)
    y_vals = k * x_vals + m
    plt.plot(x_vals, y_vals, color="black")
    plt.grid(True)
    plt.show()


def main():
    k, m = -1, 0.2
    df = read_unlabelled_data()
    df = classify_all_points(df, k, m)
    save_labelled_data(df)
    plot_labelled_data(df, k, m)


if __name__ == "__main__":
    main()
