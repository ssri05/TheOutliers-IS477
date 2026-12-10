"""Compare the US with its peers and test how the indicators relate.

Output: tables in results/
"""
import pandas as pd
from scipy import stats

from common import DATA, RESULTS, save

IND = ["GDP_Growth", "Unemployment", "Inflation"]
PEERS = ["CAN", "GBR", "DEU", "JPN"]
PERIODS = {"2000-2007": (2000, 2007), "2008-2010": (2008, 2010), "2011-2019": (2011, 2019),
           "2020-2021": (2020, 2021), "2022-2025": (2022, 2025), "2000-2025": (2000, 2025)}
COVID = [2020, 2021]

df = pd.read_csv(DATA / "cleaned_data.csv")
df["Unemployment_Change"] = df.groupby("Country_Code")["Unemployment"].diff()

# 1. summary statistics per country
desc = df.groupby("Country_Code")[IND].agg(["mean", "std", "min", "max"]).round(2)
desc.columns = [f"{a}_{b}" for a, b in desc.columns]
save(desc.reset_index(), RESULTS / "descriptive_stats.csv")

# 2. average of each indicator per country and period
pm = []
for period, (a, b) in list(PERIODS.items())[:-1]:
    means = df[df.Year.between(a, b)].groupby("Country_Code")[IND].mean()
    pm.append(means.reset_index().assign(period=period))
pm = pd.concat(pm)[["period", "Country_Code"] + IND]
save(pm.round(2), RESULTS / "period_means.csv")

# 3. US minus the average of the four peers, by year and by period
by_year = []
for ind in IND:
    wide = df.pivot(index="Year", columns="Country_Code", values=ind)
    gap = pd.DataFrame({"indicator": ind, "usa": wide["USA"], "peer_mean": wide[PEERS].mean(axis=1)})
    gap["gap"] = gap["usa"] - gap["peer_mean"]
    by_year.append(gap.reset_index())
by_year = pd.concat(by_year).dropna()
save(by_year.round(4), RESULTS / "us_vs_peers_by_year.csv")

summary = []
for period, (a, b) in PERIODS.items():
    for ind in IND:
        g = by_year[(by_year.indicator == ind) & by_year.Year.between(a, b)]
        summary.append([period, ind, len(g), g.usa.mean(), g.peer_mean.mean(), g.gap.mean(), (g.gap > 0).sum()])
summary = pd.DataFrame(summary, columns=["period", "indicator", "years", "usa_mean", "peer_mean",
                                         "mean_gap", "years_usa_higher"])
save(summary.round(2), RESULTS / "us_vs_peers_summary.csv")

# 4. correlations, with and without the COVID years
pairs = [("GDP_Growth", "Unemployment"), ("GDP_Growth", "Unemployment_Change"),
         ("Inflation", "Unemployment"), ("Inflation", "Unemployment_Change"), ("GDP_Growth", "Inflation")]
corr = []
for x, y in pairs:
    for sample, d in [("all years", df), ("without 2020-2021", df[~df.Year.isin(COVID)])]:
        d = d.dropna(subset=[x, y])
        r, p = stats.pearsonr(d[x], d[y])
        corr.append([x, y, sample, len(d), r, p])
save(pd.DataFrame(corr, columns=["x", "y", "sample", "n", "r", "p_value"]).round(3),
     RESULTS / "correlations.csv")

# 5. Okun's law: change in unemployment regressed on GDP growth
d = df.dropna(subset=["GDP_Growth", "Unemployment_Change"])
okun = []


def fit(model, sub, within=False):
    x, y = sub["GDP_Growth"], sub["Unemployment_Change"]
    if within:  # country fixed effects = subtract each country's own mean
        x = x - sub.groupby("Country_Code")["GDP_Growth"].transform("mean")
        y = y - sub.groupby("Country_Code")["Unemployment_Change"].transform("mean")
    res = stats.linregress(x, y)
    okun.append([model, len(sub), res.slope, res.rvalue ** 2, res.pvalue])


fit("pooled", d)
fit("country fixed effects", d, within=True)
fit("country fixed effects, without 2020-2021", d[~d.Year.isin(COVID)], within=True)
for c in ["USA"] + PEERS:
    fit(c, d[d.Country_Code == c])
save(pd.DataFrame(okun, columns=["model", "n", "slope", "r_squared", "p_value"]).round(3),
     RESULTS / "okun_regression.csv")
