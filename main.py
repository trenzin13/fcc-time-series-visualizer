import time_series_visualizer
from unittest import main

print("Generating Daily Line Plot...")
time_series_visualizer.draw_line_plot()

print("Generating Monthly Average Bar Plot...")
time_series_visualizer.draw_bar_plot()

print("Generating Trend and Seasonality Box Plots...")
time_series_visualizer.draw_box_plot()

if __name__ == "__main__":
    main(module='test_module', exit=False)
