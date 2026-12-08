# Not All Job Openings Mean the Same Thing

**Hamza Abulaila**
INFO 4617 Web Data Science, CU Boulder
Final project write-up, December 2026

## The question, and who I wrote this for

I wrote this for people in my position. I graduate soon, I have been looking at careers, and
basically every site I have checked ranks jobs the same way: by how many openings they get a year.
Big number means good, small number means bad. That is the whole model most of us are working with.

My proposal started from that same place. I was going to compare median pay against projected
growth and annual openings for 12 occupations students actually go into, rank them on all three,
and combine those rankings to see which careers do well on more than one measure. I collected the
data for exactly that project.

Then I checked whether the openings column was telling me anything on its own, and it basically
was not. Annual openings correlate **0.96** with how many people already work in the occupation.
That is about as close to being the same column as two columns get. So ranking careers by openings
turned out to be ranking them by headcount, which is not advice, it is just a census.

That is the point where I changed the question. BLS does not only publish how many openings a job
gets. They also publish *why* those openings exist, split three ways: the field adding a brand new
position, somebody retiring out of the workforce, or somebody quitting that line of work for a
different one. Those three things mean completely different things if you are the person about to
apply, and the single number every careers site quotes does not tell you which one you are walking
into.

So the question this project answers is: **when a job has a lot of openings, is that because the
field is growing, or because people keep leaving it?**

The audience is other students who are about to pick a direction and who are being handed the same
one number I was. I am not trying to tell anyone which career to choose. I am trying to show that
the number we are all using does not mean what it looks like it means, and that the number that
does mean something is sitting one table away and almost nobody opens it.

## Where the data came from

Everything is from the U.S. Bureau of Labor Statistics. Two downloads, both pulled on November 7,
2026 by running `collect.py`.

The first is the **Occupational Employment and Wage Statistics** survey, May 2025
(`oesm25nat.zip`). This gives me the median annual wage for each occupation and how many people
nationally hold that job.

The second is the **Employment Projections** workbook (`occupation.xlsx`), which covers 2025 to
2035. I use two sheets out of it. **Table 1.2** gives projected percent growth, average annual
openings, and the education BLS says you typically need. **Table 1.10** is the one this whole
project ended up depending on. It breaks each occupation's openings into employment change, labor
force exits, and occupational transfers, which are the three causes I keep referring to.

I picked 12 occupations myself, spread across tech, business, marketing, healthcare, engineering
and education, trying to cover the kinds of jobs people in this class would actually consider. The
full list is in `clean.py`.

On the ethics side, I deliberately picked BLS instead of scraping a job board, which is what I
originally considered. These are public government statistics published as bulk downloads that are
meant to be retrieved programmatically, so I am not working around anything that was built to keep
me out. My collection script identifies itself with a real User-Agent that includes the course and
my school email, it sleeps two seconds between requests, and it skips any file it has already
downloaded so re-running it does not hit BLS again for no reason. That identification turns out to
matter more than I assumed when I wrote it. BLS runs a bot policy that returns a 403 to automated
requests that do not identify themselves, so saying who I am is not just a courtesy here, it is the
difference between the script working and not working.

There is no personal information anywhere in this project. BLS publishes occupation-level totals
for the whole country, so the smallest unit in my data is an entire profession, not a person. There
was nothing to anonymize because there was never anything identifiable in the first place.

I did not commit the raw downloads. `data/raw/` is gitignored. The two files are about 700 KB of
spreadsheets covering every occupation in the country, and I only use 12 rows out of them, so there
is no reason to store them in the repo when `collect.py` pulls them again in a few seconds. The
cleaned 12 row file is committed, along with a data dictionary in `data/README.md` and the printed
output of my last cleaning run in `data/cleaning-output.txt`.

## How I cleaned it

All of this is in `clean.py`, in Python with pandas.

The join was the part I thought would be annoying and it was, just not in the way I expected in my
proposal. I wrote there that the two datasets might label occupations differently and that I would
have to drop anything I could not confidently match. That turned out to be right. The wage file
writes "Data Scientists" and the projections file writes "Data scientists" with leading whitespace
in front of it. Same job, different string. If I had joined on the job title I would have matched
zero rows.

