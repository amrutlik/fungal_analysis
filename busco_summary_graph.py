import pandas as pd
import matplotlib.pyplot as plt

# Load the TSV data
df = pd.read_csv("busco_summary.tsv", sep="\t")

# Sort by Complete BUSCOs (C) for cleaner plotting
df = df.sort_values(by="Complete BUSCOs (C)", ascending=False)

# Extract percentage columns and convert to float if needed
df["C"] = df["Complete BUSCOs (C)"].str.rstrip('%').astype(float)
df["S"] = df["Complete and single-copy BUSCOs (S)"].str.rstrip('%').astype(float)
df["D"] = df["Complete and duplicated BUSCOs (D)"].str.rstrip('%').astype(float)
df["F"] = df["Fragmented BUSCOs (F)"].str.rstrip('%').astype(float)
df["M"] = df["Missing BUSCOs (M)"].str.rstrip('%').astype(float)

# Setup stacked bar segments
bar_labels = df["Sample_ID"]
bar_widths = [df["S"], df["D"], df["F"], df["M"]]
colors = ["#66c2a5", "#3288bd", "#ffcc00", "#d53e4f"]
labels = ["Complete (S)", "Complete (D)", "Fragmented", "Missing"]

# Plot
fig, ax = plt.subplots(figsize=(10, 8))
bottom = [0] * len(df)

for i in range(len(bar_widths)):
    ax.barh(bar_labels, bar_widths[i], left=bottom, color=colors[i], label=labels[i])
    bottom = [a + b for a, b in zip(bottom, bar_widths[i])]

# Styling
ax.set_xlabel("% BUSCOs")
ax.set_title("BUSCO Assessment Results")
ax.invert_yaxis()  # Highest completeness on top

# Add legend below the plot
ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.1), ncol=4, frameon=True)

plt.tight_layout(rect=[0, 0.05, 1, 1])  # Leave space for the legend

# Save the figure in both PNG and SVG formats
plt.savefig("busco_figure.png", dpi=300, bbox_inches='tight')
plt.savefig("busco_figure.svg", bbox_inches='tight')

plt.show()

