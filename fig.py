import matplotlib.pyplot as plt
import numpy as np
import matplotlib.lines as mlines

# Set up the plot aesthetics to match the original style
plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['Times New Roman', 'DejaVu Serif']
plt.rcParams['font.size'] = 16

# Create figure with exact original dimensions (1546 x 790 pixels scaled to inches at 100 DPI)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15.46, 7.90), dpi=100)

# =========================================================
# Panel (a): Equilibrium potentials
# =========================================================
# Updated HCOOH -> HCOOH(aq)
labels_a = ['C$_2$H$_5$OH', 'C$_2$H$_4$', 'CH$_4$', 'CH$_3$OH', 'HCOOH(aq)', 'CO', 'H$_2$ (HER)']
y_pos_a = np.arange(len(labels_a))

# E0 values (from bottom to top). HCOOH point kept precisely at -0.1143 V.
E0_a = [0.09, 0.08, 0.17, 0.03, -0.1143, -0.11, 0.0]
electrons_a = ['12 e⁻', '12 e⁻', '8 e⁻', '6 e⁻', '2 e⁻', '2 e⁻', '2 e⁻']
colors_a = ['#ed743a', '#ed743a', '#5742a1', '#5742a1', '#28b485', '#2e75d3', '#808080']
markers_a = ['^', '^', 's', 's', 'D', 'o', 'o']

# Shaded region for ±0.2 V of HER
ax1.axvspan(-0.2, 0.2, color='#eef3fb', zorder=0)

# Vertical dashed line at 0 V
ax1.axvline(0, color='gray', linestyle='--', linewidth=1.5, zorder=1)

# Plot lines, markers, and text for panel (a)
for i in range(len(labels_a)):
    # Horizontal line from 0 to E0
    ax1.plot([0, E0_a[i]], [y_pos_a[i], y_pos_a[i]], color=colors_a[i], linewidth=2.5, zorder=2)
    
    # Markers
    if labels_a[i] == 'H$_2$ (HER)':
        ax1.plot(E0_a[i], y_pos_a[i], marker=markers_a[i], markersize=11,
                 markerfacecolor='white', markeredgecolor=colors_a[i], markeredgewidth=2.5, zorder=3)
    else:
        ax1.plot(E0_a[i], y_pos_a[i], marker=markers_a[i], markersize=11,
                 color=colors_a[i], zorder=3)
    
    # Electron text
    ax1.text(E0_a[i] + 0.015, y_pos_a[i], electrons_a[i], va='center', ha='left', fontsize=14, color='#333333')

# Formatting Panel (a) with the updated x-axis label
ax1.set_yticks(y_pos_a)
ax1.set_yticklabels(labels_a)
ax1.set_ylim(-0.5, 6.5)
ax1.set_xlim(-0.3, 0.35)
ax1.set_xticks(np.arange(-0.3, 0.31, 0.1))
ax1.set_xlabel('Equilibrium potential, $E^0$ (V vs RHE at pH 0)', fontsize=18, labelpad=10)
ax1.text(0, -0.45, '±0.2 V of HER', color='#3b6291', ha='center', va='top', fontsize=14)
ax1.text(-0.22, 1.05, '(a)', transform=ax1.transAxes, fontsize=22, fontweight='bold', va='top')
ax1.tick_params(axis='x', direction='in', top=True, bottom=True, length=6, width=1.5)
ax1.tick_params(axis='y', left=False, labelsize=16)

# =========================================================
# Panel (b): Maximum carbon efficiency
# =========================================================
labels_b = ['C$_2$H$_5$OH', 'C$_2$H$_4$', 'CH$_4$', 'CH$_3$OH', 'CO']
y_pos_b = np.arange(len(labels_b))
efficiencies = [25, 25, 20, 25, 50]
colors_b = ['#ed743a', '#ed743a', '#5742a1', '#5742a1', '#2e75d3']

# Plot bars
bars = ax2.barh(y_pos_b, efficiencies, height=0.6, color=colors_b, zorder=2)

# Formatting Panel (b)
ax2.set_yticks(y_pos_b)
ax2.set_yticklabels(labels_b)
ax2.set_ylim(-0.5, 4.5)
ax2.set_xlim(0, 62)
ax2.set_xticks(np.arange(0, 61, 10))
ax2.set_xlabel('Maximum carbon efficiency (%)', fontsize=18, labelpad=10)
ax2.text(-0.15, 1.05, '(b)', transform=ax2.transAxes, fontsize=22, fontweight='bold', va='top')
ax2.tick_params(axis='x', direction='in', top=True, bottom=True, length=6, width=1.5)
ax2.tick_params(axis='y', left=False, labelsize=16)

# Add text labels to bars
for bar in bars:
    width = bar.get_width()
    ax2.text(width + 1.5, bar.get_y() + bar.get_height()/2, f'{int(width)}%',
             va='center', ha='left', fontsize=14, color='#333333')

# Enforce box borders for both subplots
for ax in [ax1, ax2]:
    for spine in ax.spines.values():
        spine.set_linewidth(1.5)

# =========================================================
# Legend
# =========================================================
# Updated legend label to "Formic acid (aqueous)"
leg_CO = mlines.Line2D([], [], color='white', marker='o', markerfacecolor='#2e75d3', markersize=11, label='CO')
leg_HCOOH = mlines.Line2D([], [], color='white', marker='D', markerfacecolor='#28b485', markersize=11, label='Formic acid (aqueous)')
leg_MeOH = mlines.Line2D([], [], color='white', marker='s', markerfacecolor='#5742a1', markersize=11, label='Methanol and methane')
leg_C2 = mlines.Line2D([], [], color='white', marker='^', markerfacecolor='#ed743a', markersize=11, label='Multicarbon (C$_{2+}$)')

fig.legend(handles=[leg_CO, leg_HCOOH, leg_MeOH, leg_C2], loc='lower center', ncol=4,
           bbox_to_anchor=(0.5, -0.02), frameon=False, fontsize=16, handletextpad=0.5, columnspacing=2.0)

# Adjust layout and export
plt.subplots_adjust(left=0.08, right=0.97, bottom=0.15, top=0.9, wspace=0.25)
plt.savefig('updated_figure_10_9.png', bbox_inches='tight', dpi=300)
plt.show()