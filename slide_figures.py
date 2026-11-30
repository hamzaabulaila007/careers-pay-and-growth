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


NUDGE = {  # label offsets so nothing overlaps
    "Nurses": (0, -0.30), "Software devs": (0, 0.26), "Data scientists": (0, -0.52),
    "Info security": (0, 0.26), "Civil engineers": (-1.6, 0.26), "Teachers": (0, 0.26),
    "Financial analysts": (4.0, -0.04), "Accountants": (-1.7, 0.24),
    "IT managers": (1.4, 0.24), "Mgmt consultants": (-2.7, 0.22),
    "PR specialists": (1.5, 0.22), "Marketing mgrs": (1.2, 0.22),
}


def chart_quadrant():
    """Is the job growing, and do people stay in it?"""
    xm, ym = 15.0, 3.5
    fig, ax = plt.subplots(figsize=(7.8, 4.5))
    ax.axhspan(0, ym, 0, 1, color="#F7FAFC", zorder=0)
    ax.add_patch(plt.Rectangle((xm, 0), 100, ym, color="#E6FFFA", zorder=0))
    ax.axvline(xm, color="#CBD5E0", lw=1.2, zorder=1)
    ax.axhline(ym, color="#CBD5E0", lw=1.2, zorder=1)
    for _, r in careers.iterrows():
        good = r["pct_new"] >= xm and r["quit_rate"] < ym
        ax.scatter(r["pct_new"], r["quit_rate"], s=330,
                   color=GREEN if good else GRAY, edgecolor="white", lw=2, zorder=3)
        dx, dy = NUDGE.get(r["label"], (0, 0.2))
        ax.annotate(r["label"], (r["pct_new"], r["quit_rate"]),
                    textcoords="offset points", xytext=(dx * 7, dy * 34),
                    ha="center", fontsize=13.5, color="#2D3748", zorder=4)
    ax.text(31, 2.05, "growing AND people stay", fontsize=14.5,
            color=GREEN, fontweight="bold", ha="center")
    ax.set_xlabel("Share of openings that are brand new jobs  →", fontsize=15)
    ax.set_ylabel("% quitting the field each year", fontsize=15)
    ax.set_xlim(-5, 46)
    ax.set_ylim(1.4, 5.8)
    ax.tick_params(labelsize=13)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    plt.tight_layout()
    plt.savefig("figures/slide_stay_or_leave.png", dpi=170)
    plt.close()


if __name__ == "__main__":
    chart_breakdown()
    chart_quadrant()
    print("wrote figures/slide_openings_breakdown.png")
    print("wrote figures/slide_stay_or_leave.png")
