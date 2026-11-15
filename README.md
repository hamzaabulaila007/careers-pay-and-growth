# Which Careers Offer the Best Combination of Pay and Growth?

Hamza Abulaila
INFO 4617 Web Data Science, CU Boulder

## About this project

Most people look at salary when they pick a career, but that doesn't tell you if the job will
actually be there later. For this project I'm looking at 12 occupations that college students
might realistically go into, and comparing the median annual wage for each one against how much
the job is projected to grow and how many openings it has each year from 2025 to 2035. The data
comes from two public BLS datasets that I'll join on occupation codes. I don't think the highest
paying jobs will also be the fastest growing ones, and that's basically what I want to find out.

## Data

Both files come from the U.S. Bureau of Labor Statistics and I downloaded them on **November 7, 2026** by running `collect.py`:

- **Occupational Employment and Wage Statistics (OEWS), May 2025** - median annual wages and how many people have each job. <https://www.bls.gov/oes/special-requests/oesm25nat.zip>
- **Employment Projections, Table 1.2** - projected growth from 2025 to 2035, average annual openings, and the education you typically need. <https://www.bls.gov/emp/ind-occ-matrix/occupation.xlsx>

`clean.py` joins the two on the SOC occupation code and pulls out the 12 occupations I picked. The cleaned file is `data/careers_clean.csv`, **12 rows**, and all 12 matched with no missing values. Fields are explained in `data/README.md`, and `data/cleaning-output.txt` is what `clean.py` printed when I ran it.

What I left out: the raw downloads in `data/raw/` are gitignored. They're about 700 KB of BLS spreadsheets covering every occupation in the country, and I only need 12 rows of it, so there's no reason to commit the whole thing when `collect.py` re-downloads it in a few seconds. There's no personal information in any of this, since BLS reports occupation-level totals and not individual people.

## Methods

I picked 12 occupations that I think college students actually consider, spread across tech,
business, marketing, healthcare, engineering and education. I went by SOC occupation code so the
two BLS files would line up, since the job titles are worded a bit differently between them.

`collect.py` downloads the two files and `clean.py` joins them on `soc_code` and writes
`data/careers_clean.csv`. All 12 matched with nothing missing. `analysis.ipynb` does the rest: it
checks the correlation between pay and growth and between pay and openings, makes the two figures,
ranks the occupations separately on all three measures, and then builds one combined score.

For the combined score I turned each measure into a z-score and averaged the three with equal
weight. I did it that way because the three numbers are on completely different scales (dollars,
percents, thousands of openings), so averaging them raw would just let the wage column decide
everything. The ranking does depend on that choice, which I want to be upfront about.

## Findings

These are preliminary, but the main thing already shows up: no single job wins on everything.

![Pay vs projected growth for 12 occupations](figures/wage_vs_growth.png)

*Each dot is one occupation, plotted by its 2025 median wage and its projected employment change through 2035.*

![Annual job openings for 12 occupations](figures/annual_openings.png)

*Average yearly openings projected for 2025-2035, which counts people leaving the job and not just new positions.*

A few things I found:

- **Three different jobs win the three measures.** Computer and Information Systems Managers pay the
  most ($175,140), Data Scientists are growing fastest (+34.6%), and Registered Nurses have by far
  the most openings (180,800 a year, almost double the next one).
- **Pay and growth go together more than I expected.** The correlation is +0.46, so the better
  paying jobs here do tend to be growing. In my proposal I guessed the opposite, so that part of my
  hypothesis isn't really holding up with these 12.
- **Pay and openings go the other way.** That correlation is -0.26, so the jobs with the most
  openings tend to pay a bit less. Nurses, accountants and elementary teachers are all high on
  openings and middle or low on pay.
- **Openings is where the rankings fall apart.** Information Security Analysts are 4th in pay and
  2nd in growth but dead last in openings, because it's a small occupation. A fast growing job can
  still be hard to actually get hired into.
- **Elementary School Teachers are the only one shrinking** (-0.4%), but they're still 5th in
  openings, which is turnover rather than new jobs.

On the combined score Computer and Information Systems Managers come out first and Public Relations
Specialists last. I'd treat that ordering loosely since it depends on weighting all three measures
equally.

## How to reproduce

TODO - what to install and what order to run things in.
