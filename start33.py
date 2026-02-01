import matplotlib.pyplot as plt
import numpy as np

# Use the 'fivethirtyeight' plotting style (nice colors + grid look)
plt.style.use('fivethirtyeight')

# X-axis data: years
year = [2015, 2016, 2017, 2018, 2019,
        2020, 2021, 2022, 2023, 2024]

# Width of each bar
width = 0.25

# Create numeric indices for each year
# Example: [0, 1, 2, 3, ..., 9]
indices = np.arange(len(year))

# Population data (in billions)
population_china = [1.359, 1.397, 1.403, 1.409, 1.415,
                     1.42, 1.424, 1.428, 1.431, 1.434]

population_india = [1.23, 1.309, 1.324, 1.339, 1.354,
                     1.368, 1.383, 1.397, 1.411, 1.425]

# Plot bar chart for India
# Bars are shifted LEFT by 'width' so they don’t overlap China’s bars
plt.bar(indices - width,
        population_india,
        width=width,
        label="India",
        color="green")

# Plot bar chart for China
# Bars are centered on the indices
plt.bar(indices,
        population_china,
        width=width,
        label="China",
        color="red")

# Add title and axis labels
plt.title("Population Comparison between India and China")
plt.xlabel("Year")
plt.ylabel("Population in Billions")

# Show legend (India vs China)
plt.legend()

# Replace numeric indices with actual year labels on X-axis
plt.xticks(ticks=indices, labels=year)

# Automatically adjust spacing so labels don't overlap
plt.tight_layout()

# Show grid lines
plt.grid(True)

# Display the plot
plt.show()
