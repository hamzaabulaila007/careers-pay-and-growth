# Not All Job Openings Mean the Same Thing

Hamza Abulaila
INFO 4617 Web Data Science, CU Boulder

## About this project

I started this project comparing pay, growth and job openings for 12 occupations that college
students actually go into. Partway through I checked whether the openings column was telling me
anything on its own, and it wasn't. It correlates 0.96 with how many people already work in the
job, so ranking careers by openings is basically ranking them by size.

So I changed the question. BLS publishes *why* each opening exists, split three ways: the field
adding a brand new seat, somebody retiring, or somebody quitting that line of work entirely. Those
three mean completely different things if you're about to graduate, and the single openings number
every careers site quotes hides which one you're walking into.

The question this repo answers: **when a job has a lot of openings, is that because the field is
growing, or because people keep leaving it?**

## Data

Two files from the U.S. Bureau of Labor Statistics, downloaded **November 7, 2026** by running `collect.py`:

- **Occupational Employment and Wage Statistics (OEWS), May 2025** - median annual wages and how many people have each job. <https://www.bls.gov/oes/special-requests/oesm25nat.zip>
- **Employment Projections** - <https://www.bls.gov/emp/ind-occ-matrix/occupation.xlsx>. I use two sheets out of this one workbook:
  - **Table 1.2** for projected growth 2025-2035, average annual openings, and typical entry education.
  - **Table 1.10** for the separations split, which is the sheet this whole project ended up depending on.

`clean.py` joins all three on the SOC occupation code and keeps my 12 occupations. The result is
`data/careers_clean.csv`, **12 rows**, all 12 matched with no missing values. Fields are explained
in `data/README.md`, and `data/cleaning-output.txt` is what `clean.py` printed when I ran it.

The raw downloads in `data/raw/` are gitignored. They're about 700 KB of spreadsheets covering
every occupation in the country and I only need 12 rows, so there's no point committing them when
`collect.py` re-downloads them in a few seconds. No personal information anywhere in this, since
BLS reports occupation-level totals and not individual people.

## Methods

I picked 12 occupations across tech, business, marketing, healthcare, engineering and education,
and joined on SOC code because the job titles are worded differently between the two files.

The actual method is simple. BLS gives three numbers per occupation: employment change, labor force
exits, and occupational transfers. Add them up and you get that job's yearly openings. Divide each
one by that total and you get the share of openings coming from growth, from retirement, and from
people leaving the field. That's it, one division. My three parts add back up to the openings total
BLS publishes to within 0.6 thousand a year, which is rounding in their file.

One judgment call: Elementary School Teachers are projected to shrink, so their employment change
is negative. I floor new seats at zero rather than letting it go negative, which is how BLS reports
it too. That's why they come out at exactly 0% new.

I dropped the composite z-score ranking that was in my proposal. Once I had the three-way split it
wasn't adding anything, and it buried the actual finding under a weighting choice I'd have had to
defend.

## Findings

![What is behind each job's openings](figures/slide_openings_breakdown.png)

*Each bar is one occupation's yearly openings, split by cause. Sorted with the genuinely growing jobs on top.*

- **Openings on their own are close to useless.** They correlate **0.96** with how big the
  occupation already is. Nurses have the most openings (180,800 a year) because there are 3.4
  million nurses, not because nursing is the easiest field to get into.
- **Split them and the ranking flips.** Data Scientists have the *fewest* openings on my list
  (24,800 a year) but the highest share of brand new ones at **38%**. Nurses have the most openings
  and only **11%** new.
- **Elementary teachers get 0% of their openings from growth.** 875,000 openings over the decade
  and not one of them is a new job. The field is shrinking slightly, so every single opening is
  somebody leaving and somebody else taking their desk. "Teaching always has openings" is true and
  it is not good news.

![Median pay against the percent quitting the field each year](figures/slide_pay_vs_quitting.png)

*Median annual wage against the percent of people who leave that occupation entirely in an average year.*

- **Paying more doesn't keep people in a job.** If it did, this chart would slope downward, and it
  doesn't. Marketing Managers are the second highest paid job here ($166,790) and have the highest
  quit rate of all 12 (**5.2%** a year). Registered Nurses are paid in the middle ($97,550) and have
  the lowest (**2.0%**). The correlation is **+0.24**, so if anything it leans the wrong way.
- **The jobs that are both growing and holding onto people** are Data Scientists, Information
  Security Analysts and Software Developers: each gets a high share of its openings from brand new
  jobs *and* sits below 3.2% on quitting.

### What this misses

These are projections, not what will actually happen, and they're national numbers so they say
nothing about Colorado specifically. 12 occupations is a small sample that I picked myself, so I
wouldn't lean on the correlations too hard, though the two ends of the pay-versus-quitting one are
hard to argue with.

The real gap is that BLS counts someone switching occupations without saying whether they were
pushed out or got a better offer, so a high quit rate isn't automatically a bad job. Nursing is the
case to watch. It has the lowest quit rate of anything here, so people clearly stay in it, but it
also gets only 11% of its openings from growth. "People stay" and "the field is expanding" are two
different things, and nursing is high on one and low on the other.

## How to reproduce

You need Python 3 with pandas, matplotlib and openpyxl (openpyxl is what pandas uses to read the
`.xlsx` files), plus jupyter if you want to run the notebook:

```
pip install pandas matplotlib openpyxl jupyter
```

Then run these in order from the repo root:

```
python collect.py        # downloads the two BLS files into data/raw/, takes a few seconds
python clean.py          # joins them and writes data/careers_clean.csv
python slide_figures.py  # writes the two charts into figures/
jupyter notebook analysis.ipynb
```

`collect.py` skips anything it's already downloaded, so it's safe to re-run. If BLS has moved the
files since November 2026 the URLs at the top of `collect.py` are the thing to check first.
