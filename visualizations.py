"""
Data Visualizations — Nanoparticles in Green Pesticides
NTCC Review Report, Amity University Kolkata (2022)
Author: Shruti Banerjee

Generates 3 charts from quantitative data in the review paper.
Run: python visualizations.py
Output: 3 PNG files saved in the current directory.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

plt.rcParams.update({
    'font.family': 'sans-serif',
    'axes.spines.top': False,
    'axes.spines.right': False,
    'axes.grid': True,
    'grid.alpha': 0.3,
    'grid.linestyle': '--'
})

PURPLE = '#534AB7'
PURPLE_LIGHT = '#7F77DD'
TEAL = '#1D9E75'
CORAL = '#D85A30'
GRAY = '#D3D1C7'


# ── Chart 1: Nickel NP fungal mycelial inhibition ─────────────────────────────

fig, ax = plt.subplots(figsize=(8, 5))

concentrations = ['50 ppm', '100 ppm']
lycopersici = [38, 59.77]
lactucae = [41, 60.23]

x = np.arange(len(concentrations))
width = 0.35

bars1 = ax.bar(x - width/2, lycopersici, width, label='F. oxysporum f. sp. lycopersici',
               color=PURPLE, zorder=3)
bars2 = ax.bar(x + width/2, lactucae, width, label='F. oxysporum f. sp. lactucae',
               color=TEAL, zorder=3)

for bar in bars1:
    ax.annotate(f'{bar.get_height():.1f}%',
                xy=(bar.get_x() + bar.get_width() / 2, bar.get_height()),
                xytext=(0, 4), textcoords='offset points', ha='center', fontsize=10)
for bar in bars2:
    ax.annotate(f'{bar.get_height():.2f}%',
                xy=(bar.get_x() + bar.get_width() / 2, bar.get_height()),
                xytext=(0, 4), textcoords='offset points', ha='center', fontsize=10)

ax.set_ylim(0, 85)
ax.set_xticks(x)
ax.set_xticklabels(concentrations)
ax.set_ylabel('Mycelial growth inhibition (%)')
ax.set_title('Nickel nanoparticle inhibition of Fusarium oxysporum pathogens\n(solid media, p ≤ 0.05)',
             fontsize=12, pad=12)
ax.legend(loc='upper left', framealpha=0.5)
ax.text(0.99, 0.02, 'Source: Banerjee S. (2022). NTCC Review, Amity University Kolkata.',
        transform=ax.transAxes, fontsize=8, color='gray', ha='right')

plt.tight_layout()
plt.savefig('chart1_fungal_inhibition.png', dpi=150, bbox_inches='tight')
print("Saved: chart1_fungal_inhibition.png")
plt.close()


# ── Chart 2: Conventional fertiliser nutrient use efficiency ──────────────────

fig, ax = plt.subplots(figsize=(9, 5))

nutrients = ['Nitrogen\n(N)', 'Phosphorus\n(P)', 'Boron\n(B)',
             'Molybdenum\n(Mo)', 'Zinc\n(Zn)', 'Copper\n(Cu)']
efficiency = [33, 20, 20, 14.5, 8.5, 0.35]
lost = [100 - e for e in efficiency]

x = np.arange(len(nutrients))
bars_eff = ax.bar(x, efficiency, label='Used by crops', color=CORAL, zorder=3)
bars_lost = ax.bar(x, lost, bottom=efficiency, label='Lost to environment', color=GRAY, zorder=3)

for bar, val in zip(bars_eff, efficiency):
    if val > 3:
        ax.text(bar.get_x() + bar.get_width()/2, val/2, f'{val}%',
                ha='center', va='center', fontsize=9, color='white', fontweight='bold')

ax.set_ylim(0, 110)
ax.set_xticks(x)
ax.set_xticklabels(nutrients)
ax.set_ylabel('Percentage (%)')
ax.set_title('Conventional fertiliser nutrient uptake efficiency\n(the case for nanofertiliser alternatives)',
             fontsize=12, pad=12)
ax.legend(loc='upper right', framealpha=0.5)
ax.text(0.99, 0.02, 'Source: Banerjee S. (2022). NTCC Review, Amity University Kolkata.',
        transform=ax.transAxes, fontsize=8, color='gray', ha='right')

plt.tight_layout()
plt.savefig('chart2_nutrient_efficiency.png', dpi=150, bbox_inches='tight')
print("Saved: chart2_nutrient_efficiency.png")
plt.close()


# ── Chart 3: Spore development reduction at 100 ppm ───────────────────────────

fig, ax = plt.subplots(figsize=(7, 4))

strains = ['F. oxysporum\nf. sp. lactucae', 'F. oxysporum\nf. sp. lycopersici']
reduction = [81.40, 74.60]
colors = [PURPLE, PURPLE_LIGHT]

bars = ax.bar(strains, reduction, color=colors, width=0.45, zorder=3)

for bar, val in zip(bars, reduction):
    ax.annotate(f'{val:.2f}%',
                xy=(bar.get_x() + bar.get_width() / 2, bar.get_height()),
                xytext=(0, 5), textcoords='offset points', ha='center', fontsize=11, fontweight='bold')

ax.set_ylim(0, 100)
ax.set_ylabel('Spore development reduction (%)')
ax.set_title('Spore development reduction by nickel nanoparticles at 100 ppm\n(conidial germination negatively affected in both strains)',
             fontsize=12, pad=12)
ax.text(0.99, 0.02, 'Source: Banerjee S. (2022). NTCC Review, Amity University Kolkata.',
        transform=ax.transAxes, fontsize=8, color='gray', ha='right')

plt.tight_layout()
plt.savefig('chart3_spore_reduction.png', dpi=150, bbox_inches='tight')
print("Saved: chart3_spore_reduction.png")
plt.close()

print("\nAll charts generated successfully.")