So I joined on the SOC code instead, which is the federal ID number for each occupation, like
`15-2051` for data scientists. That code is identical in both files. All 12 of my occupations
matched and nothing came back missing, which I check and print at the end of the script.

Two other things that needed handling. First, the BLS column headers use an en dash, so the growth
column is literally named with "2025–35" in it. Typing that exactly is easy to get wrong, so
instead of hardcoding header strings I wrote a small helper that finds a column by searching for a
keyword in its name. Second, Excel hands pandas a lot of numbers as text, so I force every numeric
column through `pd.to_numeric` before doing any math on it, rather than finding out later that I
have been adding strings together.

The actual calculation is one division. BLS gives three numbers per occupation: employment change
over the decade, labor force exits per year, and occupational transfers per year. I convert the
decade employment change into a per-year figure and treat that as new seats, then divide each of
the three by their sum to get the share of openings coming from growth, from retirement, and from
people leaving the field.

One judgment call I want to be upfront about. Elementary school teachers are projected to shrink by
0.4 percent, so their employment change is negative. A shrinking occupation does not create a
negative number of job openings, so I floor new seats at zero instead of letting it go below. BLS
reports it the same way. Teachers are the only occupation in my 12 that hits this, and it is why
they come out at exactly 0.0 percent new rather than something slightly negative.

To make sure the split was not something I had invented, I checked my three parts against the
annual openings figure BLS publishes directly. Across all 12 occupations the biggest disagreement
is 0.6 thousand openings a year, which is rounding in their file. That check runs every time
`clean.py` runs and prints its result.

One variable I collected and then did not use: education. I pulled it because my proposal said I
would, and then it turned out all 12 of my occupations list "Bachelor's degree" as the typical
entry requirement. It is in the cleaned file but there is nothing to compare, so it does not appear
in any of my analysis.

Both charts are matplotlib. The first is a 100 percent stacked horizontal bar, which I chose
specifically so that every bar is the same length and you are comparing shares instead of raw size.
If I had plotted raw openings, nursing would be roughly eight times the length of information
security and the pattern I care about would be invisible. The second is a scatter of median wage
against quit rate.

## What I found

**Openings on their own are close to useless as a ranking.** The 0.96 correlation with occupation
size is the finding that redirected the project. Registered nurses have by far the most openings on
my list, 180,800 a year, and they are also by far the biggest occupation on my list at 3.4 million
people. Information security analysts have the fewest openings, 14,100 a year, and are the smallest
occupation at 190,650. The openings column is mostly measuring how many people are already there.

**Once you split the openings up, the ranking changes a lot.** I ranked all 12 occupations by
annual openings, then ranked them again by how many brand new positions they actually add per year,
and compared. Information security analysts go from 12th out of 12 on openings to 7th on new
positions. Data scientists go from 8th to 5th. Elementary teachers go the other way, from 5th on
openings all the way down to 12th and last on new positions.

**The relationship between openings and new jobs is actually negative.** Across my 12 occupations,
annual openings and the share of openings that are brand new correlate at **−0.31**. It is a weak
relationship on a small sample and I would not push it hard, but it points the opposite way from
what the careers sites imply. The fields with the most openings tend to be the ones where the
smallest fraction of those openings is a new job.

**Teaching is the clearest single case.** Elementary school teachers get 87,500 openings a year,
875,000 over the decade, which is fifth most on my list. That looks like a field that is always
hiring, and it is. But 0.0 percent of those openings come from growth, because the occupation is
projected to shrink slightly. Every single one of those 875,000 openings is a person leaving and
somebody else taking their desk. I want to be careful about what I am claiming here, because
"teaching has no job openings" would be flatly false. They hire constantly. The claim is narrower
than that: the profession is not getting any bigger, so an opening in teaching is always a
replacement and never an addition.

