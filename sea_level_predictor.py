import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(df["Year"], df["CSIRO Adjusted Sea Level"], color="black")

    # Create first line of best fit (ALL DATA)
    slope, intercept, r, p, se = linregress(
        df["Year"], df["CSIRO Adjusted Sea Level"]
    )

    years_extended = pd.Series(range(df["Year"].min(), 2051))
    ax.plot(
        years_extended,
        intercept + slope * years_extended,
        "r",
        label="Best Fit (All Data)"
    )

    # Create second line of best fit (2000 onwards)
    df_2000 = df[df["Year"] >= 2000]

    slope2, intercept2, r2, p2, se2 = linregress(
        df_2000["Year"], df_2000["CSIRO Adjusted Sea Level"]
    )

    years_2000 = pd.Series(range(2000, 2051))
    ax.plot(
        years_2000,
        intercept2 + slope2 * years_2000,
        "g",
        label="Best Fit (2000-Now)"
    )

    # Add labels and title
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_title("Rise in Sea Level")

    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()