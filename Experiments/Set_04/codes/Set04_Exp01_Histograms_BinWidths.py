# SET 4 - EXPERIMENT 1
# Aim: Show delivery-time histograms with bin widths 5, 10 and 15 minutes.
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

delivery = np.array([28,45,38,52,22,47])
fig, axes = plt.subplots(1, 3, figsize=(13, 4))
for ax, width in zip(axes, [5,10,15]):
    bins = np.arange(delivery.min()//width*width, delivery.max()+width, width)
    ax.hist(delivery, bins=bins, edgecolor="black")
    ax.set_title(f"Bin width = {width} min")
    ax.set_xlabel("Delivery Time (min)")
    ax.set_ylabel("Frequency")
plt.tight_layout()
plt.show()
