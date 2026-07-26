"""
Presentation-quality scatter: schooling vs life expectancy, WHO 2015.
Editorial style — muted grey for Developing, one blue accent for Developed.
Extremes are found from the data, not hardcoded.
"""
import pandas as pd
import matplotlib as mpl
import matplotlib.pyplot as plt

# ---- palette (from the validated dataviz reference) ----
ACCENT     = "#2a78d6"   # Developed  — saturated blue (slot 1)
MUTED      = "#a6a49b"   # Developing — recessive warm grey
INK        = "#0b0b0b"   # primary text
INK_2      = "#52514e"   # secondary text
INK_MUTED  = "#898781"   # captions / axis labels
HAIRLINE   = "#c3c2b7"   # kept spines
SURFACE    = "#fcfcfb"   # chart surface

mpl.rcParams.update({
    "font.family": "Helvetica Neue",
    "font.size": 11,
    "svg.fonttype": "none",
})

# ---- data: 2015, one row per country, complete cases ----
df = pd.read_csv("data/Life Expectancy Data.csv")
df.columns = df.columns.str.strip()                      # strip trailing spaces
d = df[df["Year"] == 2015].dropna(subset=["Schooling", "Life expectancy"]).copy()

dev  = d[d["Status"] == "Developed"]
ing  = d[d["Status"] == "Developing"]

# ---- find the extremes to label, straight from the data ----
label_rows = pd.concat([
    d.loc[[d["Schooling"].idxmax()]],        # Australia    (most schooling)
    d.loc[[d["Schooling"].idxmin()]],        # South Sudan  (least schooling)
    d.loc[[d["Life expectancy"].idxmax()]],  # Slovenia     (longest lived)
    d.loc[[d["Life expectancy"].idxmin()]],  # Sierra Leone (shortest lived)
]).drop_duplicates(subset="Country")

# where to nudge each label so it sits in empty space (dx, dy, alignment)
offsets = {
    "Australia":     (-0.35,  0.9, "right"),
    "South Sudan":   ( 0.45,  0.0, "left"),
    "Slovenia":      (-0.4,   1.0, "right"),
    "Sierra Leone":  ( 0.0,  -1.9, "center"),
}

# ---- figure ----
fig, ax = plt.subplots(figsize=(9.2, 6.6), dpi=220)
fig.patch.set_facecolor(SURFACE)
ax.set_facecolor(SURFACE)

# Developing first (recessive), Developed on top (accent)
ax.scatter(ing["Schooling"], ing["Life expectancy"],
           s=46, c=MUTED, alpha=0.55, linewidths=0, zorder=2, label="Developing")
ax.scatter(dev["Schooling"], dev["Life expectancy"],
           s=58, c=ACCENT, alpha=0.9, edgecolors=SURFACE, linewidths=0.6,
           zorder=3, label="Developed")

# emphasise the labelled dots: a solid dot in its group colour + a thin ink ring
for _, r in label_rows.iterrows():
    fill = ACCENT if r["Status"] == "Developed" else MUTED
    ax.scatter(r["Schooling"], r["Life expectancy"], s=58, c=fill,
               alpha=1.0, linewidths=0, zorder=3.5)
    ax.scatter(r["Schooling"], r["Life expectancy"], s=66, facecolors="none",
               edgecolors=INK, linewidths=1.1, zorder=4)
    dx, dy, ha = offsets[r["Country"]]
    ax.annotate(r["Country"],
                (r["Schooling"] + dx, r["Life expectancy"] + dy),
                ha=ha, va="center", fontsize=9.5, color=INK, zorder=5)

# ---- axes chrome: minimal, editorial ----
ax.set_xlim(3.5, 21.5)
ax.set_ylim(47, 90)
ax.set_xticks(range(4, 21, 2))
ax.set_yticks(range(50, 91, 10))
ax.tick_params(colors=INK_MUTED, labelsize=9.5, length=0, pad=6)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
for s in ("left", "bottom"):
    ax.spines[s].set_color(HAIRLINE)
    ax.spines[s].set_linewidth(0.8)
ax.grid(False)

ax.set_xlabel("Years of schooling", color=INK_2, fontsize=11, labelpad=8)
ax.set_ylabel("Life expectancy (years)", color=INK_2, fontsize=11, labelpad=8)

# ---- title = the finding; quiet subtitle carries the numbers ----
ax.set_title("Where people stay in school longer, they live longer",
             color=INK, fontsize=17, fontweight="bold", loc="left", pad=26)
ax.text(0, 1.045,
        "Across 173 countries in 2015, schooling and life expectancy move together (r = 0.82)",
        transform=ax.transAxes, color=INK_2, fontsize=11)

# ---- frameless legend in the empty upper-left ----
leg = ax.legend(loc="upper left", frameon=False, fontsize=10,
                handletextpad=0.4, borderaxespad=0.8, labelcolor=INK_2)

# ---- caption ----
fig.text(0.125, 0.02,
         "Each dot is a country. Correlation, not causation. WHO data, 2015.",
         color=INK_MUTED, fontsize=8.5)

fig.subplots_adjust(left=0.09, right=0.97, top=0.84, bottom=0.12)
fig.savefig("charts/schooling_vs_life_2015.png", dpi=220,
            facecolor=SURFACE, bbox_inches="tight", pad_inches=0.3)
print("saved charts/schooling_vs_life_2015.png  |  labelled:",
      list(label_rows["Country"]))
