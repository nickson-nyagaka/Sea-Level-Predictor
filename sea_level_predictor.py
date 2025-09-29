import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Load directly from FCC GitHub repo
    df = pd.read_csv(
        "https://raw.githubusercontent.com/freeCodeCamp/boilerplate-sea-level-predictor/main/epa-sea-level.csv"
    )

    # Create scatter plot
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(df["Year"], df["CSIRO Adjusted Sea Level"], alpha=0.7, edgecolors="k")

    # Line of best fit (1880–2050)
    slope_all, intercept_all, _, _, _ = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    years_all = pd.Series(range(1880, 2051))
    sea_level_all = intercept_all + slope_all * years_all
    ax.plot(years_all, sea_level_all, "r", label="Fit: 1880–2050")

    # Line of best fit (2000–2050)
    df_recent = df[df["Year"] >= 2000]
    slope_recent, intercept_recent, _, _, _ = linregress(
        df_recent["Year"], df_recent["CSIRO Adjusted Sea Level"]
    )
    years_recent = pd.Series(range(2000, 2051))
    sea_level_recent = intercept_recent + slope_recent * years_recent
    ax.plot(years_recent, sea_level_recent, "g", label="Fit: 2000–2050")

    # Labels and title
    ax.set_title("Rise in Sea Level")
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.legend()

    return fig
