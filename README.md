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

## What's in here

| File | What it is |
|---|---|
| [`report.md`](report.md) | The written analysis. Start here if you only read one thing. |
| [`analysis.ipynb`](analysis.ipynb) | The notebook, runs top to bottom with output saved. |
| [`proposal.md`](proposal.md) | My original proposal, from before I changed the question. |
| [`collect.py`](collect.py) | Downloads the two BLS files into `data/raw/`. |
| [`clean.py`](clean.py) | Joins them and writes `data/careers_clean.csv`. |
| [`slide_figures.py`](slide_figures.py) | Builds the two charts in `figures/` at presentation size. |
| [`data/README.md`](data/README.md) | Data dictionary for every column. |

## Data

Two files from the U.S. Bureau of Labor Statistics, downloaded **November 7, 2026** by running `collect.py`:

- **Occupational Employment and Wage Statistics (OEWS), May 2025** - median annual wages and how many people have each job. <https://www.bls.gov/oes/special-requests/oesm25nat.zip>
- **Employment Projections** - <https://www.bls.gov/emp/ind-occ-matrix/occupation.xlsx>. I use two sheets out of this one workbook:
  - **Table 1.2** for projected growth 2025-2035, average annual openings, and typical entry education.
  - **Table 1.10** for the separations split, which is the sheet this whole project ended up depending on.

`clean.py` joins all three on the SOC occupation code and keeps my 12 occupations. The result is
`data/careers_clean.csv`, **12 rows**, all 12 matched with no missing values. Fields are explained
in `data/README.md`, and `data/cleaning-output.txt` is what `clean.py` printed when I ran it.

## Ethics

**I didn't scrape anything.** I picked BLS over a job board on purpose. These are public government
statistics published as bulk `.zip` and `.xlsx` downloads that are meant to be pulled
programmatically, so I'm not working around anything built to keep me out.

**robots.txt and the bot policy.** I checked both of my download paths against
<https://www.bls.gov/robots.txt> before pulling them. BLS also runs a bot policy that returns a
**403** to automated requests that don't identify themselves, which I confirmed by sending a
request with no User-Agent and getting their "Access Denied" page back instead of the file. So
identifying myself isn't only good manners here, it's the difference between the script working
and not working.

**I identify myself.** Every request sends a User-Agent naming the project, the course, and my CU
email, so BLS can see exactly who is pulling and why.

**I don't hammer the server.** Two second sleep between downloads, and `collect.py` skips any file
it already has, so re-running it doesn't re-request anything.

**No personal information.** BLS publishes occupation-level national totals, so the smallest unit
in my data is an entire profession, not a person. There was nothing to anonymize because there was
never anything identifiable in it.

**What I withheld and why.** `data/raw/` is gitignored. The two raw files are about 700 KB of
spreadsheets covering every occupation in the country and I only use 12 rows, so there's no reason
to commit them when `collect.py` re-downloads them in a few seconds. The cleaned 12 row file *is*
committed, along with the data dictionary and the printed output of my last cleaning run.

**Projections aren't promises.** I try to say "projected" everywhere I mean projected, because
these are BLS estimates of 2035 and not things that have happened.

## Methods

I picked 12 occupations across tech, business, marketing, healthcare, engineering and education,
and joined on SOC code because the job titles are worded differently between the two files. The
wage file says `Data Scientists` and the projections file says `  Data scientists` with leading
whitespace. Same job, different string. Joining on title would have matched zero rows.

The actual method is simple. BLS gives three numbers per occupation: employment change, labor force
exits, and occupational transfers. Add them up and you get that job's yearly openings. Divide each
one by that total and you get the share of openings coming from growth, from retirement, and from
people leaving the field. That's it, one division. My three parts add back up to the openings total
BLS publishes to within 0.6 thousand a year, which is rounding in their file.

A couple of smaller things. BLS writes their column headers with an en dash (`2025–35`), which is
easy to typo, so instead of hardcoding header names I match columns by keyword. And Excel hands
pandas plenty of numbers as text, so I force the numeric columns through `pd.to_numeric` before
doing any math on them.

One judgment call: Elementary School Teachers are projected to shrink, so their employment change
is negative. I floor new seats at zero rather than letting it go negative, which is how BLS reports
it too. That's why they come out at exactly 0% new.

One variable I collected and didn't use: education. All 12 occupations list "Bachelor's degree" as
the typical entry requirement, so there was nothing to compare. It's in the cleaned file anyway.

I dropped the combined ranking I'd planned in my proposal. Once I had the three-way split it
wasn't adding anything, and it buried the actual finding under a scoring choice I'd have had to
defend.

## Findings

