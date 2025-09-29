import sea_level_predictor

if __name__ == "__main__":
    print("Generating sea level plot...")
    sea_level_predictor.draw_plot().savefig("sea_level_plot.png")
    print("Saved as sea_level_plot.png")
