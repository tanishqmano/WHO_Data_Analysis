# What tracks with life expectancy — money, schooling, or health?

A short data-analysis project on WHO life-expectancy data. The goal is to find out which
factor moves most closely with how long people live across countries: **economic wealth**,
**education**, or **health indicators**.

## Question

Across 193 countries over 2000–2015, which tracks life expectancy most closely —
money (GDP), schooling (years of education), or health (HIV/AIDS, BMI, alcohol)?

## Dataset

- **Source:** WHO Life Expectancy Data (Kaggle), `data/Life Expectancy Data.csv`
- **Size:** 2,938 rows × 22 columns — 193 countries, 2000–2015
- **Columns used:** Life expectancy, Status (Developed/Developing), GDP, Schooling,
  HIV/AIDS, BMI, Alcohol, plus Year and Country

## Method

All work is in [analysis.ipynb](analysis.ipynb). Steps:

1. **Load & inspect** — read the CSV, review shape/types, count missing values.
2. **Clean** (each decision explained in a markdown cell):
   - Stripped stray leading/trailing spaces from column names (`'Life expectancy '` → `Life expectancy`).
   - **Dropped the `Population` column — it's corrupt.** Afghanistan's population swings between
     ~257K and ~33.7M in adjacent years (10–100× jumps that can't be real). A known flaw in this
     dataset. Rather than impute a broken column and launder noise into a clean-looking number, we
     drop it; the research question doesn't need it.
   - Dropped the 10 rows missing the target (`Life expectancy`) — you can't impute the thing you're
     measuring.
   - Imputed `GDP` (448 missing) and `Hepatitis B` (553 missing) using each **country's own median**,
     falling back to the **global median** for the ~30 countries with no GDP at all. GDP in this
     dataset is also somewhat noisy, so we treat it as directional.
   - Left the small remaining gaps (Schooling, Alcohol, BMI) as-is and used pairwise correlations —
     imputing a variable with its own median would artificially weaken the very relationship we're
     testing.
3. **Analyze** — Developed vs Developing means, a correlation matrix of life expectancy against the
   candidate factors, and the 2000–2015 trend.
4. **Visualize** — 4 charts (below).
5. **Findings** — plain-English summary.

## Findings

**Schooling tracks life expectancy most closely — more than money, and more than any single
health indicator.**

| Factor | Correlation with life expectancy |
|---|---:|
| **Schooling** | **+0.75** |
| BMI | +0.57 |
| HIV/AIDS | −0.56 |
| GDP (money) | +0.43 |
| Alcohol | +0.41 |

- **Schooling is the strongest signal (r = 0.75).** Where people stay in school longer, they live
  longer — a tighter relationship than wealth or any health measure. Education likely proxies a whole
  bundle of things (income, sanitation, health literacy), but it's the single cleanest predictor here.
- **Health cuts both ways.** Higher average **BMI** goes *with* longer life (r = 0.57) — at the
  country level BMI is a proxy for adequate nutrition, not individual obesity. **HIV/AIDS** prevalence
  is strongly negative (r = −0.56): where it's high, life expectancy collapses.
- **Money matters least of the three (GDP r = 0.43)**, with sharply diminishing returns — the
  log-scale chart shows most of the gain comes from escaping poverty, not from getting rich.
  **Alcohol**'s positive correlation (r = 0.41) is a confound: richer countries both drink more and
  live longer.
- **Developed vs Developing:** 79.2 vs 67.1 years — a **12-year gap**.
- **Trend:** global mean life expectancy rose **66.8 → 71.6** (2000 → 2015), about **+4.9 years**.

**Caveat:** these are correlations, not causes, and the factors are tangled together. But the
headline holds: to predict how long people live in a country, *how long they stay in school* tells
you more than *how rich they are*.

## Charts

### Schooling vs life expectancy — 2015 cross-section

![Schooling vs life expectancy, WHO 2015](charts/schooling_vs_life_2015.png)

A presentation-quality version of the headline finding ([make_scatter.py](make_scatter.py)).
Developing countries are greyed out so the eye reads the overall shape; Developed countries carry
the single accent colour. The four labelled countries are the actual extremes on each axis
(highest/lowest schooling and life expectancy), found from the data rather than hardcoded.

> **Note on the two correlation figures.** The notebook reports schooling's correlation across
> *all* years (**r = 0.75**, ~2,900 country-years — see the table above). The chart is a single-year
> **2015 cross-section**, where the relationship is tighter (**r = 0.82**, 173 countries): pooling
> 16 years of every country adds within-country noise that dilutes the all-years figure. Both are
> correct; they measure different slices.

### Full analysis — all years

![Analysis charts](charts/analysis.png)

*Clockwise from top-left: life-expectancy distribution by development status; schooling vs life
expectancy; the correlation matrix; and GDP vs life expectancy on a log x-axis.*

## Running it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install pandas numpy matplotlib seaborn jupyter nbconvert
jupyter notebook analysis.ipynb
```
