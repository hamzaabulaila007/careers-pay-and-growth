# Builds the two big charts for my presentation slides.
# Reads data/careers_clean.csv, so run clean.py first.

import pandas as pd
import matplotlib.pyplot as plt

# match the Times New Roman on the rest of my slides
plt.rcParams["font.family"] = "Times New Roman"

SHORT = {
    "Registered Nurses": "Nurses",
    "Software Developers": "Software devs",
    "Data Scientists": "Data scientists",
    "Information Security Analysts": "Info security",
    "Civil Engineers": "Civil engineers",
    "Elementary School Teachers": "Teachers",
    "Financial and Investment Analysts": "Financial analysts",
    "Accountants and Auditors": "Accountants",
    "Computer and Information Systems Managers": "IT managers",
    "Management Analysts": "Mgmt consultants",
    "Public Relations Specialists": "PR specialists",
    "Marketing Managers": "Marketing mgrs",
}

GREEN = "#2F855A"   # brand new jobs
BLUE = "#4A7BA7"    # people retiring
GRAY = "#94A3B8"
RED = "#C53030"     # people quitting the field

careers = pd.read_csv("data/careers_clean.csv")
careers["label"] = careers["occupation"].map(SHORT)


def chart_breakdown():
    """100% stacked bar: what is actually behind each job's openings."""
    d = careers.sort_values("pct_new")
    fig, ax = plt.subplots(figsize=(7.8, 4.4))
    left = d["pct_new"] * 0
    for col, color, name in (("pct_new", GREEN, "Brand new jobs"),
                             ("pct_retire", BLUE, "Retiring"),
                             ("pct_quit", RED, "Leaving the field")):
        ax.barh(d["label"], d[col], left=left, color=color, height=0.74, label=name)
        left = left + d[col]
    for i, (_, r) in enumerate(d.iterrows()):
        big = r["pct_new"] > 10
        ax.text(r["pct_new"] / 2 if big else r["pct_new"] + 2.6, i,
                f"{r['pct_new']:.0f}%", va="center",
                ha="center" if big else "left",
                fontsize=14, color="white" if big else "#2D3748", fontweight="bold")
    ax.set_xlim(0, 100)
    ax.set_xticks([])
    ax.tick_params(labelsize=15, length=0)
    for s in ("top", "right", "bottom", "left"):
        ax.spines[s].set_visible(False)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.13), ncol=3,
              fontsize=12.5, frameon=False, handlelength=1.4,
              columnspacing=1.4, handletextpad=0.5)
    plt.tight_layout()
    plt.savefig("figures/slide_openings_breakdown.png", dpi=170)
    plt.close()


# label offsets in points, so nothing sits on top of a dot or another label
NUDGE = {
    "Teachers": (0, 13), "PR specialists": (0, 13), "Accountants": (-6, 13),
    "Nurses": (0, -22), "Civil engineers": (-52, -4), "Mgmt consultants": (-10, 13),
    "Financial analysts": (62, -4), "Data scientists": (-14, -22),
    "Info security": (6, 13), "Software devs": (26, -20),
    "Marketing mgrs": (-18, 13), "IT managers": (-14, 13),
}


def chart_pay_vs_quitting():
    """Does paying more actually keep people in the job?"""
    fig, ax = plt.subplots(figsize=(7.8, 4.5))
    for _, r in careers.iterrows():
        if r["label"] == "Marketing mgrs":
            color = RED
        elif r["label"] == "Nurses":
            color = GREEN
        else:
            color = GRAY
        ax.scatter(r["median_wage"], r["quit_rate"], s=330,
                   color=color, edgecolor="white", lw=2, zorder=3)
        dx, dy = NUDGE.get(r["label"], (0, 13))
        ax.annotate(r["label"], (r["median_wage"], r["quit_rate"]),
                    textcoords="offset points", xytext=(dx, dy),
                    ha="center", fontsize=13.5, color="#2D3748", zorder=4)

    ax.text(170000, 2.0, "If pay kept people here,\nthis would slope downward.\nIt doesn't.",
            fontsize=13.5, color="#4A5568", ha="right", va="center", style="italic")

    ax.set_xlabel("Median pay", fontsize=15)
    ax.set_ylabel("% quitting the field each year", fontsize=15)
    ax.set_xlim(55000, 192000)
    ax.set_ylim(1.4, 5.9)
    ax.set_xticks([60000, 90000, 120000, 150000, 180000])
    ax.set_xticklabels(["$60K", "$90K", "$120K", "$150K", "$180K"])
    ax.tick_params(labelsize=13)
    ax.grid(axis="y", color="#E2E8F0", lw=0.9)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    plt.tight_layout()
    plt.savefig("figures/slide_pay_vs_quitting.png", dpi=170)
    plt.close()


if __name__ == "__main__":
    chart_breakdown()
    chart_pay_vs_quitting()
    print("wrote figures/slide_openings_breakdown.png")
    print("wrote figures/slide_pay_vs_quitting.png")