**Data science is the opposite end, and it is still mostly replacement.** Data scientists have the
fewest openings but the highest share of new ones at 38.4 percent, which lines up with being the
fastest growing occupation on my list at 34.6 percent projected growth. The part I think is worth
saying out loud is that 38 percent is the *best* case out of all 12. Even in the fastest growing
field I looked at, the majority of openings are still somebody being replaced.

**Paying more does not keep people in a job.** This was the second thing I checked. If salary kept
people in a field, then the higher paying jobs would have lower quit rates and the scatter would
slope downward. It does not. The correlation between median wage and the percent of people leaving
the field each year is **+0.24**, which is weak and, if anything, leaning the wrong direction.
Marketing managers are the second highest paid occupation on my list at $166,790 and they have the
highest quit rate of all 12 at 5.2 percent a year. Registered nurses are paid near the middle at
$97,550, just under the $102,300 median of my 12, and they have the lowest quit rate at 2.0
percent.

**Putting the two together is the part I actually care about.** Most openings come from people
leaving, and who leaves is not explained by pay. So the openings number is largely a turnover
number wearing a disguise, which means a field can pay well and have a lot of openings precisely
because people keep walking out of it. Management analysts are the clearest example in my data.
They are fourth on openings at 94,100 a year, they pay $101,860, and 50.3 percent of their openings
exist because somebody transferred out of the occupation. Only 11.6 percent are new jobs.

**One thing that cuts slightly against my framing.** Median wage and share of new openings
correlate at +0.51, which is the strongest relationship in my data. So the better paying jobs on my
list do tend to be the ones adding positions. That does not rescue salary as a predictor of whether
people stay, which is a separate question and the one I tested, but it is a real pattern in my
numbers and leaving it out would make my results look cleaner than they are.

## What I cannot say

These are projections. BLS is estimating what the labor market looks like in 2035 and they are not
promising anything. If something big happens to one of these fields, the numbers are wrong and I
have no way of knowing in advance which ones.

Twelve occupations is a small sample and I picked them myself based on what I thought students in
this class would consider. That is a real selection effect. Every one of them turned out to require
a bachelor's degree, which tells you how narrow my slice is. The correlations I report should be
read as descriptions of these 12 jobs, not as findings about the labor market. The two ends of the
pay versus quitting comparison are hard to argue with, but a correlation computed on 12
hand-selected points is not evidence of much on its own.

The biggest limitation is in what the transfer number actually measures. BLS counts that somebody
moved from one occupation to another. They never record why. So a high quit rate could mean people
are burning out and leaving, or it could mean the field is a well paid launching pad that people
use to move into something better. Marketing managers have the highest quit rate on my list and I
genuinely cannot tell you which of those two things is happening. A high quit rate is not
automatically a bad job, and anywhere I have implied otherwise, that is me reading into the number.

Related to that, I describe growing fields as places where you can move up and flat fields as
places where you only advance when somebody above you leaves. That is me reasoning from a flat
headcount, not something I measured. BLS does not track promotions.

Everything here is national. None of it says anything about Colorado, which is where I am actually
going to be looking for work, and that is probably the single most useful thing I did not do.

## Conclusion

I set out to find which careers pay well and have a lot of openings, and I ended up finding out
that half of that question was not worth asking in the form I was asking it. Openings track
occupation size at 0.96, so the number I was going to rank careers by was mostly telling me how
many people were already doing the job.

The version of the question that does pay off is asking where a job's openings come from. The three
causes BLS publishes point at completely different situations. A field that is adding positions is
a different place to land than a field that is replacing people, even when the openings count is
identical, and the two numbers everyone uses to compare careers cannot tell them apart. Openings
tell you how big a field is. Salary tells you what it pays right now. Neither one tells you whether
the field is growing or whether people stay once they get there.

The practical version, for anyone reading this who is in the same spot: before you commit to a
field, go look at Table 1.10 and find out what share of its openings are actually new jobs. It is
one spreadsheet on a government website and it is free. In my 12 occupations it moved information
security up five places and moved teaching down seven, which is a big enough swing that I would not
want to pick a career without checking it.

I would still rather be in a field that is growing than one that is only replacing people. I just
know now that the openings number cannot tell me which one I am looking at.
