# Two big bar charts for my presentation. Same 12 jobs both times, just ranked
# differently: once by pay, once by openings. I keep two jobs colored the same in
# both charts so you can watch them trade places.

import matplotlib.pyplot as plt
import pandas as pd

careers = pd.read_csv("data/careers_clean.csv")

SHORT = {
    "Computer and Information Systems Managers": "Computer & Info Sys Managers",
    "Financial and Investment Analysts": "Financial & Investment Analysts",
    "Accountants and Auditors": "Accountants & Auditors",
    "Information Security Analysts": "Info Security Analysts",
}
careers["label"] = careers["occupation"].replace(SHORT)

TEAL = "#2C7A7B"      # computer & info systems managers
ORANGE = "#C05621"    # registered nurses
GRAY = "#A8B4C4"

def color_for(job):
    if job == "Computer and Information Systems Managers":
        return TEAL
    if job == "Registered Nurses":
        return ORANGE
    return GRAY

def bar_chart(column, value_text, xlabel, filename):
    """One big horizontal bar chart, sorted biggest first, with the value on each bar."""
    ranked = careers.sort_values(column, ascending=False)
    colors = [color_for(j) for j in ranked["occupation"]]

    fig, ax = plt.subplots(figsize=(9.5, 5.4))
    bars = ax.barh(ranked["label"], ranked[column], color=colors, height=0.72)
    ax.invert_yaxis()

    # write the number on the end of each bar so nobody has to read the axis
    span = ranked[column].max()
    for bar, value in zip(bars, ranked[column]):
        ax.text(bar.get_width() + span * 0.015, bar.get_y() + bar.get_height() / 2,
                value_text(value), va="center", fontsize=15, color="#2D3748")

    ax.set_xlabel(xlabel, fontsize=17)
    ax.set_xlim(0, span * 1.18)
    ax.tick_params(labelsize=15, length=0)
    ax.set_xticks([])
    for side in ("top", "right", "bottom", "left"):
        ax.spines[side].set_visible(False)
    plt.tight_layout()
    plt.savefig(filename, dpi=170)
    plt.close()

bar_chart("median_wage", lambda v: f"${v/1000:.0f}K",
          "Median annual pay, 2025", "figures/slide_pay.png")

bar_chart("annual_openings", lambda v: f"{v:.0f}K",
          "Job openings per year, 2025-2035", "figures/slide_openings.png")

print("wrote figures/slide_pay.png and figures/slide_openings.png")
