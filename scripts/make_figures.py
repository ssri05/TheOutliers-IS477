"""Make the four figures used in the README.

Output: figures/*.png
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from common import COUNTRIES, DATA, FIGURES

IND = {"GDP_Growth": "GDP growth (%)", "Unemployment": "Unemployment (%)", "Inflation": "Inflation (%)"}
COLORS = {"USA": "#2a78d6", "CAN": "#eb6834", "GBR": "#1baf7a", "DEU": "#eda100", "JPN": "#e87ba4"}
PEERS = ["CAN", "GBR", "DEU", "JPN"]
NOTE = "Source: World Bank, World Development Indicators (CC BY 4.0). US inflation for 2025 not published."

plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
                     "grid.color": "#e4e3df", "axes.axisbelow": True, "legend.frameon": False,
                     "font.size": 10, "axes.titlelocation": "left"})

df = pd.read_csv(DATA / "cleaned_data.csv")
df["Unemployment_Change"] = df.groupby("Country_Code")["Unemployment"].diff()
FIGURES.mkdir(exist_ok=True)


def shade(ax):
    for a, b in [(2008, 2009), (2020, 2020)]:  # financial crisis and COVID-19
        ax.axvspan(a - 0.5, b + 0.5, color="#e4e3df", alpha=0.6, lw=0)


def finish(fig, name):
    fig.text(0.01, 0.01, NOTE, fontsize=8, color="#52514e")
    fig.savefig(FIGURES / name, dpi=200)
    plt.close(fig)
    print("wrote figures/" + name)


# Figure 1: each indicator over time, one line per country
fig, axes = plt.subplots(3, 1, figsize=(10, 9), sharex=True)
for ax, (col, label) in zip(axes, IND.items()):
    shade(ax)
    for c in PEERS + ["USA"]:
        g = df[df.Country_Code == c]
        ax.plot(g.Year, g[col], color=COLORS[c], lw=2.5 if c == "USA" else 1.4,
                marker="o", ms=3, label=COUNTRIES[c])
    ax.set_title(label)
axes[0].legend(ncol=5, loc="upper center", bbox_to_anchor=(0.5, 1.35))
axes[-1].set_xlabel("Year (shaded: 2008-2009 financial crisis, 2020 COVID-19)")
fig.tight_layout(rect=(0, 0.03, 1, 0.97))
finish(fig, "fig1_trends.png")

# Figure 2: US minus the peer average, by year
fig, axes = plt.subplots(3, 1, figsize=(10, 8.5), sharex=True)
for ax, (col, label) in zip(axes, IND.items()):
    wide = df.pivot(index="Year", columns="Country_Code", values=col)
    gap = (wide["USA"] - wide[PEERS].mean(axis=1)).dropna()
    shade(ax)
    ax.bar(gap.index, gap, color=COLORS["USA"], width=0.6)
    ax.axhline(0, color="#52514e", lw=1)
    ax.set_title(f"{label}: US minus peer average (mean {gap.mean():+.2f} pp, "
                 f"US higher in {(gap > 0).sum()} of {len(gap)} years)")
    ax.set_ylabel("pp")
axes[-1].set_xlabel("Year")
fig.tight_layout(rect=(0, 0.03, 1, 1))
finish(fig, "fig2_us_vs_peers.png")

# Figure 3: country averages before and after COVID-19
fig, axes = plt.subplots(1, 3, figsize=(11, 4.2))
x = np.arange(5)
codes = ["USA"] + PEERS
for ax, (col, label) in zip(axes, IND.items()):
    for i, (name, a, b, color) in enumerate([("2000-2019", 2000, 2019, "#2a78d6"),
                                             ("2022-2025", 2022, 2025, "#eb6834")]):
        means = df[df.Year.between(a, b)].groupby("Country_Code")[col].mean()[codes]
        ax.bar(x + (i - 0.5) * 0.38, means, width=0.36, color=color, label=name)
    ax.set_xticks(x, codes)
    ax.axhline(0, color="#52514e", lw=0.8)
    ax.set_title(label)
axes[0].legend()
fig.tight_layout(rect=(0, 0.05, 1, 1))
finish(fig, "fig3_period_means.png")

# Figure 4: GDP growth against unemployment level and against its yearly change
fig, axes = plt.subplots(1, 2, figsize=(11, 4.8))
for ax, y, title in [(axes[0], "Unemployment", "Unemployment rate (%)"),
                     (axes[1], "Unemployment_Change", "Change in unemployment (pp)")]:
    d = df.dropna(subset=["GDP_Growth", y])
    us = d.Country_Code == "USA"
    ax.scatter(d[~us].GDP_Growth, d[~us][y], s=25, color="#8d8c87", label="Canada, UK, Germany, Japan")
    ax.scatter(d[us].GDP_Growth, d[us][y], s=30, color=COLORS["USA"], label="United States")
    slope, icept = np.polyfit(d.GDP_Growth, d[y], 1)
    xs = np.array([d.GDP_Growth.min(), d.GDP_Growth.max()])
    ax.plot(xs, icept + slope * xs, "k--", lw=1.2)
    r = d.GDP_Growth.corr(d[y])
    ax.set_title(f"{title}\nr = {r:.2f}, slope = {slope:.2f}, n = {len(d)}")
    ax.set_xlabel("GDP growth (%)")
axes[0].legend(loc="upper left")
fig.tight_layout(rect=(0, 0.04, 1, 1))
finish(fig, "fig4_relationships.png")
