# data

- `careers_clean.csv` is the cleaned dataset, 12 rows, one per occupation. Made by `clean.py`.
- `raw/` has the two files straight from BLS. It's gitignored, run `collect.py` to get them.
- `cleaning-output.txt` is what `clean.py` printed the last time I ran it.

## Data dictionary

| Field | What it means |
|---|---|
| `soc_code` | The occupation's SOC code, like `15-1252`. This is what I joined the BLS files on. |
| `occupation` | My short name for the occupation. |
| `median_wage` | Median annual wage in dollars, May 2025, from OEWS. Half the people in the job make more than this, half make less. |
| `employment` | How many people had this job nationally, May 2025, from OEWS. |
| `growth_pct` | Projected percent change in employment from 2025 to 2035. Can be negative. |
| `annual_openings` | Average job openings per year, 2025-2035, in thousands. This is the headline number BLS publishes and it covers all three causes below. |
| `education` | The education BLS says you typically need to get into the job. |
| `emp_change` | Projected change in number of people employed, 2025-2035, in thousands. |
| `new_seats_yr` | Brand new jobs per year, in thousands. `emp_change / 10`, floored at zero. |
| `exits_yr` | People leaving the workforce per year, in thousands. Mostly retirement. |
| `transfers_yr` | People switching to a different occupation per year, in thousands. |
| `exit_rate` | `exits_yr` as a percent of everyone currently in the job, per year. |
| `quit_rate` | `transfers_yr` as a percent of everyone currently in the job, per year. The "how fast do people leave this field" number. |
| `pct_new` | Share of that job's openings that are brand new jobs (%). |
| `pct_retire` | Share that are people retiring (%). |
| `pct_quit` | Share that are people leaving the field (%). |

## Things to keep in mind

**Everything in thousands.** `annual_openings`, `emp_change`, `new_seats_yr`, `exits_yr` and
`transfers_yr` are all in thousands, so 95.3 means about 95,300.

**The three shares add to 100 by construction.** `pct_new + pct_retire + pct_quit` is always 100,
because I divide each piece by the sum of the three rather than by the published `annual_openings`.
Those two totals agree to within 0.6 thousand a year at worst, which is rounding in the BLS file.

**A shrinking job gets zero new seats, not negative ones.** Elementary School Teachers are
projected to shrink slightly, so `new_seats_yr` is floored at 0 and `pct_new` comes out 0.0. BLS
doesn't count negative openings either, so this matches how they report it.

**These are projections, not promises,** and they're national, so none of it is specific to
Colorado.