![What is behind each job's openings](figures/slide_openings_breakdown.png)

*Each bar is one occupation's yearly openings, split by cause. All bars are the same length on
purpose, so this compares shares and not raw size. Sorted with the genuinely growing jobs on top.*

- **Openings on their own are close to useless.** They correlate **0.96** with how big the
  occupation already is. Nurses have the most openings (180,800 a year) because there are 3.4
  million nurses, not because nursing is the easiest field to get into.
- **Split them and the ranking flips.** Data Scientists have the *fewest* openings on my list
  (24,800 a year) but the highest share of brand new ones at **38%**. Information Security Analysts
  go from 12th of 12 on openings to 7th on new positions actually added. Teachers go from 5th on
  openings to dead last on new positions.
- **Openings and new jobs actually point opposite ways.** Across my 12, annual openings and the
  share of openings that are new correlate at **−0.31**. Weak, and on a small sample, but it leans
  against what the careers sites imply.
- **Elementary teachers get 0% of their openings from growth.** 875,000 openings over the decade
  and not one of them is a new job. The field is shrinking slightly, so every single opening is
  somebody leaving and somebody else taking their desk. "Teaching always has openings" is true and
  it is not good news.

![Median pay against the percent quitting the field each year](figures/slide_pay_vs_quitting.png)

*Median annual wage against the percent of people who leave that occupation entirely in an average
year. If pay kept people in a field, this would slope downward.*

- **Paying more doesn't keep people in a job.** Marketing Managers are the second highest paid job
  here ($166,790) and have the highest quit rate of all 12 (**5.2%** a year). Registered Nurses are
  paid near the middle ($97,550) and have the lowest (**2.0%**). The correlation is **+0.24**, so if
  anything it leans the wrong way.
- **Put the two together and the openings number is really a turnover number.** Management Analysts
  are 4th on openings (94,100 a year) and pay $101,860, and **50%** of those openings exist because
  somebody transferred out of the occupation. Only 12% are new jobs.
- **One thing that cuts against me:** median wage and share of new openings correlate **+0.51**, the
  strongest relationship in my data. The better paying jobs here do tend to be the ones adding
  positions. That's a different question from whether people stay, but leaving it out would make my
  results look cleaner than they are.

### What this misses

These are projections, not what will actually happen, and they're national numbers so they say
nothing about Colorado specifically. 12 occupations is a small sample that I picked myself, and
every one of them needs a bachelor's degree, so I wouldn't lean on the correlations too hard.

The real gap is that BLS counts someone switching occupations without saying whether they were
pushed out or got a better offer, so a high quit rate isn't automatically a bad job. Nursing is the
case to watch. It has the lowest quit rate of anything here, so people clearly stay in it, but it
also gets only 11% of its openings from growth. "People stay" and "the field is expanding" are two
different things, and nursing is high on one and low on the other.

Full limitations are in [`report.md`](report.md).

## How to reproduce

You need Python 3 with pandas, matplotlib, requests and openpyxl (openpyxl is what pandas uses to
read the `.xlsx` files), plus jupyter if you want to run the notebook:

```
pip install pandas matplotlib requests openpyxl jupyter
```

Then run these in order from the repo root:

```
python collect.py        # checks robots.txt, then downloads the two BLS files into data/raw/
python clean.py          # joins them and writes data/careers_clean.csv
python slide_figures.py  # writes the two charts into figures/
jupyter notebook analysis.ipynb
```

`collect.py` skips anything it's already downloaded, so it's safe to re-run. If BLS has moved the
files since November 2026 the URLs at the top of `collect.py` are the thing to check first.

## Use of AI

I used Claude (Anthropic) throughout this project, and the course allows it as long as I say so, so
here's what it actually did.

**Where I used it:** debugging my pandas joins when the occupation titles wouldn't match, getting
matplotlib to stop clipping my axis labels, tightening the wording in this README and in
`report.md`, and talking through how to structure my presentation. I also used it as a sounding
board when I realized the openings number correlated 0.96 with occupation size and I wasn't sure
whether that killed my project or was the project.

**What was mine:** picking the question, picking the 12 occupations, finding Table 1.10 and
deciding the three-way split was the interesting angle, deciding to drop the combined ranking from
my proposal, and every claim in `report.md`. The judgment call about flooring teachers at zero was
mine.

**What I checked myself:** every number that appears in the report and on my slides comes out of
`data/careers_clean.csv` and I verified them against the notebook output rather than trusting
anything that was written for me. The reconciliation check in `clean.py` (my three parts versus the
openings total BLS publishes) exists because I wanted to prove the split was real and not something
I'd accidentally invented.
