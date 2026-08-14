#!/usr/bin/env python3
"""
Generate a graph showing the logarithmic function log10(x).
Outputs to log-plot.png in the same directory.
"""

import matplotlib.pyplot as plt
import numpy as np

# Create figure and axis
fig, ax = plt.subplots(1, 1, figsize=(12, 6), dpi=150)

# Generate x values for log10(x) (domain is 0 < x < 100)
x = np.linspace(0.01, 100, 2000)
y = np.log10(x)

# Cap the y-axis at -2 by clipping values below it
y_capped = np.clip(y, -2, None)

# Plot the logarithmic function
ax.plot(x, y_capped, color='blue', linewidth=2.5, linestyle='-', label=r'$\log_{10}(x)$', alpha=0.8)

# Add horizontal reference line at y=0
ax.axhline(y=0, color='k', linewidth=0.8, alpha=0.5)

# Add vertical line at x=0
ax.axvline(x=0, color='k', linewidth=0.8, alpha=0.5)

# Grid
ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)

# Set labels
ax.set_xlabel('x', fontsize=12, fontweight='bold')
ax.set_ylabel(r'$\log_{10}(x)$', fontsize=12, fontweight='bold')

# Set x-axis ticks
x_ticks = [0, 10, 20, 40, 60, 80, 100]
ax.set_xticks(x_ticks)
ax.set_xticklabels([str(t) for t in x_ticks], fontsize=11)

# Set y-axis ticks
y_ticks = [-2, -1, 0, 1, 2]
ax.set_yticks(y_ticks)
ax.set_yticklabels([str(t) for t in y_ticks], fontsize=11)

# Set limits
ax.set_xlim(-2, 100)
ax.set_ylim(-2.2, 2.2)

plt.tight_layout()
plt.savefig('resources/log-plot.png', dpi=150, bbox_inches='tight', facecolor='white')
print("Generated: resources/log-plot.png")
plt.close()
